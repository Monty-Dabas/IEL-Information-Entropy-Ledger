"""Exact checks for the exponential seam, its failure and its ledger binding."""
import unittest
from collections import Counter
from fractions import Fraction as F
from math import comb, factorial
from pathlib import Path
from tempfile import TemporaryDirectory

from iel1_storage_v2 import append_transition, init_ledger, verify_ledger

from .__main__ import HERE, check
from .ledger import build, read, replay, transitions
from .model import number
from .seam import (CHANNELS, SCHEMA, amplitudes, classify, compile_seams,
                   evaluate_seam, jet_translation, mul, prefix, scale, shift)


class SeamTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.plan = read(HERE / "seams/plan.json")
        cls.data = read(HERE / "seams/readings.json")
        batch = transitions(cls.plan, cls.data)
        cls.r = {tau.payload["observation"]["id"]: tau.payload["report"] for tau in batch}

    def test_published_replay(self):
        result = check(HERE / "seams")
        self.assertEqual(result["state"], {"I": 42, "E": 56, "theta": 28})
        self.assertEqual(Counter(r["decision"] for r in result["cases"]),
                         Counter(PROVED=11, REFUTED=11, UNDEFINED=4, PREFIX_ONLY=1, MISMATCH=1))

    def test_same_source_counterexample(self):
        a, b = self.r["lambdaS-mu2"], self.r["lambdaV-mu2"]
        self.assertEqual(a["source"]["D"], b["source"]["D"])
        self.assertEqual(a["prefix"]["crossings"], ["45/46"]*13)
        self.assertEqual(b["prefix"]["crossings"][:2], ["918/943", "1525/1564"])
        self.assertEqual(b["all_depth"]["polynomial_residual"][:3], [0, 0, 36450000])
        self.assertEqual(b["decision"], "REFUTED")

    def test_all_six_classifications(self):
        for mu in (-5, -2, -1, "-3/4", "1/2", 1, 2, 4, 5):
            for i, channel in enumerate(CHANNELS):
                cfg = dict(self.plan["cases"][i], mu=mu)
                case = compile_seams({"schema": SCHEMA, "cases": [cfg]})[cfg["id"]]
                result = evaluate_seam(case, {"id": cfg["id"], "t": "-1/50"})
                theorem = result["all_depth"]
                odd = channel == "lambdaS" or (channel == "zT" and mu == 2)
                geometric = odd or (channel == "lambdaV" and mu == 1)
                self.assertEqual(theorem["normalized"] == "PROVED", geometric)
                self.assertEqual(theorem["odd"] == "PROVED", odd)

    def test_resolved_law_and_recovery_do_not_promote_mixtures(self):
        for key, expected in (("lambdaV-mu2", ["-1/5", "1/5", 0, 0, 0]),
                              ("zT-mu1", [0, 3, -10, 5, -5])):
            report = self.r[key]
            modes = report["tvsp_resolution"]
            self.assertEqual(modes["coefficients"], expected)
            self.assertEqual(modes["model_recovery"], dict(origin=expected, current=expected))
            self.assertFalse(report["certified"])
        self.assertEqual(self.r["lambdaV-mu2"]["tvsp_resolution"]["mode_multiplier"], "45/46")
        self.assertEqual(self.r["zT-mu1"]["tvsp_resolution"]["kind"], "convergent series")
        self.assertEqual(self.r["zT-mu2"]["tvsp_resolution"]["kind"], "finite powers")
        self.assertIsNone(self.r["zS-mu1"]["tvsp_resolution"]["mode_multiplier"])
        for key, count in (("lambdaS-mu2", 1), ("lambdaV-mu2", 12)):
            self.assertEqual(len(set(self.r[key]["prefix"]["rate_differences_current"])), count)

    def test_tail_and_rational_remainder_at_every_tested_derivative(self):
        # Terms after j=M in 2/(D+1)+1/(D+1)^2, including all of the tail.
        for d1 in (F(-5), F(10)):
            d = [F(9), d1]
            t, n = F(1, 50), 7
            x = d[0]+d1*t
            target = amplitudes(d, [F(21), 2*d1], [F(100), 20*d1, d1**2], t, n)
            partial = [F(0)]*(n+1)
            for j in range(1, 12):
                term = (-1)**(j-1)*(3-j)*x**(-j)
                for i in range(n+1):
                    partial[i] += term
                    term *= (-j-F(1, 2)-i)*d1/x
                remainder = amplitudes(d, scale((-1)**j, [(2-j)*d[0]+3-j, (2-j)*d1]),
                                       mul([F(100), 20*d1, d1**2], *([d]*j)), t, n)
                self.assertEqual([a+b for a, b in zip(partial, remainder, strict=True)], target)

    def test_exceptional_combinations_and_degenerate_observers(self):
        for key, k in (("inverse-first", -1), ("inverse-second", -2)):
            r = self.r[key]
            self.assertTrue(r["certified"])
            a, b = (number(r["all_depth"][v]) for v in ("alpha", "beta"))
            self.assertEqual(-a/b, k-F(1, 2))
            self.assertEqual(r["all_depth"]["odd"], "REFUTED")
        for key in ("zero-mu", "zS-mu2", "zero-slot"):
            self.assertEqual(self.r[key]["decision"], "UNDEFINED")
        self.assertEqual(self.r["mixed"]["decision"], "REFUTED")

    def test_odd_rule_strictly_stronger(self):
        r = self.r["odd-lambdaV"]
        self.assertEqual(r["all_depth"]["normalized"], "PROVED")
        self.assertFalse(r["certified"])
        s = self.r["odd-lambdaS"]
        self.assertEqual(s["all_depth"]["multiplier"], "400/441")
        self.assertTrue(s["certified"])

    def test_powers_of_affine_determinants(self):
        for m in range(1, 10):
            d = [F(comb(m, j)) for j in range(m+1)]
            origin = amplitudes(d, [-F(1)], [F(1)], F(0), 12)
            y = amplitudes(d, [-F(1)], [F(1)], F(1, 3), 12)
            expected = [F(-1)]
            for j in range(12):
                expected.append(-expected[-1]*(F(m, 2)+j))
            self.assertEqual(origin, expected)
            self.assertEqual(y, [x*F(3, 4)**j for j, x in enumerate(expected)])
            c = classify(d, [-F(1)], [F(1)], origin)
            self.assertEqual(c["normalized"], "PROVED")
            self.assertEqual(c["odd"] == "PROVED", m == 1)

    def test_nonlinear_source_and_calibration(self):
        a, b = self.r["affine"], self.r["nonlinear"]
        self.assertEqual(a["origin"][:2], b["origin"][:2])
        self.assertEqual(b["origin"][:4], [-1, "1/2", "1/4", "-21/8"])
        self.assertEqual(b["prefix"]["odd_reference"][:2], ["-1/2", "1/6"])
        self.assertEqual(b["decision"], "REFUTED")
        other = self.r["other-calibration"]
        self.assertEqual(a["origin"], other["origin"])
        self.assertEqual(a["current_over_h"], other["current_over_h"])
        self.assertEqual(number(a["source"]["curvature"]), 2*number(other["source"]["curvature"]))

    def test_match_at_two_points_does_not_prove_interval(self):
        # D=9(1+t)+[t(t-1)]^(N+1) matches all measured derivatives at 0 and 1.
        for n in (2, 5, 13):
            d = [9, 9] + [0]*(2*n+1)
            for j in range(n+2):
                d[n+1+j] += (-1)**(n+1-j)*comb(n+1,j)
            cfg = dict(id="hidden", model="axis", claim="normalized", evidence="prediction",
                       depth=n, determinant=d, b=1, c=5)
            case = compile_seams({"schema": SCHEMA, "cases": [cfg]})["hidden"]
            r = evaluate_seam(case, {"id": "hidden", "t": 1})
            self.assertEqual(r["prefix"]["odd"], "PREFIX_ONLY")
            self.assertEqual(r["decision"], "REFUTED")
            self.assertTrue(any(r["all_depth"]["polynomial_residual"]))

    def test_nilpotent_exponential_is_polynomial_translation(self):
        for size in range(1, 16):
            jet = [F((-1)**k, k+1) for k in range(size)]
            t, r = F(4, 7), F(-2, 3)
            coeff = [a/factorial(i) for i, a in enumerate(jet)]
            expected = [v*factorial(i) for i, v in enumerate(shift(coeff, t, size-1))]
            self.assertEqual(jet_translation(jet, t), expected)
            self.assertEqual(jet_translation(expected, r), jet_translation(jet, t+r))
            self.assertEqual(jet_translation(expected, -t), jet)

    def test_samples_never_certify_infinite_claim(self):
        self.assertFalse(self.r["finite-match"]["certified"])
        self.assertEqual(self.r["finite-match"]["decision"], "PREFIX_ONLY")
        self.assertEqual(self.r["finite-break"]["decision"], "REFUTED")
        self.assertEqual(prefix([F(1)]*3, [1, -2, 4], F(1))["normalized"], "REFUTED")
        self.assertEqual(self.r["provided-conflict"]["decision"], "MISMATCH")
        self.assertEqual(self.r["provided-conflict"]["mismatches"][0]["depth"], 3)
        self.assertEqual(self.r["provided-conflict"]["observed_prefix"]["odd"], "REFUTED")
        self.assertEqual(self.r["provided-match"]["observed_prefix"]["odd"], "PREFIX_ONLY")
        proportional = prefix([F(1), F(1), F(3)], [F(2), F(2), F(6)], F(1))
        self.assertEqual(proportional["normalized"], "PREFIX_ONLY")
        self.assertEqual(proportional["odd"], "REFUTED")

    def test_terminating_power_detected_before_unobserved_zero(self):
        p = [F(comb(6, i)) for i in range(7)]
        d, q = [F(1)], [F(1)]
        terms = amplitudes(d, p, q, F(0), 3)
        answer = classify(d, p, q, terms)
        self.assertEqual(answer["first_zero"], 7)
        self.assertEqual(answer["normalized"], "UNDEFINED")

    def test_invalid_model_and_segment(self):
        def run(**kw):
            cfg = dict(id="x", model="axis", claim="odd", evidence="prediction", depth=4,
                       b=1, c=5, determinant=[1, 1]) | kw
            return list(transitions({"schema": SCHEMA, "cases": [cfg]}, [{"id": "x", "t": 1}]))
        for extra in (dict(determinant=[1, -4, 4]), dict(determinant=[0, 1]),
                      dict(determinant=[1, 0]), dict(c=False), dict(b=0.1),
                      dict(depth=True), dict(depth=1), dict(claim="anything"), dict(evidence="samples")):
            with self.assertRaises(ValueError):
                run(**extra)
        case = self.plan["cases"][0]
        with self.assertRaises(ValueError):
            evaluate_seam(compile_seams(self.plan)[case["id"]], {"id": case["id"], "t": "1/20"})

    def test_forged_positive_and_original_iel(self):
        plan = {"schema": SCHEMA, "cases": [self.plan["cases"][-3]]}
        tau, = transitions(plan, self.data[-3:-2])
        tau.payload["report"].update(decision="PROVED", certified=True)
        with TemporaryDirectory() as directory:
            init_ledger(directory)
            append_transition(directory, tau)
            self.assertTrue(verify_ledger(directory)["ok"])
            with self.assertRaisesRegex(ValueError, "typed replay"):
                replay(directory, plan)

    def test_wrong_contract_and_anchor(self):
        plan = {"schema": SCHEMA, "cases": [self.plan["cases"][0]]}
        with TemporaryDirectory() as directory:
            path = Path(directory) / "journal"
            head = build(path, plan, self.data[:1])
            self.assertEqual(replay(path, plan, head)["head"], head)
            altered = dict(plan, cases=[dict(plan["cases"][0], claim="odd")])
            with self.assertRaises(ValueError):
                replay(path, altered)
            with self.assertRaisesRegex(ValueError, "external head"):
                replay(path, plan, "0"*64)
