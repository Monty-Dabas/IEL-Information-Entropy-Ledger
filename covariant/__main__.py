"""Create or replay exact comparison journals using the IEL-1 implementation."""
import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from iel1_core import canonical_json
from iel1_storage_v2 import verify_ledger

from .ledger import build, read, replay
from .model import compile_plan, evaluate, require

HERE = Path(__file__).parent / "examples"


def check():
    plan, data = read(HERE / "plan.json"), read(HERE / "readings.json")
    expected = read(HERE / "certificate.json")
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
    verify.add_argument("--require-all", action="store_true", help="exit 3 unless every joint claim holds")
    args = parser.parse_args()
    try:
        if args.operation == "check":
            result = check()
        elif args.operation == "example":
            check()
            cases = compile_plan(read(HERE / "plan.json"))
            observations = read(HERE / "readings.json")
            require(args.label in cases, "unknown example")
            observation = next(x for x in observations if x["id"] == args.label)
            result = {"observation": observation, "report": evaluate(cases[args.label], observation)}
        elif args.operation == "build":
            plan = read(args.plan)
            head = build(args.folder, plan, read(args.readings))
            result = replay(args.folder, plan, head)
        else:
            result = replay(args.folder, read(args.plan), args.head)
        print(json.dumps(result, indent=2, sort_keys=True))
        if args.operation == "verify" and args.require_all and not result["all_joint_certified"]:
            return 3
    except (ValueError, OSError, ArithmeticError, TypeError, KeyError) as exc:
        parser.exit(2, f"FAIL: {exc}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
