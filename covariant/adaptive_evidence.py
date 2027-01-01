"""Operator-only exact next-observation planning; never a release decision."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from fractions import Fraction
from itertools import combinations
import re

from .application_gate import compile_registry, digest, read, vector
from .exact import _reduce, rank, solve
from .model import fields, require, wire
from iel1_core import canonical_json

SCHEMA = "iel-adaptive-evidence/1"


def minimum_plan(a, targets, bank):
    """Minimum cardinality, then earliest catalog indices; exact rational rows."""
    n = len(targets[0])
    calls = 0

    def basis(rows):
        nonlocal calls
        calls += 1
        reduced, pivots = _reduce(rows, n)
        return reduced[:len(pivots)]

    def deficit(u):
        return len(basis(u + targets)) - len(u)

    u = basis(a)
    d = deficit(u)
    if deficit(basis(u + bank)):
        for t in targets:
            if len(basis(u + bank + [t])) > len(basis(u + bank)):
                witness, _ = solve(u + bank + [t], [0]*(len(u)+len(bank))+[1])
                require(witness is not None, "missing blind witness")
                return None, d, witness, calls

    def search(u, start, remaining):
        need = deficit(u)
        if not need:
            return []
        if need > remaining or len(bank)-start < remaining:
            return None
        if deficit(basis(u + bank[start:])):
            return None
        for i in range(start, len(bank)-remaining+1):
            v = basis(u + [bank[i]])
            if len(v) == len(u):
                continue
            tail = search(v, i+1, remaining-1)
            if tail is not None:
                return [i] + tail
        return None

    for size in range(d, len(bank)+1):
        result = search(u, 0, size)
        if result is not None:
            return result, d, None, calls
    raise ArithmeticError("reachable target lost")


def exhaustive_plan(a, targets, bank):
    """Matched conventional exact subset enumeration; same feasibility and objective."""
    calls = 0
    for k in range(len(bank)+1):
        for subset in combinations(range(len(bank)), k):
            rows = a + [bank[i] for i in subset]
            calls += 2
            if rank(rows) == rank(rows + targets):
                return list(subset), calls
    return None, calls


def _engine(root):
    """Load the operator-selected, source-pinned canonical recognition code."""
    manifest = json.loads(Path(__file__).with_name("ure_engine_sources.json").read_text())
    root = Path(root).resolve(strict=True)
    require(root.is_dir(), "RKF checkout must be a directory")
    for file, digest_expected in manifest["files"].items():
        p = root / file
        require(p.is_file() and hashlib.sha256(p.read_bytes()).hexdigest() == digest_expected,
                "pinned RKF source missing or changed: " + file)
        module = file.removesuffix(".py").replace("/", ".").removesuffix(".__init__")
        if module in sys.modules:
            origin = getattr(sys.modules[module], "__file__", None)
            require(origin is not None and Path(origin).resolve() == p.resolve(),
                    "another RKF checkout is already loaded")
    sys.path.insert(0, str(root))
    try:
        from applications.recognition_unified import purpose_network, representation, engine, fast
    finally:
        sys.path.pop(0)
    return manifest["revision"], purpose_network, representation, engine, fast


def _ure_plan(a, y, t, bank, unit, record, checkout):
    """Use existing typed URE views and PDRC for the operator's catalog."""
    revision, pn, rep, u, fast = _engine(checkout)
    n = len(t)
    src = rep.Schema("iel-observation/" + record, tuple(rep.Axis(str(i), unit) for i in range(n)))

    def view(name, row):
        return rep.make_view(src, name, (rep.Axis(name, unit),), (row,))

    target = view("target", t)
    facts = {"target": target}
    known = {}
    for i, (row, value) in enumerate(zip(a, y, strict=True)):
        key = f"observed-{i:02d}"
        facts[key] = view(key, row)
        known[key] = rep.Encoded(facts[key], record, fast.Vector.from_values((value,)))
    recipes = []
    for i, row in enumerate(bank):
        key = f"probe-{i:02d}"
        facts[key] = view(key, row)
        recipes.append(pn.Recipe(key, (), (key,), 1, "read"))
    network = pn.Network(facts, recipes)
    network.validate(known, record)
    purpose = pn.compile_purpose(target)
    result = network.plan(purpose, known)
    residual = len(u.basis(a + [t], n)) - len(u.basis(a, n))
    info = {"engine": "PDRC", "engine_revision": revision, "explored_states": result.explored,
            "residual_rank": residual}
    if result.status == "FAIL":
        # Preserve the existing IEL exact blind witness, not just a status bit.
        witness, _ = solve(a + bank + [t], [0]*(len(a)+len(bank))+[1])
        require(witness is not None, "missing blind witness")
        return dict(info, status="CATALOG_INSUFFICIENT", witness=wire(witness)), []
    if result.status == "HOLD":
        return dict(info, status="HOLD"), []
    chosen = [int(k.removeprefix("probe-")) for k in result.order]
    require(result.cost == len(chosen) and len(set(chosen)) == len(chosen), "invalid recognition plan")
    return dict(info, status="ACQUIRE_EVIDENCE" if chosen else "ALREADY_DETERMINED",
                minimum_count=len(chosen)), chosen


def plan(registry, catalog, case_id, *, rkf_checkout=None):
    """Only a trusted operator may select registry/catalog; untrusted model sends no rows."""
    cases = compile_registry(registry)
    require(type(case_id) is str and case_id in cases, "unknown case")
    fields(catalog, "schema case_id probes")
    require(catalog["schema"] == SCHEMA and catalog["case_id"] == case_id, "wrong catalog")
    case, a, y, t = cases[case_id]
    probes = catalog["probes"]
    require(type(probes) is list and len(probes) <= 16, "invalid catalog size")
    names, bank = [], []
    for p in probes:
        fields(p, "id row")
        key = p["id"]
        require(type(key) is str and re.fullmatch(r"[a-z][a-z0-9-]{0,47}", key)
                and key not in names, "invalid probe id")
        names.append(key)
        bank.append(vector(p["row"], len(t)))
    # Preserve the source gate's 16-row profile, including the post-acquisition registry.
    require(len(a)+len(bank) <= 16, "catalog exceeds observation profile")
    result = {"schema": SCHEMA, "case_id": case_id, "registry_sha256": digest(registry),
              "catalog_sha256": digest(catalog), "selected": [], "release_authorized": False}
    x, w = solve(a, y) if a else ([Fraction(0)]*len(t), None)
    if x is None:
        return dict(result, status="RECHECK_SOURCE", witness=wire(w))
    if rkf_checkout is not None:
        info, chosen = _ure_plan(a, y, t, bank, case["unit"], result["registry_sha256"] + "/" + case_id, rkf_checkout)
        return dict(result, **info, selected=[names[i] for i in chosen])
    chosen, d, blind, calls = minimum_plan(a, [t], bank)
    if chosen is None:
        return dict(result, status="CATALOG_INSUFFICIENT", residual_rank=d,
                    witness=wire(blind), reductions=calls)
    return dict(result, status="ACQUIRE_EVIDENCE" if chosen else "ALREADY_DETERMINED",
                selected=[names[i] for i in chosen], residual_rank=d,
                minimum_count=len(chosen), reductions=calls)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rkf-checkout", help="use the current pinned recognition engine (operator only)")
    parser.add_argument("registry")
    parser.add_argument("catalog")
    parser.add_argument("case_id")
    args = parser.parse_args()
    print(canonical_json(plan(read(args.registry), read(args.catalog), args.case_id, rkf_checkout=args.rkf_checkout)))


if __name__ == "__main__":
    main()
