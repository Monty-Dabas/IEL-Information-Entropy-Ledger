"""Dedicated, deterministic IEL-1 journals for finite transport comparisons."""
import json
from pathlib import Path

from iel1_core import State, Transition, apply, canonical_json, commit_entry, sha256_str
from iel1_storage_v2 import LEDGER_FILE, STATE_FILE, append_transition, init_ledger

from .model import compile_plan, evaluate, fields, require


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
    cases = compile_plan(plan)
    digest = sha256_str(canonical_json(plan))
    require(type(observations) is list and len(observations) == len(cases),
            "wrong number of observations")
    for (key, case), obs in zip(cases.items(), observations, strict=True):
        fields(obs, "id source target")
        require(obs["id"] == key, "case order mismatch")
        report = evaluate(case, obs)
        # This convention counts one comparison. The effect has no physical units.
        yield Transition({"type": "covariant-iel/1", "plan_sha256": digest,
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
    return {"state": state.to_dict(), "head": previous, "head_compared": head is not None,
            "cases": results, "all_joint_certified": all(x["certified"] for x in results)}
