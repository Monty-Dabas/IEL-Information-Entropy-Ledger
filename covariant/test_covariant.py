"""Direct controls for the finite proofs and their IEL realization."""
import unittest
from copy import deepcopy
from fractions import Fraction
from pathlib import Path
from tempfile import TemporaryDirectory

from iel1_core import Transition, canonical_json
from iel1_storage_v2 import append_transition, init_ledger, verify_ledger

from .__main__ import HERE, check
from .exact import col, eye, flat, inv, kernel, mul, rank, scale, sub, tr
from .ledger import build, parse, read, replay, transitions
from .model import clear, compile_plan, decide, defects, evaluate, frame, matrix, number, wire


def reframe(plan, changes):
    result = deepcopy(plan)
    for k, f in plan["frames"].items():
        g = changes[k]
        h, z, c = frame(f)
        result["frames"][k] = wire({"metric": mul(tr(inv(g)), h, inv(g)),
                                     "compass": mul(g, z, inv(g)), "cut": mul(c, inv(g))})
    for k, e in plan["edges"].items():
        u = matrix(e["map"], len(e["map"]))
        result["edges"][k]["map"] = wire(mul(changes[e["to"]], u, inv(changes[e["from"]])))
    return result


class FiniteTests(unittest.TestCase):
    def setUp(self):
        self.plan = read(HERE / "plan.json")
        self.data = read(HERE / "readings.json")
        self.cases = compile_plan(self.plan)

    def report(self, label):
        return evaluate(self.cases[label], next(x for x in self.data if x["id"] == label))

    def test_precalibration_matters(self):
        a, b = self.report("calibrated-units"), self.report("actual-stretch")
        self.assertTrue(a["same_oriented_action"])
        self.assertEqual(a["left"]["product"], b["left"]["product"])
        self.assertEqual(b["left"]["endpoint_defects"]["metric"], [[3, 0], [0, "-3/4"]])
        self.assertEqual(b["joint"]["verdict"], "FORCED")
        self.assertFalse(b["joint_certified"])

    def test_loop_calibration_from_root(self):
        root = frame(self.plan["frames"]["lab"])
        h, z, _ = root
        u = matrix(self.plan["edges"]["units"]["map"], 2)
        child = (mul(tr(inv(u)), h, inv(u)), mul(u, z, inv(u)), eye(2))
        self.assertEqual(child, frame(self.plan["frames"]["units"]))
        r = matrix(self.plan["edges"]["R"]["map"], 2)
        for loop in (r, u):
            chord = mul(u, loop)
            self.assertEqual(clear(defects(root, child, chord, 1)),
                             clear(defects(root, root, mul(inv(u), chord), 1)))
        self.assertFalse(clear(defects(root, child, mul(u, u), 1)))
        self.assertTrue(clear(defects(root, child, mul(u, r), 1)))

    def test_wrong_parity_fails_despite_preserved_metric(self):
        plan = self.plan
        plan["edges"]["K"]["parity"] = 1
        self.cases = compile_plan(plan)
        r = self.report("closed-on-this-input")["right"]
        self.assertEqual(rank(r["endpoint_defects"]["metric"]), 0)
        self.assertEqual(rank(r["endpoint_defects"]["compass"]), 2)
        self.assertFalse(r["certified"])

    def test_cancellation_and_history(self):
        r = self.report("cancelling-strain")
        self.assertEqual(r["curvature"]["rank"], 0)
        self.assertTrue(r["left"]["endpoint_compatible"])
        self.assertFalse(r["left"]["all_steps_compatible"])
        self.assertFalse(r["joint_certified"])
        self.assertTrue(r["right"]["certified"])

    def test_order_and_even_rank_blindness(self):
        r = self.report("EMK-order")
        u, v = r["left"]["product"], r["right"]["product"]
        self.assertEqual(u, scale(-1, v))
        self.assertEqual(mul(tr(u), u), mul(tr(v), v))
        self.assertEqual(r["curvature"]["response"]["G"], scale(4, eye(2)))
        self.assertTrue(r["left"]["certified"])
        self.assertEqual(r["right"]["relation"]["verdict"], "INCOMPATIBLE")
        self.assertEqual(r["right"]["relation"]["strict_error_radius"], 1)

    def test_same_norm_and_wrong_vector(self):
        self.assertEqual(self.report("same-length-wrong-state")["joint"]["verdict"], "INCOMPATIBLE")

    def test_point_vs_operator(self):
        r = self.report("closed-on-this-input")
        self.assertTrue(r["joint_certified"])
        self.assertFalse(r["same_parity"])
        self.assertFalse(r["same_oriented_action"])
        self.assertEqual(r["curvature"]["rank"], 1)

    def test_two_feasible_routes_no_common_pair(self):
        r = self.report("unseen-flip")
        self.assertEqual(r["left"]["relation"]["matching_pair"], [1, 2, 1, 2])
        self.assertEqual(r["right"]["relation"]["matching_pair"], [1, 2, 1, -2])
        self.assertEqual(r["joint"]["verdict"], "INCOMPATIBLE")
        self.assertEqual(r["joint"]["strict_error_radius"], 2)
        self.assertEqual(r["curvature"]["add_target_rows"], [[0, 1]])

    def test_one_joint_measurement_or_two_local_ones(self):
        r = self.report("one-joint-versus-two-local")
        self.assertEqual(r["joint"]["verdict"], "UNDETERMINED")
        self.assertEqual(r["joint"]["add_joint_rows"], [[0, -1, 0, 1]])
        self.assertEqual(r["independent_sensors"]["minimum_extra"], 2)
        self.assertEqual(r["curvature"]["minimum_extra_target"], 0)

    def test_nonzero_hidden_energy_despite_detectability(self):
        r = self.report("tilted-difference")["curvature"]
        self.assertEqual(rank(r["hidden"]["G"]), 1)
        self.assertEqual(r["minimum_extra_target"], 0)

    def test_second_route_cost_is_restricted_curvature(self):
        for case in self.plan["cases"]:
            tag = case["id"]
            _, source, target, left, right, _, _ = self.cases[tag]
            u, v = left["product"], right["product"]
            null = kernel(source[2] + mul(target[2], u))
            directions = [flat(mul(sub(u, v), col(x))) for x in null]
            r = self.report(tag)
            self.assertEqual(r["joint"]["minimum_extra_joint"]
                             - r["left"]["relation"]["minimum_extra_joint"], rank(directions))

    def test_signed_pairing_for_each_example(self):
        for obs in self.data:
            report = self.report(obs["id"])
            for key in ("left", "right"):
                entry = report[key]
                self.assertEqual(entry["endpoint_compatible"],
                                 entry["source_information"] == entry["carried_information"])
        flip = self.report("unseen-flip")["right"]
        self.assertEqual(flip["parity"], -1)
        self.assertEqual(flip["carried_information"]["A"], [[0, 1], [-1, 0]])

    def test_seam(self):
        r = self.report("two-free-components")["curvature"]
        self.assertEqual(r["seam"], [[0, 2], [-2, 0]])
        self.assertEqual(r["hidden"]["A"], r["visible"]["A"])
        self.assertEqual(rank(r["hidden"]["A"]), 0)

    def test_realizable_probe_and_persistent_obstruction(self):
        p = self.report("unseen-flip")["curvature"]["probes"]
        self.assertEqual(p["selected"], [{"word": ["quarter"], "channel": 0, "row": [0, -1]}])
        self.assertEqual(p["minimum_complete_horizon"], 1)
        self.assertEqual([flat(mul([[0, -1]], col([1, y]))) for y in (2, -2)], [[-2], [2]])
        after = self.report("repeat-after-quarter-turn")
        self.assertTrue(after["left"]["certified"])
        self.assertEqual(after["right"]["relation"]["verdict"], "INCOMPATIBLE")
        blocked = self.report("fixed-detector")["curvature"]["probes"]
        self.assertIsNone(blocked["minimum_complete_horizon"])
        self.assertEqual(blocked["persistent_witness"]["difference"], [0, 2])

    def test_depth_three_and_zero_initial_cut(self):
        # A signed cycle with T^4=-I gives the orthogonal compass Z=T^2.
        t = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [-1, 0, 0, 0]]
        f = {"metric": eye(4), "compass": mul(t, t), "cut": [[1, 0, 0, 0]]}
        edge = {"from": "v", "to": "v", "map": t, "parity": 1}
        plan = wire({"schema": "covariant-iel/1", "frames": {"v": f},
                     "edges": {"t": edge}, "probes": ["t"],
                     "cases": [{"id": "x", "start": "v", "left": [], "right": ["t"]}]})
        obs = {"id": "x", "source": [0], "target": [0]}
        p = evaluate(compile_plan(plan)["x"], obs)["curvature"]["probes"]
        self.assertEqual((p["closure_depth"], p["minimum_complete_horizon"]), (3, 3))
        self.assertEqual([len(d["word"]) for d in p["selected"]], [1, 2, 3])
        plan["frames"]["v"]["cut"] = [[0, 0, 0, 0]]
        p = evaluate(compile_plan(plan)["x"], obs)["curvature"]["probes"]
        self.assertEqual(p["remaining_blind_dimension"], 4)

    def test_separation_with_latent_axis_swap(self):
        readings = [0, 0, 1, 2]
        residual = [[-1, 0, 1, 0], [0, -1, 0, 1]]
        swapped = [eye(4)[i] for i in (1, 0, 3, 2)]
        for m in (eye(4), swapped):
            self.assertEqual(decide(m, readings, residual)["strict_error_radius"], 1)

    def test_independent_frame_changes(self):
        for trial in (1, 2, 3, 4):
            changes = {v: [[trial, j+1], [0, (-1)**j]] for j, v in enumerate(self.plan["frames"])}
            transformed = compile_plan(reframe(self.plan, changes))
            for k, obs in zip(self.plan["cases"], self.data, strict=True):
                a = self.report(k["id"])
                b = evaluate(transformed[k["id"]], obs)
                for key in ("joint_certified", "same_oriented_action", "same_parity"):
                    self.assertEqual(a[key], b[key])
                for key in ("left", "right"):
                    self.assertEqual(a[key]["relation"]["verdict"], b[key]["relation"]["verdict"])
                for key in ("left", "right"):
                    self.assertEqual(a[key]["relation"].get("strict_error_radius"),
                                     b[key]["relation"].get("strict_error_radius"))
                self.assertEqual(a["joint"].get("strict_error_radius"),
                                 b["joint"].get("strict_error_radius"))
                self.assertEqual(a["joint"]["verdict"], b["joint"]["verdict"])
                self.assertEqual(a["joint"]["minimum_extra_joint"], b["joint"]["minimum_extra_joint"])
                ca, cb = a["curvature"], b["curvature"]
                for key in ("remaining_blind_dimension", "minimum_complete_horizon"):
                    self.assertEqual(ca["probes"][key], cb["probes"][key])
                g = inv(changes[k["start"]])
                for part in ("visible", "hidden", "response"):
                    for slot in ("G", "A"):
                        expected = mul(tr(g), matrix(ca[part][slot], 2), g)
                        self.assertEqual(wire(expected), cb[part][slot])
                self.assertEqual(wire(mul(tr(g), matrix(ca["seam"], 2), g)), cb["seam"])

    def test_connected_paths_and_arbitrary_delay(self):
        # A second detector only becomes visible after crossing an intermediate frame.
        plan = self.plan
        plan["frames"]["mid"] = deepcopy(plan["frames"]["fixed"])
        for key, a, b in (("next", "fixed", "mid"), ("again", "mid", "horizontal")):
            plan["edges"][key] = {"from": a, "to": b, "map": [[1,0],[0,1]], "parity": 1}
            plan["probes"].append(key)
        self.cases = compile_plan(plan)
        p = self.report("fixed-detector")["curvature"]["probes"]
        self.assertEqual(p["minimum_complete_horizon"], 3)
        self.assertEqual(p["selected"][0]["word"], ["next", "again", "quarter"])

    def test_model_guards(self):
        for patch in ({"metric": [[1, 0], [0, 0]]}, {"metric": [[2, 0], [0, 1]]},
                      {"metric": [[1, 1], [0, 1]]}, {"metric": [[-1, 0], [0, -1]]},
                      {"compass": [[0, 1], [1, 0]]}, {"cut": [[1]]}):
            with self.assertRaises(ValueError):
                frame(self.plan["frames"]["lab"] | patch)
        for update in ({"probes": ["stretch"]}, {"probes": ["quarter", "quarter"]},
                       {"cases": []}, {"cases": self.plan["cases"] * 2}):
            with self.assertRaises(ValueError):
                compile_plan(self.plan | update)
        for word in (["units", "R"], ["R"], ["absent"]):
            plan = deepcopy(self.plan)
            plan["cases"][0]["left"] = word
            with self.assertRaises(ValueError):
                compile_plan(plan)
        for update in ({"map": [[1,0],[0,0]]}, {"parity": True}, {"parity": 0}):
            plan = deepcopy(self.plan)
            plan["edges"]["K"].update(update)
            with self.assertRaises(ValueError):
                compile_plan(plan)

    def test_redundant_readings(self):
        plan = self.plan
        plan["frames"]["horizontal"]["cut"] = [[1,0], [2,0]]
        c = compile_plan(plan)["unseen-flip"]
        obs = {"id": "unseen-flip", "source":[1,2], "target":[1,2]}
        self.assertEqual(evaluate(c, obs)["curvature"]["minimum_extra_target"], 1)
        with self.assertRaises(ValueError):
            evaluate(c, obs | {"target": [1, 3]})

    def test_rational_wire(self):
        self.assertEqual(number("-14/3"), Fraction(-14, 3))
        for x in (True, 1.0, "2/4", "1.0", " 1/2", "1/0", None):
            with self.assertRaises((ValueError, ArithmeticError)):
                number(x)
        for text in ('{"x":1,"x":2}', '1.0', '1e2', 'NaN', 'Infinity'):
            with self.assertRaises(ValueError):
                parse(text)


