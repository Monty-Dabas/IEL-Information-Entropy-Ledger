"""Scalar λ-tower certificates. All arithmetic in this module is rational."""
from fractions import Fraction as F
from math import comb, factorial

from . import exact
from .model import fields, name, number, require, vector, wire

SCHEMA = "covariant-iel/seam-1"
CHANNELS = ("lambdaP", "lambdaV", "lambdaS", "zT", "zS", "lambdaT")


# Coefficients in increasing order. The empty list is never a polynomial.
def trim(p):
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def scale(a, p):
    return trim([a*x for x in p])


def add(*terms):
    out = [F(0)] * max(map(len, terms))
    for term in terms:
        for i, x in enumerate(term):
            out[i] += x
    return trim(out)


def mul(p, *terms):
    for q in terms:
        out = [F(0)] * (len(p)+len(q)-1)
        for i, x in enumerate(p):
            for j, y in enumerate(q):
                out[i+j] += x*y
        p = trim(out)
    return p


def derivative(p):
    return [i*p[i] for i in range(1, len(p))] or [F(0)]


def shift(p, t, n):
    """Through order n of p(t+x) using all coefficients of p."""
    return [sum((comb(i, j)*p[i]*t**(i-j) for i in range(j, len(p))), F(0))
            for j in range(n+1)]


def positive_segment(d, t):
    """A sufficient positive Bernstein-coefficient test on the closed segment."""
    m = len(d)-1
    coefficients = [sum(d[i]*t**i*F(comb(j, i), comb(m, i)) for i in range(j+1))
                    for j in range(m+1)]
    require(min(coefficients) > 0, "determinant positivity not certified on this segment")
    return coefficients


def tvsp(mu, weights):
    """Return D,P,Q for the actual six-channel observation h P/Q, h²=D(0)/D."""
    d = trim([F(9), 5*mu])
    e = add(d, [F(1)])
    d2, e2 = mul(d, d), mul(e, e)
    q = mul(d2, e2)
    # Clear common denominator D²(D+1)² in the six directional derivatives.
    numerators = [
        scale(F(-1, 5), mul(add(d, [-3*mu]), q)),
        scale(F(-1, 5), mul(add(d, [1-mu]), q)),
        q,
        mul(add(scale(3, d2), scale(10*mu-14, d), [15*mu-27]), d2),
        [F(0)],
        scale(F(-1, 5), mul(add(scale(2, d), [F(3)]), add(d, [-10*mu-9]), e2)),
    ]
    p = add(*(scale(w, v) for w, v in zip(weights, numerators, strict=True)))
    return d, p, q


def amplitudes(d, p, q, t, n):
    """Compute A_j(t)/h(t) from the source, without assuming a seam recurrence."""
    dd, pp, qq = (shift(poly, t, n) for poly in (d, p, q))
    # u(x)=h(t+x)/h(t), 2D u' + D' u = 0. Solve Q A/h(t) = P u.
    u, y = [F(1)], []
    for k in range(n+1):
        if k:
            u.append(-sum((2*k-i)*dd[i]*u[k-i] for i in range(1, k+1))/(2*k*dd[0]))
        value = sum(pp[i]*u[k-i] for i in range(k+1))
        value -= sum(qq[i]*y[k-i] for i in range(1, k+1))
        y.append(value/qq[0])
    return [factorial(i)*v for i, v in enumerate(y)]


def resolve_tvsp(d, p, q, weights, t, origin, current):
    """Decompose the whole source rationally, including the exact zT tail.

    Column order after removing h is D, 1, 1/D, 1/D², 1/[D²(D+1)²].
    Each reported five-jet recovery is from model values, prior to any
    comparison with observations. It cannot upgrade the scalar decision.
    """
    if len(d) == 1:
        return {"kind": "constant determinant"}
    mu = d[1]/5
    a, v, s, z, _, l = vector(weights, 6)
    tail = 5*(mu-2)*z
    coeff = [-(a+v)/5, (3*mu*a+(mu-1)*v-2*l)/5+s+3*z,
             (4*mu+3)*l+2*tail, 3*(10*mu+9)*l/5-tail, tail]
    e = add(d, [F(1)])
    basis = [mul(d, q), q, mul(d, e, e), mul(e, e), [F(1)]]
    reconstructed = add(*(scale(x, f) for x, f in zip(coeff, basis, strict=True)))
    require(reconstructed == p, "TVSP decomposition identity failed")
    recovered = {}
    for point, key, values in ((F(0), "origin", origin), (t, "current", current)):
        # Four half-integer powers use their closed derivative formulas.
        # Keep the entire infinite series remainder as one rational response.
        D = d[0]+point*d[1]
        columns = []
        for k in (1, 0, -1, -2):
            vals = [D**k]
            for i in range(len(values)-1):
                vals.append(vals[-1]*(k-F(1, 2)-i)*d[1]/D)
            columns.append(vals)
        columns.append(amplitudes(d, [F(1)], q, point, len(values)-1))
        rows = exact.tr(columns)
        require(exact.flat(exact.mul(rows, exact.col(coeff))) == values,
                "resolved derivatives fail to reconstruct the scalar reading")
        if len(rows) >= 5:
            found = exact.flat(exact.mul(exact.inv(rows[:5]), exact.col(values[:5])))
            require(found == coeff, "five layers fail to recover model coefficients")
            recovered[key] = found
    return {"kind": "convergent series" if tail else ("finite powers" if any(coeff) else "silent"),
            "basis_over_h": ["D", "1", "1/D", "1/D^2", "1/(D^2*(D+1)^2)"],
            "coefficients": coeff, "model_recovery": recovered,
            "mode_multiplier": d[0]/(d[0]+t*d[1]) if any(coeff) else None}


