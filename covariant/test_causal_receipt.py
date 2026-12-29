import unittest
from copy import deepcopy
from functools import lru_cache
from covariant.causal_receipt import *

class CausalReceiptTests(unittest.TestCase):
    def test_native_supports(self):
        a,p=example()
        r=compile_relation(a,p)
        expected={frozenset(((0,3),(1,3),(2,3),(3,4))),frozenset(((0,4),(1,4),(2,4),(3,4)))}
        self.assertEqual(set(r[(0,2)]),expected)
        self.assertEqual(set(r[(1,2)]),expected)
        self.assertEqual(len(r),9)
        self.assertEqual(len([e for e,h in r.items() if h==(frozenset(),)]),7)
        @lru_cache(None)
        def count(s):
            if s==frozenset(r): return 1
            return sum(count(s|{e}) for e,h in r.items() if e not in s and any(k<=s for k in h))
        self.assertEqual(count(frozenset()),38304)

    def test_receipts(self):
        a,p=example()
        first,second,invalid,incomplete,duplicate=demo()
        decisions=[x["record"]["tau"]["payload"]["decision"] for x in demo()]
        self.assertEqual(decisions,["COMPLETE_LOGICAL_PROOF","COMPLETE_LOGICAL_PROOF",
                                    "REJECT_HISTORY","INCOMPLETE_PROOF","REJECT_HISTORY"])
        self.assertEqual(first["record"]["state_after"],second["record"]["state_after"])
        self.assertNotEqual(first["head"],second["head"])
        self.assertEqual(replay(a,p,first,first["head"]),first)
        with self.assertRaises(ValueError): replay(a,p,second,first["head"])
        altered=deepcopy(first)
        altered["record"]["tau"]["payload"]["step_status"][0]="MISSING_SUPPORT"
        with self.assertRaises(ValueError): replay(a,p,altered,first["head"])

    def test_unmarked_symmetry_and_no_forgery(self):
        a=[[0,1],[1,0]]
        self.assertEqual(compile_relation(a,[[0,1]]),{})
        self.assertEqual(evaluate(a,[[0,1]],[[0,1]])["record"]["tau"]["payload"]["decision"],"REJECT_HISTORY")
        for invalid in ([[True,1]], [[1,0]], [[0,0]]):
            with self.assertRaises(ValueError): evaluate(a,[[0,1]],invalid)
        with self.assertRaises(ValueError): compile_relation(a,[[0],[0]])
