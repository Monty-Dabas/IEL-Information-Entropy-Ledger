"""Matched exact tomography comparisons and adversarial controls."""
import unittest
from fractions import Fraction as F
from pathlib import Path
from tempfile import TemporaryDirectory
from . import exact as m
from .quantum_seam import E, apply, affine, rotation, recover_rotation
from .__main__ import check, HERE
from .ledger import read, transitions, replay
from iel1_storage_v2 import init_ledger, append_transition, verify_ledger

class QuantumSeam(unittest.TestCase):
    def test_replay(self):
        r=check(HERE/"quantum-seam")
        self.assertEqual(len(r["cases"]),9)
        self.assertEqual(sum(v["certified"] for v in r["cases"]),5)

    def test_matched_tomography(self):
        # 125 distinct parameter triples, not necessarily distinct rotations.
        values=[F(-1),F(-1,2),F(0),F(1,2),F(1)]
        for a in values:
            for b in values:
                for c in values:
                    T=m.mul(rotation("z",c),rotation("x",b),rotation("z",a))
                    Y=[apply(T,E[k]) for k in ("x","y","z","-z")]
                    r=recover_rotation(["x","y"],Y[:2])
                    self.assertEqual(r["rotation"],T)
                    self.assertEqual(affine(["x","y","z","-z"],Y),[row+[0] for row in T])
                    self.assertEqual(apply(r["rotation"],E["z"]),Y[2])
                    # Independently reconstruct the conventional constrained
                    # third axis by its defining orientation equation.
                    from .quantum_seam import cross
                    self.assertEqual(m.tr(Y[:2]+[cross(*Y[:2])]),T)

    def test_physical_off_model(self):
        # A phase flip with probability 1/2 preserves z, annihilates x,y.
        self.assertEqual(recover_rotation(["z"],[E["z"]])["decision"],"UNDERDETERMINED")
        self.assertEqual(recover_rotation(["x","z"],[[0,0,0],E["z"]])["decision"],"OFF_MODEL")
        # Amplitude damping gamma=3/4, x output=(1/2,0,3/4).
        self.assertEqual(recover_rotation(["x","z"],[[F(1,2),0,F(3,4)],E["z"]])["decision"],"OFF_MODEL")
        # Reflection is positive on the Bloch ball but fails the proper rotation.
        self.assertEqual(recover_rotation(["x","y","z"],[E["x"],E["y"],E["-z"]])["decision"],"MISMATCH")

    def test_order_and_sign(self):
        for a in (F(-2),F(-1,2),F(0),F(1,3),F(2)):
            for b in (F(-2),F(-1,2),F(0),F(1,3),F(2)):
                U,V=rotation("x",a),rotation("z",b)
                x=apply(m.mul(V,U),E["z"])[0]
                y=apply(m.mul(U,V),E["z"])[0]
                self.assertEqual((x-y)/2,2*a*b/((1+a*a)*(1+b*b)))

    def test_rehashed_false_claim(self):
        plan=read(HERE/"quantum-seam/plan.json"); obs=read(HERE/"quantum-seam/readings.json")
        plan=dict(plan,cases=plan["cases"][-1:])
        tau,=transitions(plan,obs[-1:])
        tau.payload["report"].update(decision="COMPATIBLE",certified=True)
        with TemporaryDirectory() as tmp:
            init_ledger(tmp)
            append_transition(tmp,tau)
            self.assertTrue(verify_ledger(tmp)["ok"])
            with self.assertRaisesRegex(ValueError,"typed replay"):
                replay(tmp,plan)
