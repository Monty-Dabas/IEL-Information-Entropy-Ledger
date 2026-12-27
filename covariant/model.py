"""Finite rational transport and observer certificates. See THEOREM.md."""
from fractions import Fraction

from .probes import blind_witness, closure, probe_certificate
from .exact import (add, block_diag, col, extend, eye, flat, hcat, independent,
                    inv, kernel, mul, positive_definite, rank, scale, solve, sub,
                    tr, zeros)


def require(test, message):
    if not test:
        raise ValueError(message)


def fields(obj, names):
    require(type(obj) is dict and set(obj) == set(names.split()), f"expected fields {names}")


def number(x):
    if type(x) is int:
        return Fraction(x)
    require(type(x) is str and "/" in x, "expected integer or reduced rational string")
    q = Fraction(x)
    require(str(q) == x, "noncanonical fraction")
    return q


def vector(v, n):
    require(type(v) is list and len(v) == n, "incorrect vector size")
    return [number(x) for x in v]


def matrix(a, n, rows=None):
    require(type(a) is list and a and (rows is None or len(a) == rows), "bad matrix height")
    return [vector(row, n) for row in a]


def wire(obj):
    """Serialize exact rationals with one representation per value."""
    if isinstance(obj, Fraction):
        return obj.numerator if obj.denominator == 1 else str(obj)
    if isinstance(obj, list):
        return [wire(x) for x in obj]
    if isinstance(obj, dict):
        return {k: wire(v) for k, v in obj.items()}
    return obj


def frame(f):
    fields(f, "metric compass cut")
    require(type(f["metric"]) is list, "expected metric matrix")
    n = len(f["metric"])
    h = matrix(f["metric"], n, n)
    z = matrix(f["compass"], n, n)
    c = matrix(f["cut"], n)
    require(positive_definite(h), "metric must be symmetric positive definite")
    require(mul(z, z) == scale(-1, eye(n)), "compass square must be -I")
    require(mul(tr(z), h, z) == h, "incompatible compass and metric")
    return h, z, c


def defects(source, target, u, sign):
    h, z, _ = source
    g, w, _ = target
    return {"metric": sub(mul(tr(u), g, u), h),
            "compass": sub(mul(w, u), scale(sign, mul(u, z)))}


def clear(defect):
    return all(rank(a) == 0 for a in defect.values())


def name(x):
    require(type(x) is str and x.strip(), "expected nonempty identifier")
    return x


def path(word, start, frames, edges):
    require(type(word) is list, "expected ordered edge list")
    node = start
    u = eye(len(frames[node][0]))
    parity = 1
    steps = []
    for key in word:
        require(name(key) in edges, "unknown edge")
        src, dst, v, sign = edges[key]
        require(src == node, "disconnected path")
        delta = defects(frames[src], frames[dst], v, sign)
        steps.append({"edge": key, "defects": delta})
        u = mul(v, u)
        parity *= sign
        node = dst
    delta = defects(frames[start], frames[node], u, parity)
    # Evaluate the information tensor on a whole source basis. Comparing
    # a single reference vector could miss a violation on other inputs.
    before = response(*frames[start][:2], eye(len(u)))
    carried = response(*frames[node][:2], u)
    carried["A"] = scale(parity, carried["A"])
    require((before == carried) == clear(delta), "pairing and defect tests disagree")
    return node, {"product": u, "parity": parity, "steps": steps,
                  "source_information": before, "carried_information": carried,
                  "endpoint_defects": delta, "endpoint_compatible": clear(delta),
                  "all_steps_compatible": all(clear(s["defects"]) for s in steps)}


def compile_plan(plan):
    """Validate all declared frames, maps and path endpoints before using readings."""
    fields(plan, "schema frames edges probes cases")
    require(plan["schema"] == "covariant-iel/1", "unsupported schema")
    require(type(plan["frames"]) is dict and plan["frames"], "missing frames")
    frames = {name(k): frame(v) for k, v in plan["frames"].items()}
    edges = {}
    require(type(plan["edges"]) is dict, "expected named edges")
    for key, e in plan["edges"].items():
        fields(e, "from to map parity")
        src, dst = name(e["from"]), name(e["to"])
        require(src in frames and dst in frames, "unknown frame")
        p = e["parity"]
        require(type(p) is int and p in (-1, 1), "expected declared parity +1 or -1")
        n = len(frames[src][0])
        u = matrix(e["map"], n, n)
        require(len(frames[dst][0]) == n and rank(u) == n, "need a frame isomorphism")
        edges[name(key)] = src, dst, u, p
    allowed = plan["probes"]
    require(type(allowed) is list, "expected a list of probe edges")
    for key in allowed:
        require(name(key) in edges, "unknown probe")
        src, dst, u, sign = edges[key]
        require(clear(defects(frames[src], frames[dst], u, sign)), "incompatible probe")
    require(len(set(allowed)) == len(allowed), "duplicate probe")
    basis, depth = closure(frames, edges, allowed)
    require(type(plan["cases"]) is list and plan["cases"], "empty plan")
    cases = {}
    for case in plan["cases"]:
        fields(case, "id start left right")
        start, label = name(case["start"]), name(case["id"])
        require(start in frames and label not in cases, "bad source or duplicate case")
        end, left = path(case["left"], start, frames, edges)
        end2, right = path(case["right"], start, frames, edges)
        require(end == end2, "paths have different targets")
        cases[label] = (label, frames[start], frames[end], left, right, basis[end], depth)
    return cases


