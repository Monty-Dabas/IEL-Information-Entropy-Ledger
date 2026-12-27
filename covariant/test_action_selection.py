"""Exact action-selection, hidden alternatives and symmetry-breaking controls."""
import unittest
from fractions import Fraction as F
from tempfile import TemporaryDirectory
from .action_selection import (radial_branch,radial_full,invisible_perturbation,
                               bifurcation,evaluate_action,compile_action)
from .seam_field import inertia
from .__main__ import check,HERE
from .ledger import read,transitions,replay
from iel1_storage_v2 import init_ledger,append_transition,verify_ledger

class ActionSelectionTests(unittest.TestCase):
    def test_replay(self):
        r=check(HERE/"action-selection")
        self.assertEqual(len(r["cases"]),16)
        self.assertEqual(sum(x["certified"] for x in r["cases"]),11)

    def test_recognition_cost_ledger(self):
        for g in (F(0),F(1,4)):
            c={"id":"x","kind":"ledger","gamma":0 if not g else str(g),"pairing":[[2,1],[1,2]]}
            c=compile_action({"schema":"covariant-iel/action-selection-1","cases":[c]})["x"]
            for a in range(-2,3):
                for b in range(-2,3):
                    r=evaluate_action(c,{"id":"x","mean":[a,1],"residual":[1,b]})
                    self.assertEqual(r["certified"],not g)
        c={"id":"x","kind":"ledger","gamma":"1/4","pairing":[[2,1],[1,2]]}
        self.assertEqual(evaluate_action(c,{"id":"x","mean":[1,0],"residual":[0,1]})["defect"],"3/4")

    def test_full_radial_hessian(self):
        for mu in (F(1),F(2)):
            for g in (F(0),F(1,4),F(1)):
                for z in (F(0),F(1),F(3,2),F(2),F(3)):
                    r=radial_branch(z,mu,g)
                    self.assertEqual(inertia(radial_full(z,mu,g)),
                        [12-r["seam_integer"]-r["nullity"],r["nullity"],r["seam_integer"]])
        self.assertEqual(radial_branch(F(3,2),F(1),F(1,4))["mode_stiffness"][8],F(-61,64))

    def test_shifted_critical_brackets_and_sources(self):
        g=F(1,4)
        def l(z):return radial_branch(z,F(1),g)["mode_stiffness"][8]
        self.assertGreater(l(F(4,5)),0);self.assertLess(l(F(1)),0)
        self.assertLess(l(F(2)),0);self.assertGreater(l(F(5,2)),0)
        # Two hypotheses make different responses at the SAME source j=9/4.
        self.assertEqual(radial_branch(F(1),F(1),g)["source_z"],F(9,4))
        self.assertEqual(radial_branch(F(9,8),F(1),F(0))["source_z"],F(9,4))

    def test_hidden_action(self):
        r=invisible_perturbation([F(1),F(2)],F(3),F(1,1000))
        self.assertEqual(r["heldout_energy_difference"],F(162,125))
        self.assertEqual(r["heldout_slope_difference"],F(1188,125))
        self.assertEqual(r["heldout_hessian_difference"],F(1566,25))

    def test_symmetry_breaking_full(self):
        a=bifurcation(F(0),F(0),F(3,2),F(3))
        self.assertEqual(a["inertia"],[11,0,1])
        for s in (F(-1,2),F(1,2)):
            b=bifurcation(s,s,F(3,2),F(3))
            self.assertEqual(b["inertia"],[12,0,0])
            self.assertEqual(a["energy"]-b["energy"],F(1,32))
        # Additional exact branch node from z=6/5, r=2/5.
        z=F(6,5);r=F(2,5);j=2*z+r*r*(2*z-3)
        self.assertEqual(bifurcation(r,r,z,j)["inertia"],[12,0,0])

    def test_full_broken_branch_polynomial(self):
        # Full Hessian is a bivariate polynomial of total degree <=2.
        # Six independent evaluations determine its six coefficients.
        from .seam_field import R,K,RK,full_hessian
        from . import exact as m
        basis=[]
        for i in range(3):
            for e in (m.eye(2),R,K,RK):
                v=[F(0)]*12;v[4*i:4*i+4]=[F(x) for row in e for x in row];basis.append(v)
        T=m.tr(basis)
        for r,z in [(F(0),F(0)),(F(1),F(0)),(F(-1),F(0)),(F(0),F(1)),(F(0),F(-1)),(F(1),F(1))]:
            H=[m.scale(r,R),m.scale(r,K),m.scale(z,RK)]
            A=m.mul(m.tr(T),full_hessian(H,m.scale(F(1,4),m.eye(3)),F(1)),T)
            E=m.scale(F(2),m.eye(12))
            blocks=[([1,6,11],[[r*r+z*z+2,2*r*r-3*z,r*(2*z-3)],
                                [2*r*r-3*z,r*r+z*z+2,r*(2*z-3)],
                                [r*(2*z-3),r*(2*z-3),2*r*r+2]]),
                    ([2,5],[[z*z+2,-r*r-z],[-r*r-z,z*z+2]]),
                    ([3,9],[[r*r+2,-r*(z+1)],[-r*(z+1),r*r+2]]),
                    ([7,10],[[r*r+2,r*(3-z)],[r*(3-z),r*r+2]])]
            for ids,B in blocks:
                for i,a in enumerate(ids):
                    for j,b in enumerate(ids):
                        E[a][b]=B[i][j]
            self.assertEqual(A,E)

    def test_forged_positive(self):
        plan=read(HERE/"action-selection/plan.json");data=read(HERE/"action-selection/readings.json")
        plan=dict(plan,cases=plan["cases"][3:4])
        tau,=transitions(plan,data[3:4])
        tau.payload["report"].update(decision="LEDGER_COMPATIBLE",certified=True)
        with TemporaryDirectory() as tmp:
            init_ledger(tmp);append_transition(tmp,tau)
            self.assertTrue(verify_ledger(tmp)["ok"])
            with self.assertRaisesRegex(ValueError,"typed replay"):replay(tmp,plan)
