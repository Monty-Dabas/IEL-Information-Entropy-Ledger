"""Replay all frozen application receipts, exact optimum and negative controls."""
from copy import deepcopy
from fractions import Fraction
from random import Random
import unittest
import json

from .adaptive_evidence import SCHEMA, minimum_plan, exhaustive_plan, plan
from .application_gate import ROOT, read, evaluate, digest
from .exact import rank


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def check(ok, label):
    if not ok:
        raise ValueError(label)


def catalog(key, rows):
    return {"schema": SCHEMA, "case_id": key,
            "probes": [{"id": "probe-"+str(i), "row": r} for i, r in enumerate(rows)]}


def replay():
    registry = read(ROOT / "registry.json")
    frozen = read(ROOT / "certificate.json")
    check([evaluate(registry, q) for q in read(ROOT / "requests.json")] == frozen,
          "frozen receipts changed")
    reports = [plan(registry, catalog(c["id"], []), c["id"]) for c in registry["cases"]]
    check(sum(r["status"] == "ALREADY_DETERMINED" for r in reports) == 7, "determined cases")
    check(sum(r["status"] == "CATALOG_INSUFFICIENT" for r in reports) == 2, "missing cases")
    check(sum(r["status"] == "RECHECK_SOURCE" for r in reports) == 1, "conflict case")
    grid = plan(registry, catalog("grid-site", [[1,1], [1,0], [0,1]]), "grid-site")
    check(grid["selected"] == ["probe-1"] and grid["minimum_count"] == 1, "grid selection")
    q = {"claim_id": "grid-site", "value": 50}
    def decision(r, q):
        return evaluate(r, q)["record"]["tau"]["payload"]["decision"]
    check(decision(registry, q) == "REQUEST_EVIDENCE", "pre-reading decision")
    acquired = deepcopy(registry)
    source = next(c for c in registry["cases"] if c["id"] == "grid-completed")
    case = next(c for c in acquired["cases"] if c["id"] == "grid-site")
    case["rows"], case["readings"] = deepcopy(source["rows"]), deepcopy(source["readings"])
    check(decision(acquired, q) == "RELEASE_TYPED_VALUE", "actual gate after archived synthetic reading")
    check(decision(acquired, dict(q, value=49)) == "REJECT_VALUE", "wrong value after reading")
    case["rows"].append([1,0]); case["readings"].append(71)
    check(decision(acquired, q) == "RECHECK_SOURCE", "contradictory new source")
    ai = plan(registry, catalog("ai-missing", [[1,0], [0,1]]), "ai-missing")
    check(ai["selected"] == ["probe-1"], "AI request for unavailable evidence")
    check(all(not r["release_authorized"] for r in reports + [grid, ai]), "planner cannot release")
    # Restricted catalogs: one missing target dimension may require two rows.
    fixtures = [
        ("restricted", [], [[1,0]], [[1,1],[0,1]]),
        ("joint", [[1,0,0]], [[0,1,0],[0,0,1]], [[1,0,0]]*8+[[0,1,0],[0,0,1]]),
        ("blind", [[1,0]], [[0,1]], [[2,0],[-1,0]]),
        ("zero", [], [[0,0]], []),
        ("fractional", [[Fraction(1,2), 0]], [[0,1]], [[0,Fraction(2,3)]]),
        ("duplicate", [], [[1,0]], [[1,0],[1,0]]),
        ("linear-combination", [], [[1,1]], [[1,0],[0,1],[1,1]]),
    ]
    rng = Random(20261230)
    for i in range(120):
        n = rng.randint(1,4)
        def rows(k):
            return [[rng.randint(-1,1) for _ in range(n)] for _ in range(k)]
        fixtures.append(("seed-"+str(i), rows(rng.randrange(4)),
                         rows(rng.randint(1,3)), rows(rng.randrange(7))))
    records = []
    for label, a, targets, bank in fixtures:
        chosen, d, w, calls = minimum_plan(a, targets, bank)
        baseline, bcalls = exhaustive_plan(a, targets, bank)
        check(chosen == baseline, label+" baseline mismatch")
        check(d == rank(a+targets)-rank(a), label+" rank defect")
        if chosen is None:
            check(w is not None and all(dot(r,w)==0 for r in a+bank)
                  and any(dot(r,w)!=0 for r in targets), label+" witness")
        else:
            check(d <= len(chosen) and rank(a+[bank[i] for i in chosen]) ==
                  rank(a+[bank[i] for i in chosen]+targets), label+" sufficiency")
        records.append({"id": label, "minimum": chosen, "defect": d,
                        "adaptive_reductions": calls, "exhaustive_reductions": bcalls})
    check(records[0]["defect"] == 1 and records[0]["minimum"] == [0,1], "restricted gap")
    return {"schema":"iel-adaptive-evidence-certificate/1", "registry_sha256": digest(registry),
            "frozen_receipts":len(frozen), "registry_statuses":reports, "grid_plan":grid,
            "grid_before_after":["REQUEST_EVIDENCE","RELEASE_TYPED_VALUE","REJECT_VALUE","RECHECK_SOURCE"],
            "ai_plan":ai, "matched_cases":len(records), "records":records,
            "totals":{"adaptive_reductions":sum(r["adaptive_reductions"] for r in records),
                      "exhaustive_reductions":sum(r["exhaustive_reductions"] for r in records),
                      "adaptive_fewer":sum(r["adaptive_reductions"] < r["exhaustive_reductions"] for r in records),
                      "adaptive_more":sum(r["adaptive_reductions"] > r["exhaustive_reductions"] for r in records)}}


class AdaptiveTests(unittest.TestCase):
    def test_certificate(self):
        actual = replay()
        self.assertEqual(actual, read(ROOT / "adaptive_certificate.json"))

    def test_untrusted_input(self):
        r = read(ROOT / "registry.json")
        for bad in (catalog("ai-library", [[1.0]]), catalog("ai-library", [[True]]),
                    catalog("ai-library", [[1]]) | {"reading":2},
                    catalog("ai-missing", [[1]]), catalog("ai-library", [[1]]*16)):
            with self.assertRaises(ValueError):
                plan(r, bad, "ai-library")

    def test_basis_change(self):
        # All rows transformed by the same invertible rational coordinate map.
        a, t, b = [[1,1]], [[0,1]], [[1,1],[1,0],[0,1]]
        def transform(rows):
            return [[x, x+y] for x,y in rows]
        self.assertEqual(minimum_plan(a,t,b)[:2],
                         minimum_plan(transform(a), transform(t), transform(b))[:2])


if __name__ == "__main__":
    print(json.dumps(replay(), sort_keys=True, indent=2))
