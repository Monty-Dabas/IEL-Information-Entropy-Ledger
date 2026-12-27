"""Exact evidence-before-action gate, shared by application adapters.

The registry belongs to the verifier/operator. The model may only propose a
claim id and scalar. Sources and the observation contract must be authenticated
outside this finite mathematical profile.
"""
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
import argparse
import json
import re

from iel1_core import State, Transition, apply, commit_entry, canonical_json
from .exact import mul, solve
from .model import decide, fields, number, require, wire

SCHEMA = "iel-application-gate/1"
ROOT = Path(__file__).with_name("examples") / "applications"


def parse(text):
    def unique(pairs):
        result = dict(pairs)
        require(len(result) == len(pairs), "duplicate key")
        return result

    def reject(_):
        raise ValueError("use exact integers or reduced rational strings")

    return json.loads(text, object_pairs_hook=unique, parse_float=reject, parse_constant=reject)


def read(path):
    with Path(path).open("rb") as stream:
        raw = stream.read(262145)
    require(len(raw) <= 262144, "evidence file exceeds limit")
    return parse(raw)


def digest(obj):
    return sha256(canonical_json(obj).encode("utf-8")).hexdigest()


def scalar(x):
    require(type(x) is int or (type(x) is str and len(x) <= 32), "invalid scalar")
    q = number(x)
    require(abs(q.numerator) <= 10**9 and q.denominator <= 10**9, "scalar exceeds profile")
    return q


def vector(x, n):
    require(type(x) is list and len(x) == n, "invalid dimension")
    return [scalar(v) for v in x]


def compile_registry(registry):
    fields(registry, "schema cases")
    require(registry["schema"] == SCHEMA, "unknown registry schema")
    cases = registry["cases"]
    require(type(cases) is list and 1 <= len(cases) <= 64, "invalid case count")
    result = {}
    for case in cases:
        fields(case, "id question unit source rows readings target")
        key = case["id"]
        require(type(key) is str and re.fullmatch(r"[a-z][a-z0-9-]{0,47}", key)
                and key not in result, "invalid or repeated case id")
        for name in ("question", "unit", "source"):
            require(type(case[name]) is str and 0 < len(case[name]) <= 240, "invalid case metadata")
        t = case["target"]
        require(type(t) is list and 1 <= len(t) <= 16, "invalid target")
        n = len(t)
        m = case["rows"]
        require(type(m) is list and len(m) <= 16, "too many observations")
        result[key] = (case, [vector(row, n) for row in m],
                       vector(case["readings"], len(m)), vector(t, n))
    return result


def evaluate(registry, request):
    cases = compile_registry(registry)
    fields(request, "claim_id value")
    key = request["claim_id"]
    require(type(key) is str and key in cases, "claim is not registered")
    case, a, y, t = cases[key]
    v = scalar(request["value"])
    # Augment x by the exact constant coordinate 1 so the candidate equality
    # is a homogeneous residual, as required by the covariant IEL decision.
    m = [row + [Fraction(0)] for row in a] + [[Fraction(0)] * len(t) + [Fraction(1)]]
    readings = y + [Fraction(1)]
    r = [t + [-v]]
    x, contradiction = solve(m, readings)
    if x is None:
        report = {"verdict": "EVIDENCE_CONFLICT", "contradiction": contradiction}
        require(not any(mul([contradiction], m)[0]) and
                sum(w*b for w, b in zip(contradiction, readings, strict=True)), "bad conflict witness")
        decision = "RECHECK_SOURCE"
    else:
        report = decide(m, readings, r)
        decision = {"FORCED":"RELEASE_TYPED_VALUE", "INCOMPATIBLE":"REJECT_VALUE",
                    "UNDETERMINED":"REQUEST_EVIDENCE"}[report["verdict"]]
    reliable_value = wire(v) if decision == "RELEASE_TYPED_VALUE" else None
    payload = {"type": SCHEMA, "registry_sha256": digest(registry), "request": request,
               "case": {"id": key, "question": case["question"], "unit": case["unit"],
                        "source": case["source"]},
               "report": wire(report), "decision": decision, "released_value": reliable_value}
    # Commit the result, including every nonadmission, to the unchanged IEL core.
    tau = Transition(payload, 1)
    state = apply(State(42, 0, 0), tau)
    entry = commit_entry(1, "0"*64, state, tau)
    return {"record": {"tau": tau.to_dict(), "state_after": state.to_dict(),
                       "entry": entry.to_dict()}, "head": entry.commit_hash}


def replay(registry, certificate, expected_head):
    fields(certificate, "record head")
    require(type(expected_head) is str and re.fullmatch("[0-9a-f]{64}", expected_head),
            "independently retained head required")
    request = certificate["record"]["tau"]["payload"]["request"]
    actual = evaluate(registry, request)
    require(canonical_json(certificate) == canonical_json(actual), "typed evidence replay failed")
    require(actual["head"] == expected_head, "external head mismatch")
    return actual


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="cmd", required=True)
    run = commands.add_parser("evaluate")
    run.add_argument("registry")
    run.add_argument("request")
    rep = commands.add_parser("replay")
    rep.add_argument("registry")
    rep.add_argument("certificate")
    rep.add_argument("--head", required=True)
    commands.add_parser("check")
    args = parser.parse_args()
    if args.cmd == "evaluate":
        result = evaluate(read(args.registry), read(args.request))
    elif args.cmd == "replay":
        result = replay(read(args.registry), read(args.certificate), args.head)
    else:
        registry = read(ROOT / "registry.json")
        requests = read(ROOT / "requests.json")
        results = [evaluate(registry, req) for req in requests]
        require(canonical_json(results) == canonical_json(read(ROOT / "certificate.json")),
                "frozen application certificate mismatch")
        result = {"cases": len(results), "decisions":
                  [c["record"]["tau"]["payload"]["decision"] for c in results]}
    print(canonical_json(result))


if __name__ == "__main__":
    main()