class JournalTests(unittest.TestCase):
    def setUp(self):
        self.plan = read(HERE / "plan.json")
        self.data = read(HERE / "readings.json")
        self.tmp = TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.path = Path(self.tmp.name) / "journal"

    def test_fixture(self):
        result = check()
        self.assertEqual(result["state"], {"I": 42, "E": 30, "theta": 15})
        self.assertEqual(sum(x["certified"] for x in result["cases"]), 2)
        self.assertEqual(sum(x["same_oriented_action"] for x in result["cases"]), 1)

    def test_ordinary_replay_cannot_establish_claim(self):
        self.plan["cases"] = [self.plan["cases"][1]]
        tau, = transitions(self.plan, self.data[1:2])
        tau.payload["report"]["joint_certified"] = True
        init_ledger(str(self.path))
        append_transition(str(self.path), tau)
        self.assertTrue(verify_ledger(str(self.path))["ok"])
        with self.assertRaisesRegex(ValueError, "typed replay"):
            replay(self.path, self.plan)

    def test_replay_compares_types_and_envelope(self):
        self.plan["cases"] = self.plan["cases"][:1]
        tau, = transitions(self.plan, self.data[:1])
        tau.payload["report"]["joint_certified"] = 1
        init_ledger(str(self.path))
        append_transition(str(self.path), Transition(tau.payload, 1))
        with self.assertRaises(ValueError):
            replay(self.path, self.plan)

    def test_anchor_and_policy(self):
        original = build(self.path, self.plan, self.data)
        with self.assertRaises(FileExistsError):
            build(self.path, self.plan, self.data)
        other = self.path.parent / "other"
        self.data[0]["source"] = [7, 2]
        new = build(other, self.plan, self.data)
        self.assertNotEqual(original, new)
        self.assertFalse(replay(other, self.plan)["head_compared"])
        with self.assertRaisesRegex(ValueError, "external head"):
            replay(other, self.plan, original)
        self.plan["probes"] = []
        with self.assertRaises(ValueError):
            replay(self.path, self.plan)

    def test_truncation_reordering_and_duplicate(self):
        build(self.path, self.plan, self.data)
        path = self.path / "ledger.jsonl"
        lines = path.read_text().splitlines(keepends=True)
        for changed in ([], lines[::-1], lines[:-1], lines + lines[:1],
                        [lines[0].replace('"tau":', '"tau": {}, "tau":', 1)] + lines[1:]):
            path.write_text("".join(changed))
            with self.assertRaises(ValueError):
                replay(self.path, self.plan)

    def test_no_partial_output_on_invalid_inputs(self):
        for data in (self.data[::-1], self.data[:-1], self.data + self.data):
            with self.assertRaises(ValueError):
                build(self.path, self.plan, data)
            self.assertFalse(self.path.exists())
        self.data[-1]["source"] = [True, 1]
        with self.assertRaises(ValueError):
            build(self.path, self.plan, self.data)
        self.assertFalse(self.path.exists())

    def test_unicode_and_wrong_snapshot(self):
        self.plan["cases"][0]["id"] = self.data[0]["id"] = "lab\u2028A"
        head = build(self.path, self.plan, self.data)
        self.assertEqual(replay(self.path, self.plan, head)["head"], head)
        path = self.path / "state.json"
        path.write_text(canonical_json(read(path) | {"I": "42"}))
        with self.assertRaises(ValueError):
            replay(self.path, self.plan)
