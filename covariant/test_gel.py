"""Exact controls for recovery, generator changes and completion."""
import unittest
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory

from . import exact as m
from .__main__ import HERE, check
from .gel import recover, euler, completion, compile_gel, evaluate_gel
from .ledger import build, read, replay, transitions
from iel1_storage_v2 import init_ledger, append_transition, verify_ledger

I=m.eye(2)
Z=m.zeros(2,2)
N=[[0,1],[0,0]]
R=[[0,-1],[1,0]]
S=[[1,1],[0,1]]


class GELTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan=read(HERE/"gel/plan.json")
        cls.obs=read(HERE/"gel/readings.json")
        cls.reports={t.payload["observation"]["id"]:t.payload["report"] for t in transitions(cls.plan,cls.obs)}

    def test_replay(self):
        r=check(HERE/"gel")
        self.assertEqual(r["state"],{"I":42,"E":40,"theta":20})
        self.assertEqual(sum(x["certified"] for x in r["cases"]),15)

    def test_recovery_and_nonuniqueness(self):
        for a in range(-3,4):
            for b in range(-3,4):
                Y=[[1,a],[0,1]]
                X=[[1,0,b],[0,1,1]]
                r=recover(X,m.mul(Y,X),I)
                self.assertEqual(r["extension"],Y)
                self.assertEqual(r["decision"],"RECOVERED")
        x=[[1],[0]]
        self.assertEqual(m.mul(I,x),m.mul(S,x))
        self.assertEqual(recover(x,x,I)["decision"],"UNDERDETERMINED")
        self.assertEqual(self.reports["singular"]["decision"],"SINGULAR")

    def test_contradiction_witness(self):
        r=self.reports["impossible"]
        w=m.col(r["relation_witness"])
        self.assertEqual(m.mul([[1,1],[0,0]],w),[[0],[0]])
        self.assertNotEqual(m.mul([[1,2],[0,0]],w),[[0],[0]])

    def test_jet_and_pure_frame_change(self):
        r=self.reports["change-of-generator"]
        self.assertEqual(r["transported_generator"],N)
        self.assertEqual(r["mixed_curvature"],Z)
        self.assertEqual(self.reports["wrong-generator"]["mixed_curvature"],N)
        # Change frame at upper layer by T(t)=I+(t-1)N; at t=1 T=I, T'=N.
        c=dict(self.plan["cases"][5],upper_generator=m.scale(2,N))
        o=dict(self.obs[5],target_derivative=[[0,2],[0,0]])
        # wire turns rationals with denominator one into integers.
        from .model import wire
        cfg=compile_gel({"schema":self.plan["schema"],"cases":[wire(c)]})[c["id"]]
        self.assertEqual(evaluate_gel(cfg,o)["decision"],"COMPATIBLE")

    def test_square_covariance_and_order(self):
        r=self.reports["curved-square"]
        self.assertEqual(r["decision"],"CURVED")
        A,B=r["route_A"],r["route_B"]
        T=[[2,1],[1,1]]
        V=[[1,1],[0,1]]
        A1,B1=(m.mul(T,U,m.inv(V)) for U in (A,B))
        self.assertEqual(m.mul(m.inv(B1),A1),m.mul(V,r["loop"],m.inv(V)))
        self.assertEqual(m.rank(m.sub(A1,B1)),r["difference_rank"])
        self.assertNotEqual(m.mul(S,R),m.mul(R,S))
        self.assertEqual(self.reports["flat-square"]["loop"],I)

    def test_composition_cut(self):
        r=self.reports
        self.assertEqual(r["return-from-memory"]["direct"],[[2,0],[0,0]])
        self.assertEqual(r["return-from-memory"]["generated_residue"],[[1,0],[0,0]])
        self.assertEqual(r["zero-cut"]["generated_residue"],Z)
        self.assertTrue(r["zero-cut"]["cut_compatible"])
        self.assertFalse(r["zero-product-hidden"]["cut_compatible"])

    def test_generalized_euler(self):
        for a in range(-3,4):
            for b in range(-3,4):
                r=euler(F(a),F(b),F(1,3),18)
                if a*a==b*b:
                    self.assertEqual(r["partial"],m.add(I,m.scale(F(1,3),r["generator"])))
                    self.assertEqual(r["entry_error_bound"],0)
                else:
                    q=euler(F(a),F(b),F(1,3),24)
                    diff=m.sub(r["partial"],q["partial"])
                    self.assertTrue(all(abs(x)<=r["entry_error_bound"]+q["entry_error_bound"] for row in diff for x in row))
        with self.assertRaises(ValueError):
            euler(F(10),F(10),F(10),2)

    def test_completion_brackets_and_winding(self):
        for n in (3,6,12,24):
            r=completion(n,[4])
            q=completion(n+1,[0])
            for key in ("e_interval","pi_interval"):
                low,hi=r[key]; lo2,hi2=q[key]
                self.assertTrue(low<=lo2<=hi2<=hi)
            self.assertEqual(r["phase"],q["phase"])
            self.assertNotEqual(r["winding"],q["winding"])
        self.assertEqual(completion(16,[2])["phase"],m.scale(-1,I))
        self.assertEqual(completion(16,[-4])["winding"],-1)

    def test_false_payload_rejected_by_typed_replay(self):
        plan=dict(self.plan,cases=[self.plan["cases"][1]])
        tau,=transitions(plan,self.obs[1:2])
        tau.payload["report"].update(decision="RECOVERED",certified=True)
        with TemporaryDirectory() as tmp:
            init_ledger(tmp)
            append_transition(tmp,tau)
            self.assertTrue(verify_ledger(tmp)["ok"])
            with self.assertRaisesRegex(ValueError,"typed replay"):
                replay(tmp,plan)

    def test_anchor_and_wrong_plan(self):
        plan=dict(self.plan,cases=self.plan["cases"][:1])
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"journal"
            head=build(path,plan,self.obs[:1])
            self.assertEqual(replay(path,plan,head)["head"],head)
            with self.assertRaisesRegex(ValueError,"external head"):
                replay(path,plan,"0"*64)
            changed=dict(plan,cases=[dict(plan["cases"][0],edge=dict(source=[[1,0],[0,1]],baseline=[[2,0],[0,2]]))])
            with self.assertRaisesRegex(ValueError,"typed replay"):
                replay(path,changed)
