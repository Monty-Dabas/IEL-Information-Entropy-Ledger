"""Exact checks for EMK field response, information and threshold flow."""
import unittest
from fractions import Fraction as F
from itertools import product
from tempfile import TemporaryDirectory
from .seam_field import (R,K,RK,branch,full_curvature,full_gradient,full_energy,full_hessian,
                         inertia,covariance,differential,abelian_field,diag)
from . import exact as m
from .__main__ import check,HERE
from .ledger import read,transitions,replay
from iel1_storage_v2 import init_ledger,append_transition,verify_ledger

class SeamFieldTests(unittest.TestCase):
    def test_replay(self):
        r=check(HERE/"seam-field")
        self.assertEqual(len(r["cases"]),15)
        self.assertEqual(sum(x["certified"] for x in r["cases"]),11)

    def test_all_full_modes_polynomial_identity(self):
        # Every full Hessian entry is degree <=2 in z by the curvature formula.
        # Three distinct nodes therefore certify the coefficient identity.
        columns=[]
        for i in range(3):
            for e in (m.eye(2),R,K,RK):
                v=[F(0)]*12;v[4*i:4*i+4]=[F(x) for row in e for x in row];columns.append(v)
        T=m.tr(columns)
        for mu in (F(1),F(2),F(3,4)):
            for z in (F(-1),F(0),F(1),F(3,2),F(2),F(3)):
                H=[m.zeros(2,2),m.zeros(2,2),m.scale(z,RK)]
                A=m.mul(m.tr(T),full_hessian(H,m.scale(F(1,4),m.eye(3)),mu),T)
                expected=m.scale(1+mu,m.eye(12))
                for i in (1,2,5,6): expected[i][i]+=z*z
                expected[1][6]=expected[6][1]=-3*z
                expected[2][5]=expected[5][2]=-z
                self.assertEqual(A,expected)

    def test_threshold_flow(self):
        for z,k,zero in [(F(0),0,0),(F(1),0,1),(F(3,2),1,0),(F(2),0,1),(F(3),0,0)]:
            r=branch(z,F(1),F(1),F(1))
            self.assertEqual(r["seam_integer"],k)
            self.assertEqual(r["full_inertia"],[12-k-zero,zero,k])
        self.assertEqual(branch(F(3,2),F(1),F(1),F(1))["threshold_matrix"],[[F(6,5)]])
        self.assertEqual(branch(F(3,2),F(1),F(1),F(2))["seam_integer"],0)

    def test_information_and_rank_threshold(self):
        total,kept,lost=covariance([[F(-3)],[F(-1)],[F(1)],[F(3)]],[0,1,0,1])
        self.assertEqual((total,kept,lost),([[5]],[[1]],[[4]]))
        self.assertEqual(inertia([[0,1],[1,0]]),[1,0,1])
        self.assertEqual(inertia([[0,0],[0,0]]),[0,2,0])
        for z in (F(1,2),F(5,4),F(3,2),F(2),F(3)):
            for mu in (F(1,2),F(1),F(3)):
                for w1 in (F(1),F(2)):
                    branch(z,w1,F(2,3),mu)

    def test_exact_variation_full(self):
        H=[m.scale(F(1,2),R),m.scale(F(3,4),K),m.scale(F(2,3),RK)]
        P=[m.add(K,RK),R,m.eye(2)]
        W=[[F(2),F(1,3),F(0)],[F(1,3),F(1),F(0)],[F(0),F(0),F(1)]]
        J=[R,K,RK];mu=F(2,3)
        grad=full_gradient(H,W,mu,J)
        slope=sum(a*b for X,Y in zip(grad,P,strict=True) for xr,yr in zip(X,Y,strict=True) for a,b in zip(xr,yr,strict=True))/2
        # Quartic energy: centered second-order extrapolation extracts exact derivative.
        def en(t):return full_energy([m.add(a,m.scale(t,b)) for a,b in zip(H,P,strict=True)],W,mu,J)
        self.assertEqual((8*(en(F(1))-en(F(-1)))-(en(F(2))-en(F(-2))))/12,slope)
        v=[F(x) for A in P for row in A for x in row]
        from .seam_field import dot,mv
        second=dot(v,mv(full_hessian(H,W,mu),v))
        self.assertEqual((16*(en(F(1))+en(F(-1))-2*en(F(0)))-(en(F(2))+en(F(-2))-2*en(F(0))))/12,second)

    def test_gauge_and_maxwell(self):
        H=[R,K,m.scale(F(3,2),RK)]
        T=[[2,1],[1,1]]
        F0=full_curvature(H);F1=full_curvature([m.mul(T,A,m.inv(T)) for A in H])
        self.assertEqual(F1,[m.mul(T,A,m.inv(T)) for A in F0])
        self.assertEqual(inertia([[2,1],[1,-1]]),inertia(m.mul(m.tr(T),[[2,1],[1,-1]],T)))
        self.assertEqual(abelian_field([F(1),F(1),F(1)],F(1))["current"],[3,3,3])
        self.assertEqual(abelian_field([F(2),F(-1),F(2)],F(1))["current"],[3,3,3])

    def test_cut_specialization(self):
        from .seam_field import cut_curvature
        observed,visible,residue=cut_curvature([K,R,m.zeros(2,2)])
        self.assertEqual(visible,[m.zeros(2,2)]*3)
        self.assertEqual(observed[0],m.scale(-2,RK))
        self.assertEqual(residue[0],observed[0])
        observed,visible,residue=cut_curvature([R,K,RK])
        self.assertEqual(observed,visible)
        self.assertEqual(residue,[m.zeros(2,2)]*3)

    def test_forged_report(self):
        plan=read(HERE/"seam-field/plan.json");data=read(HERE/"seam-field/readings.json")
        plan=dict(plan,cases=plan["cases"][6:7]);tau,=transitions(plan,data[6:7])
        tau.payload["report"].update(decision="PROVED",certified=True)
        with TemporaryDirectory() as tmp:
            init_ledger(tmp);append_transition(tmp,tau)
            self.assertTrue(verify_ledger(tmp)["ok"])
            with self.assertRaisesRegex(ValueError,"typed replay"):replay(tmp,plan)
