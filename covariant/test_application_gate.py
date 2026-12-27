from copy import deepcopy
from fractions import Fraction
import unittest
from iel1_core import State, Transition, apply, commit_entry

from .application_gate import ROOT, evaluate, parse, read, replay


def payload(c):
    return c["record"]["tau"]["payload"]


class GateTests(unittest.TestCase):
    def setUp(self):
        self.registry = read(ROOT / "registry.json")

    def test_frozen(self):
        cases = read(ROOT / "requests.json")
        actual = [evaluate(self.registry, x) for x in cases]
        self.assertEqual(actual, read(ROOT / "certificate.json"))
        self.assertEqual([payload(x)["decision"] for x in actual],
                         ["RELEASE_TYPED_VALUE","REJECT_VALUE","REQUEST_EVIDENCE",
                          "RELEASE_TYPED_VALUE","REQUEST_EVIDENCE","RELEASE_TYPED_VALUE",
                          "RELEASE_TYPED_VALUE","REJECT_VALUE","RELEASE_TYPED_VALUE",
                          "RECHECK_SOURCE","RELEASE_TYPED_VALUE","RELEASE_TYPED_VALUE"])
        for c in actual:
            self.assertEqual(replay(self.registry,c,c["head"]),c)

    def test_false_rehashed_result_and_head(self):
        good = evaluate(self.registry, {"claim_id":"grid-site","value":50})
        bad = deepcopy(good)
        pl = payload(bad)
        pl["decision"], pl["released_value"] = "RELEASE_TYPED_VALUE", 50
        tau = Transition(pl, 1)
        state = apply(State(42,0,0),tau)
        entry = commit_entry(1,"0"*64,state,tau)
        bad["record"]["entry"] = entry.to_dict()
        bad["head"] = entry.commit_hash
        with self.assertRaisesRegex(ValueError,"typed"):
            replay(self.registry,bad,bad["head"])
        with self.assertRaisesRegex(ValueError,"head"):
            replay(self.registry,good,"0"*64)

    def test_no_reading_and_conflicting_reading(self):
        r = deepcopy(self.registry)
        case = r["cases"][0]
        case["rows"], case["readings"] = [], []
        c = evaluate(r,{"claim_id":"ai-library","value":2})
        self.assertEqual(payload(c)["decision"],"REQUEST_EVIDENCE")
        case["rows"], case["readings"] = [[1],[1]],[2,3]
        c = evaluate(r,{"claim_id":"ai-library","value":2})
        self.assertEqual(payload(c)["decision"],"RECHECK_SOURCE")

    def test_invertible_basis_change(self):
        r = deepcopy(self.registry)
        case = next(c for c in r["cases"] if c["id"]=="grid-completed")
        # x = [[1,1],[0,1]] z, so both the cut and target transform.
        case["rows"] = [[1,2],[1,1]]
        case["target"] = [0,1]
        for v in (50,49):
            request={"claim_id":"grid-completed","value":v}
            self.assertEqual(payload(evaluate(r,request))["decision"],
                             payload(evaluate(self.registry,request))["decision"])

    def test_evidence_is_not_prompt(self):
        for fields in ({"claim_id":"ai-library","value":2,"rows":[[1]]},
                       {"claim_id":"new","value":2},
                       {"claim_id":"ai-library","value":True},
                       {"claim_id":"ai-library","value":2.0},
                       {"claim_id":"ai-library","value":"2/1"}):
            with self.assertRaises(ValueError):
                evaluate(self.registry,fields)
        with self.assertRaises(ValueError):
            parse('{"value":1,"value":2}')

    def test_exact_fraction(self):
        for v,want in [("15/2","RELEASE_TYPED_VALUE"),("7501/1000","REJECT_VALUE")]:
            c=evaluate(self.registry,{"claim_id":"climate-reading","value":v})
            self.assertEqual(payload(c)["decision"],want)

    def test_registry_is_committed(self):
        c=evaluate(self.registry,{"claim_id":"ai-library","value":2})
        r=deepcopy(self.registry)
        r["cases"][0]["source"]="Different source"
        with self.assertRaisesRegex(ValueError,"typed"):
            replay(r,c,c["head"])


if __name__ == "__main__":
    unittest.main()
