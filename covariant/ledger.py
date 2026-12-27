"""Dedicated, deterministic IEL-1 journals for finite transport comparisons."""
import json
from pathlib import Path

from iel1_core import State, Transition, apply, canonical_json, commit_entry, sha256_str
from iel1_storage_v2 import LEDGER_FILE, STATE_FILE, append_transition, init_ledger

from .model import compile_plan, evaluate, fields, require
from .seam import SCHEMA, compile_seams, evaluate_seam
from .gel import SCHEMA as GEL_SCHEMA, compile_gel, evaluate_gel
from .quantum_seam import SCHEMA as Q_SCHEMA, compile_quantum, evaluate_quantum
from .seam_field import SCHEMA as FIELD_SCHEMA, compile_field, evaluate_field
from .action_selection import SCHEMA as ACTION_SCHEMA, compile_action, evaluate_action


def _reject(value):
    raise ValueError(f"unsupported numeric token {value}")


def _unique(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "duplicate key")
    return data


def parse(text):
    return json.loads(text, parse_float=_reject, parse_constant=_reject, object_pairs_hook=_unique)


def read(path):
    return parse(Path(path).read_text(encoding="utf-8"))


def transitions(plan, observations):
    require(type(plan) is dict, "expected plan object")
    seam = plan.get("schema") == SCHEMA
    gel = plan.get("schema") == GEL_SCHEMA
    quantum = plan.get("schema") == Q_SCHEMA
    field = plan.get("schema") == FIELD_SCHEMA
    action = plan.get("schema") == ACTION_SCHEMA
    cases = compile_action(plan) if action else (compile_field(plan) if field else (compile_quantum(plan) if quantum else (compile_gel(plan) if gel else (compile_seams(plan) if seam else compile_plan(plan)))))
    derive = evaluate_action if action else (evaluate_field if field else (evaluate_quantum if quantum else (evaluate_gel if gel else (evaluate_seam if seam else evaluate))))
    digest = sha256_str(canonical_json(plan))
    require(type(observations) is list and len(observations) == len(cases),
            "wrong number of observations")
    for (key, case), obs in zip(cases.items(), observations, strict=True):
        require(type(obs) is dict and obs.get("id") == key, "case order mismatch")
        report = derive(case, obs)
        # This convention counts one comparison. The effect has no physical units.
        yield Transition({"type": plan["schema"], "plan_sha256": digest,
                          "observation": obs, "report": report}, 1)


def build(folder, plan, observations):
    """Validate the complete input before creating a new, single-writer journal."""
    batch = list(transitions(plan, observations))
    folder = Path(folder)
    folder.mkdir()
    init_ledger(str(folder), information_scalar=42, entropy0=0)
    for tau in batch:
        entry = append_transition(str(folder), tau)
    return entry.commit_hash


def replay(folder, plan, head=None):
    """Rebuild the expected whole IEL record and mathematical report from scratch."""
    folder = Path(folder)
    with (folder / LEDGER_FILE).open(encoding="utf-8") as stream:
        records = [parse(line) for line in stream]
    state = State(42, 0, 0)
    previous = "0" * 64
    require(not (folder / "genesis.json").exists(), "this profile uses fixed genesis")
    data = []
    for rec in records:
        fields(rec, "tau state_after entry")
        fields(rec["tau"], "payload effect_units")
        payload = rec["tau"]["payload"]
        fields(payload, "type plan_sha256 observation report")
        data.append(payload["observation"])
    results = []
    for i, (rec, tau) in enumerate(zip(records, transitions(plan, data), strict=True), 1):
        state = apply(state, tau)
        entry = commit_entry(i, previous, state, tau)
        expected = {"entry": entry.to_dict(), "state_after": state.to_dict(), "tau": tau.to_dict()}
        require(canonical_json(rec) == canonical_json(expected), f"event {i} fails typed replay")
        previous = entry.commit_hash
        r = tau.payload["report"]
        if plan["schema"] in (GEL_SCHEMA,Q_SCHEMA,FIELD_SCHEMA,ACTION_SCHEMA):
            results.append({"id": data[i-1]["id"], "kind": r["kind"],
                            "decision":r["decision"],"certified":r["certified"]})
            continue
        if plan["schema"] == SCHEMA:
            results.append({"id": data[i-1]["id"], "model": r["model"],
                            "evidence": r.get("evidence", "samples"), "claim": r["claim"],
                            "decision": r["decision"], "certified": r["certified"],
                            "all_depth": ({k: r["all_depth"][k] for k in ("normalized", "odd")}
                                          if r["all_depth"] else None),
                            "prefix": (r.get("observed_prefix") or r["prefix"])[r["claim"]]})
            continue
        probes = r["curvature"]["probes"]
        results.append({"id": data[i-1]["id"], "left": r["left"]["relation"]["verdict"],
                        "right": r["right"]["relation"]["verdict"],
                        "joint": r["joint"]["verdict"], "certified": r["joint_certified"],
                        "same_oriented_action": r["same_oriented_action"],
                        "same_parity": r["same_parity"],
                        "left_steps_ok": r["left"]["all_steps_compatible"],
                        "right_steps_ok": r["right"]["all_steps_compatible"],
                        "path_difference_rank": r["curvature"]["rank"],
                        "probe_horizon": probes["minimum_complete_horizon"],
                        "still_blind": probes["remaining_blind_dimension"],
                        "blind": r["curvature"]["minimum_extra_target"],
                        "joint_extra": r["joint"]["minimum_extra_joint"],
                        "local_extra": r["independent_sensors"]["minimum_extra"]})
    require(canonical_json(read(folder / STATE_FILE)) == canonical_json(state.to_dict()),
            "incorrect state snapshot")
    if head is not None:
        require(previous == head, "external head mismatch")
    flag = {GEL_SCHEMA:"all_gel_certified", SCHEMA:"all_seams_certified", Q_SCHEMA:"all_quantum_certified", FIELD_SCHEMA:"all_field_certified", ACTION_SCHEMA:"all_action_certified"}.get(plan["schema"],"all_joint_certified")
    return {"state": state.to_dict(), "head": previous, "head_compared": head is not None,
            "cases": results, flag: all(x["certified"] for x in results)}
