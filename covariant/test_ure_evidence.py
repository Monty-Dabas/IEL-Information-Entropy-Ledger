"""Integration of the existing IEL planner with the pinned recognition kernel."""
from copy import deepcopy
from fractions import Fraction
import os
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory
import unittest

from .adaptive_evidence import plan, exhaustive_plan
from .application_gate import ROOT, read, evaluate
from .test_adaptive_evidence import catalog, dot


class RecognitionInterfaceTests(unittest.TestCase):
    def setUp(self):
        self.root = Path(os.environ["IEL_RKF_ROOT"])
        self.registry = read(ROOT / "registry.json")

    def engine(self, key, rows, registry=None):
        return plan(registry or self.registry, catalog(key, rows), key, rkf_checkout=self.root)

    def test_frozen_examples_and_missing_evidence(self):
        for case in self.registry["cases"]:
            key = case["id"]
            old = plan(self.registry, catalog(key, []), key)
            new = self.engine(key, [])
            self.assertEqual(new["status"], old["status"])
            self.assertEqual(new["selected"], old["selected"])
            self.assertFalse(new["release_authorized"])
        grid = self.engine("grid-site", [[1,1],[1,0],[0,1]])
        self.assertEqual(grid["selected"], ["probe-1"])
        self.assertEqual(grid["engine"], "PDRC")
        self.assertEqual(grid["minimum_count"], 1)
        blind = self.engine("ai-missing", [[1,0],[2,0]])
        self.assertEqual(blind["status"], "CATALOG_INSUFFICIENT")
        self.assertEqual(dot([1,0], blind["witness"]), 0)
        self.assertNotEqual(dot([0,1], blind["witness"]), 0)
        # The planner cannot fabricate data or release the candidate.
        request = {"claim_id":"grid-site", "value":50}
        def decision(registry, req):
            return evaluate(registry, req)["record"]["tau"]["payload"]["decision"]
        self.assertEqual(decision(self.registry,request), "REQUEST_EVIDENCE")
        updated = deepcopy(self.registry)
        target = next(c for c in updated["cases"] if c["id"]=="grid-site")
        source = next(c for c in updated["cases"] if c["id"]=="grid-completed")
        target["rows"], target["readings"] = deepcopy(source["rows"]), deepcopy(source["readings"])
        self.assertEqual(decision(updated,request), "RELEASE_TYPED_VALUE")
        self.assertEqual(decision(updated,dict(request,value=49)), "REJECT_VALUE")
        self.assertEqual([evaluate(self.registry,q) for q in read(ROOT/"requests.json")],
                         read(ROOT/"certificate.json"))

    def test_matched_plans(self):
        rng = Random(20270101)
        cases = [([], [1,0], [[1,1],[0,1]]),
                 ([], [1,0], [[1,0],[1,0]]),
                 ([[1,0]], [0,1], [[1,0]]),
                 ([], [0,0], []),
                 ([[1,0]], [0,1], [[0,1],[1,0]])]
        for _ in range(80):
            n = rng.randrange(1,5)
            def rows(k): return [[rng.randrange(-2,3) for _ in range(n)] for _ in range(k)]
            cases.append((rows(rng.randrange(4)), rows(1)[0], rows(rng.randrange(7))))
        for a,t,bank in cases:
            reg = {"schema":self.registry["schema"], "cases":[{"id":"test", "question":"test",
                   "unit":"u", "source":"synthetic exact", "rows":a,"readings":[0]*len(a),"target":t}]}
            old = plan(reg,catalog("test",bank),"test")
            got = self.engine("test",bank,reg)
            ref,_ = exhaustive_plan(a,[t],bank)
            self.assertEqual(got["status"], old["status"])
            self.assertEqual(got["selected"], old["selected"])
            self.assertEqual(got["residual_rank"], old["residual_rank"])
            self.assertFalse(got["release_authorized"])
            if ref is None:
                self.assertEqual(got["status"], "CATALOG_INSUFFICIENT")
                self.assertTrue(all(dot(r,list(map(Fraction,got["witness"])))==0 for r in a+bank))
                self.assertEqual(dot(t,list(map(Fraction,got["witness"]))),1)
            else:
                self.assertEqual(got["selected"],["probe-"+str(i) for i in ref])
                self.assertEqual(got["minimum_count"],len(ref))

    def test_refusals(self):
        with TemporaryDirectory() as missing:
            with self.assertRaisesRegex(ValueError, "pinned RKF"):
                plan(self.registry,catalog("grid-site",[[0,1]]),"grid-site",rkf_checkout=missing)
        with self.assertRaises(ValueError):
            self.engine("grid-site", [[True,1]])
        with self.assertRaises(ValueError):
            self.engine("grid-site", [[1]])
        conflict = self.engine("conflicting-meter",[[1]])
        self.assertEqual(conflict["status"], "RECHECK_SOURCE")
        self.assertNotIn("engine",conflict)
        self.assertFalse(conflict["release_authorized"])