def classify(d, p, q, origin):
    """All-depth identity in the specified model on its regular interval."""
    if not any(p):
        return {"normalized": "UNDEFINED", "odd": "UNDEFINED", "reason": "silent channel"}
    if not origin[0] or not origin[1] or not origin[2]:
        return {"normalized": "UNDEFINED", "odd": "UNDEFINED", "reason": "zero reference layer"}
    alpha = origin[1]/origin[0]
    beta = origin[2]/origin[1] - alpha
    # Test (1-beta*t)Y' = alpha Y after clearing h, D and Q.
    wr = add(mul(derivative(p), q), scale(-1, mul(p, derivative(q))))
    slope = add(scale(2, mul(d, wr)), scale(-1, mul(derivative(d), p, q)))
    residual = add(mul([F(1), -beta], slope), scale(-2*alpha, mul(d, p, q)))
    result = {"alpha": alpha, "beta": beta, "polynomial_residual": residual}
    if any(residual):
        return dict(result, normalized="REFUTED", odd="REFUTED",
                    reason="nonzero polynomial coefficient")
    if beta and (-alpha/beta).denominator == 1 and -alpha/beta >= 0:
        return dict(result, normalized="UNDEFINED", odd="UNDEFINED",
                    reason="terminating derivative tower", first_zero=int(-alpha/beta)+1)
    return dict(result, normalized="PROVED", odd="PROVED" if beta == 2*alpha else "REFUTED",
                shape="affine power" if beta else "exponential")


def prefix(origin, current, h2):
    """Current values carry a common positive factor h. Keep all zero indices."""
    zeros = [k for k, pair in enumerate(zip(origin, current, strict=True)) if 0 in pair]
    if zeros:
        return {"normalized": "UNDEFINED", "odd": "UNDEFINED", "zero_indices": zeros}
    ratios = [b/a for a, b in zip(origin, current, strict=True)]
    steps = [r/s for r, s in zip(ratios[1:], ratios[:-1], strict=True)]
    # Require the positive radial orbit on the entire tested prefix.
    geometric = ratios[0] > 0 and steps[0] > 0 and all(x == steps[0] for x in steps)
    def odd_steps(v):
        return [v[i+1]/((2*i+1)*v[i]) for i in range(len(v)-1)]
    def slope_changes(v):
        # For derivatives of a model, G_i=A_(i+1)/A_i. The logarithmic
        # derivative of each crossing is G_(i+1)-G_i.
        g = [b/a for a, b in zip(v[:-1], v[1:], strict=True)]
        return [b-a for a, b in zip(g[:-1], g[1:], strict=True)]
    left, right = odd_steps(origin), odd_steps(current)
    strong = (geometric and steps[0] == h2*ratios[0]**2
              and all(x == left[0] for x in left) and all(x == right[0] for x in right))
    return {"normalized": "PREFIX_ONLY" if geometric else "REFUTED",
            "odd": "PREFIX_ONLY" if strong else "REFUTED",
            "crossings": steps, "odd_reference": left, "odd_current": right,
            "rate_differences_reference": slope_changes(origin),
            "rate_differences_current": slope_changes(current),
            "first_changed_crossing": next((i for i, r in enumerate(steps) if r != steps[0]), None)}


