"""Create or replay exact comparison journals using the IEL-1 implementation."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from iel1_core import canonical_json
from iel1_storage_v2 import verify_ledger

from .ledger import build, read, replay
from .model import compile_plan, evaluate, require
from .seam import compile_seams, evaluate_seam
from .gel import compile_gel, evaluate_gel
from .quantum_seam import compile_quantum, evaluate_quantum
from .seam_field import compile_field, evaluate_field
from .action_selection import compile_action, evaluate_action

HERE = Path(__file__).parent / "examples"


def check(examples=HERE):
    plan, data = read(examples / "plan.json"), read(examples / "readings.json")
    expected = read(examples / "certificate.json")
    with TemporaryDirectory() as tmp:
        folder = Path(tmp) / "new"
        head = build(folder, plan, data)
        base = verify_ledger(str(folder))
        require(base["ok"] and base["last_commit_hash"] == head, "base replay failed")
        result = replay(folder, plan, expected["head"])
        require(canonical_json(result) == canonical_json(expected), "fixture mismatch")
        return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="operation", required=True)
    sub.add_parser("check", help="reproduce the published synthetic certificate")
    sub.add_parser("check-action", help="rebuild action selection certificate")
    sub.add_parser("action", help="inspect action selection case").add_argument("label")
    sub.add_parser("check-field", help="rebuild seam field certificate")
    sub.add_parser("field", help="inspect seam field case").add_argument("label")
    sub.add_parser("check-quantum-seam", help="rebuild quantum seam certificate")
    sub.add_parser("quantum-seam", help="inspect one quantum seam case").add_argument("label")
    sub.add_parser("check-gel", help="rebuild the GEL certificate")
    sub.add_parser("gel", help="inspect a GEL certificate").add_argument("label")
    sub.add_parser("check-seams", help="rebuild the exact tower examples")
    sub.add_parser("seam", help="show a specific tower certificate").add_argument("label")
    case = sub.add_parser("example", help="show the exact witnesses for one published case")
    case.add_argument("label")
    create = sub.add_parser("build", help="create a new journal")
    create.add_argument("plan")
    create.add_argument("readings")
    create.add_argument("folder")
    verify = sub.add_parser("verify", help="verify a journal against a separate plan")
    verify.add_argument("plan")
    verify.add_argument("folder")
    verify.add_argument("--head", help="exact independently retained final commitment")
    verify.add_argument("--require-all", action="store_true", help="exit 3 unless every requested claim is certified")
    args = parser.parse_args()
    try:
        if args.operation == "check":
            result = check()
        elif args.operation == "check-seams":
            result = check(HERE / "seams")
        elif args.operation == "check-action":
            result = check(HERE / "action-selection")
        elif args.operation == "action":
            examples = HERE / "action-selection"
            check(examples)
            cases = compile_action(read(examples / "plan.json"))
            require(args.label in cases,"unknown action case")
            observation = next(x for x in read(examples / "readings.json") if x["id"] == args.label)
            result = {"observation":observation,"report":evaluate_action(cases[args.label],observation)}
        elif args.operation == "check-field":
            result = check(HERE / "seam-field")
        elif args.operation == "field":
            examples = HERE / "seam-field"
            check(examples)
            cases = compile_field(read(examples / "plan.json"))
            require(args.label in cases,"unknown field case")
            observation = next(x for x in read(examples / "readings.json") if x["id"] == args.label)
            result = {"observation":observation,"report":evaluate_field(cases[args.label],observation)}
        elif args.operation == "check-quantum-seam":
            result = check(HERE / "quantum-seam")
        elif args.operation == "quantum-seam":
            examples = HERE / "quantum-seam"
            check(examples)
            cases = compile_quantum(read(examples / "plan.json"))
            require(args.label in cases,"unknown quantum seam case")
            observation = next(x for x in read(examples / "readings.json") if x["id"] == args.label)
            result = {"observation":observation,"report":evaluate_quantum(cases[args.label],observation)}
        elif args.operation == "check-gel":
            result = check(HERE / "gel")
        elif args.operation == "gel":
            examples = HERE / "gel"
            check(examples)
            cases = compile_gel(read(examples / "plan.json"))
            require(args.label in cases, "unknown GEL case")
            observation = next(x for x in read(examples / "readings.json") if x["id"] == args.label)
            result = {"observation":observation,"report":evaluate_gel(cases[args.label],observation)}
        elif args.operation in ("example", "seam"):
            seam = args.operation == "seam"
            examples = HERE / "seams" if seam else HERE
            check(examples)
            compile_cases, derive = (compile_seams, evaluate_seam) if seam else (compile_plan, evaluate)
            cases = compile_cases(read(examples / "plan.json"))
            observations = read(examples / "readings.json")
            require(args.label in cases, "unknown example")
            observation = next(x for x in observations if x["id"] == args.label)
            result = {"observation": observation, "report": derive(cases[args.label], observation)}
        elif args.operation == "build":
            plan = read(args.plan)
            head = build(args.folder, plan, read(args.readings))
            result = replay(args.folder, plan, head)
        else:
            result = replay(args.folder, read(args.plan), args.head)
        print(json.dumps(result, indent=2, sort_keys=True))
        if args.operation == "verify" and args.require_all and not all(
                row["certified"] for row in result["cases"]):
            return 3
    except (ValueError, OSError, ArithmeticError, TypeError, KeyError) as exc:
        parser.exit(2, f"FAIL: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