def projector(h, c):
    rows = [c[j] for j in independent(c)]
    if not rows:
        return zeros(len(h), len(h))
    dual = mul(inv(h), tr(rows))
    return mul(dual, inv(mul(rows, dual)), rows)


def response(h, z, b):
    return {"G": mul(tr(b), h, b), "A": scale(-1, mul(tr(b), h, z, b))}


def curvature(target, b, basis, depth):
    """Analyze path difference B for arbitrary common source, independent of a sample."""
    h, z, c = target
    p = projector(h, c)
    visible = mul(p, b)
    hidden = sub(b, visible)
    whole = response(h, z, b)
    vis = response(h, z, visible)
    hid = response(h, z, hidden)
    require(add(vis["G"], hid["G"]) == whole["G"], "Gram split failed")
    seam = sub(whole["A"], add(vis["A"], hid["A"]))
    seen = mul(c, b)
    repair = [eye(len(b))[i] for i in extend(seen, b)]
    blind = blind_witness(seen, b)
    probes = probe_certificate(c, b, basis, depth)
    d = rank(b) - rank(seen)
    require(len(repair) == d and rank(mul(c + repair, b)) == rank(b)
            and bool(blind) == bool(d), "observer completion failed")
    return {"B": b, "rank": rank(b), "seen_rank": rank(seen),
            "response": whole, "visible": vis, "hidden": hid, "seam": seam,
            "minimum_extra_target": d, "add_target_rows": repair,
            "blind_example": blind, "probes": probes}


def separate(m, readings, residual):
    """Use the canonical null basis in sensor coordinates, independent of latent frames."""
    attainable = [flat(mul(m, col(v))) for v in kernel(residual)]
    normals = kernel(attainable) if attainable else eye(len(readings))

    def margin(w):
        value = sum(u*v for u, v in zip(w, readings, strict=True))
        return abs(value) / sum(map(abs, w))

    normal = max(normals, key=margin)
    rhs = flat(mul(tr(m), col(normal)))
    multiplier, _ = solve(tr(residual), [-x for x in rhs])
    require(multiplier is not None and margin(normal) > 0, "missing separating witness")
    return normal + multiplier, margin(normal)


def decide(m, readings, residual):
    """Quantify over *all* latent pairs compatible with the supplied readings."""
    rows = m + residual
    rhs = readings + [0] * len(residual)
    pair, _ = solve(rows, rhs)
    repair = [residual[i] for i in extend(m, residual)]
    result = {"minimum_extra_joint": len(repair), "add_joint_rows": repair}
    if pair is None:
        contra, radius = separate(m, readings, residual)
        require(not any(flat(mul(tr(rows), col(contra)))) and
                sum(a*b for a, b in zip(rhs, contra)), "invalid inconsistency witness")
        return dict(result, verdict="INCOMPATIBLE", contradiction=contra,
                    strict_error_radius=radius)
    require(flat(mul(rows, col(pair))) == rhs, "invalid compatible witness")
    if not repair:
        return dict(result, verdict="FORCED", matching_pair=pair)
    difference = next(v for v in kernel(m) if any(flat(mul(residual, col(v)))))
    other = [a+b for a, b in zip(pair, difference)]
    require(flat(mul(m, col(other))) == readings and any(flat(mul(residual, col(other)))),
            "invalid ambiguity witness")
    return dict(result, verdict="UNDETERMINED", matching_pair=pair, conflicting_pair=other)


def evaluate(compiled, observation):
    """One event. Record mathematical negatives as faithfully as positive results."""
    fields(observation, "id source target")
    label, source, target, left, right, basis, depth = compiled
    require(observation["id"] == label, "wrong case label")
    cs, ct = source[2], target[2]
    a = vector(observation["source"], len(cs))
    b = vector(observation["target"], len(ct))
    m = block_diag(cs, ct)
    readings = a + b
    require(solve(m, readings)[0] is not None, "inconsistent raw readings")
    u, v = left["product"], right["product"]
    n = len(u)
    l = hcat(scale(-1, u), eye(n))
    r = hcat(scale(-1, v), eye(n))
    joint = decide(m, readings, l + r)
    results = {}
    for key, route, operator in (("left", left, l), ("right", right, r)):
        relation = decide(m, readings, operator)
        results[key] = dict(route, relation=relation,
                            certified=route["all_steps_compatible"] and
                            relation["verdict"] == "FORCED")
    source_rows = [eye(n)[i] for i in extend(cs, eye(n))]
    target_rows = [eye(n)[i] for i in extend(ct, eye(n))]
    geometric = curvature(target, sub(u, v), basis, depth)
    joint_ok = all(t["certified"] for t in results.values())
    same_parity = left["parity"] == right["parity"]
    return wire(dict(results, joint=joint, curvature=geometric,
                     joint_certified=joint_ok, same_parity=same_parity,
                     same_oriented_action=joint_ok and same_parity and geometric["rank"] == 0,
                     independent_sensors={"minimum_extra": len(source_rows) + len(target_rows),
                                          "add_source_rows": source_rows,
                                          "add_target_rows": target_rows}))
