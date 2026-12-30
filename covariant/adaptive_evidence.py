"""Operator-only exact next-observation planning; never a release decision."""
import argparse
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


def plan(registry, catalog, case_id):
    """Only a trusted operator may select registry/catalog; untrusted model sends no rows."""
    cases = compile_registry(registry)
    require(type(case_id) is str and case_id in cases, "unknown case")
    fields(catalog, "schema case_id probes")
    require(catalog["schema"] == SCHEMA and catalog["case_id"] == case_id, "wrong catalog")
    _, a, y, t = cases[case_id]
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
    chosen, d, blind, calls = minimum_plan(a, [t], bank)
    if chosen is None:
        return dict(result, status="CATALOG_INSUFFICIENT", residual_rank=d,
                    witness=wire(blind), reductions=calls)
    return dict(result, status="ACQUIRE_EVIDENCE" if chosen else "ALREADY_DETERMINED",
                selected=[names[i] for i in chosen], residual_rank=d,
                minimum_count=len(chosen), reductions=calls)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry")
    parser.add_argument("catalog")
    parser.add_argument("case_id")
    args = parser.parse_args()
    print(canonical_json(plan(read(args.registry), read(args.catalog), args.case_id)))


if __name__ == "__main__":
    main()