def compile_seams(plan):
    fields(plan, "schema cases")
    require(plan["schema"] == SCHEMA, "unknown seam profile")
    require(type(plan["cases"]) is list and plan["cases"], "empty seam plan")
    cases = {}
    for config in plan["cases"]:
        require(type(config) is dict, "expected seam case")
        model = config.get("model")
        keys = {"tvsp": " mu weights", "axis": " determinant b c", "samples": ""}
        require(type(model) is str and model in keys, "unknown source model")
        mode = config.get("evidence")
        modes = ("samples",) if model == "samples" else ("prediction", "comparison")
        require(mode in modes, "wrong evidence type")
        fields(config, "id model depth claim evidence"+keys[model])
        key = name(config["id"])
        require(key not in cases, "duplicate case")
        require(config["claim"] in ("normalized", "odd"), "unknown claim")
        depth = config["depth"]
        require(type(depth) is int and 2 <= depth <= 64, "expect depth 2 through 64")
        if model == "tvsp":
            mu = number(config["mu"])
            require(abs(mu) <= 5, "outside TVSP chart")
            d, p, q = tvsp(mu, vector(config["weights"], len(CHANNELS)))
            c = F(5)
        elif model == "axis":
            raw = config["determinant"]
            require(type(raw) is list and 1 <= len(raw) <= 65, "bad determinant degree")
            d = [number(x) for x in raw]
            c = number(config["c"])
            require(c > 0 and d[0] > 0 and (len(d) == 1 or d[-1]), "bad axis model")
            p, q = [-number(config["b"])], [F(1)]
        else:
            d = p = q = c = None
        cases[key] = (config, d, p, q, c)
    return cases


def evaluate_seam(compiled, obs):
    config, d, p, q, c = compiled
    model, n, claim = config["model"], config["depth"], config["claim"]
    evidence_mode = config["evidence"]
    fields(obs, {"samples": "id origin current", "prediction": "id t",
                 "comparison": "id t origin current_over_h"}[evidence_mode])
    require(config["id"] == obs["id"], "wrong case")
    if model == "samples":
        origin = vector(obs["origin"], n+1)
        current = vector(obs["current"], n+1)
        audit = prefix(origin, current, F(1))
        return wire({"model": model, "claim": claim, "decision": audit[claim],
                     "prefix": audit, "all_depth": None, "certified": False})
    t = number(obs["t"])
    require(t > -1, "volume must remain positive")
    if model == "tvsp":
        require(abs(t) < F(1,20), "outside TVSP chart")
    evidence = positive_segment(d, t)
    origin = amplitudes(d, p, q, F(0), n)
    current = amplitudes(d, p, q, t, n)
    resolution = (resolve_tvsp(d, p, q, config["weights"], t, origin, current)
                  if model == "tvsp" else None)
    h2 = d[0]/evidence[-1]
    audit = prefix(origin, current, h2)
    theorem = classify(d, p, q, origin)
    if theorem["normalized"] == "PROVED":
        rho = 1/(1-theorem["beta"]*t)
        require(rho > 0 and audit["normalized"] == "PREFIX_ONLY" and
                all(x == rho for x in audit["crossings"]), "source disagrees with normalized law")
        theorem["multiplier"] = rho
        if theorem["odd"] == "PROVED":
            require(audit["odd"] == "PREFIX_ONLY", "source disagrees with odd law")
    metric_rate = -shift(derivative(d), t, 0)[0]/(2*evidence[-1])
    mismatches = []
    observed_prefix = None
    if evidence_mode == "comparison":
        observed_prefix = prefix(vector(obs["origin"], n+1), vector(obs["current_over_h"], n+1), h2)
        for field, expected in (("origin", origin), ("current_over_h", current)):
            observed = vector(obs[field], n+1)
            for j, (x, y) in enumerate(zip(observed, expected, strict=True)):
                if x != y:
                    mismatches.append({"field": field, "depth": j, "observed": x, "expected": y})
    decision = "MISMATCH" if mismatches else theorem[claim]
    return wire({"model": model, "claim": claim, "decision": decision,
                 "evidence": evidence_mode, "mismatches": mismatches,
                 "observed_prefix": observed_prefix,
                 "tvsp_resolution": resolution,
                 "certified": decision == "PROVED", "all_depth": theorem, "prefix": audit,
                 "source": {"D": d, "P": p, "Q": q, "bernstein": evidence,
                            "h_squared": h2, "curvature": metric_rate**2/c},
                 "origin": origin, "current_over_h": current})


def jet_translation(values, step):
    """Exact nilpotent exponential on the polynomial represented by a finite jet."""
    return [sum((x*step**j/F(factorial(j)) for j, x in enumerate(values[i:])), F(0))
            for i in range(len(values))]
