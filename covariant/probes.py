"""Finite closure of all permitted follow-up observations."""
from .exact import col, extend, flat, independent, kernel, mul, rank


def closure(frames, edges, allowed):
    """Each stored row is realized by a named probe word and one final detector."""
    basis = {}
    for node, (_, _, cut) in frames.items():
        basis[node] = [{"word": [], "channel": i, "row": cut[i]}
                       for i in independent(cut)]
    limit = sum(len(f[0]) - len(basis[k]) for k, f in frames.items())
    for depth in range(limit + 1):
        new = {k: list(v) for k, v in basis.items()}
        for key in allowed:
            src, dst, u, _ = edges[key]
            for item in basis[dst]:
                row = mul([item["row"]], u)[0]
                if extend([v["row"] for v in new[src]], [row]):
                    new[src].append({"word": [key] + item["word"],
                                     "channel": item["channel"], "row": row})
        if new == basis:
            return basis, depth
        basis = new
    raise ArithmeticError("observation closure exceeded its dimension bound")


def blind_witness(measured, b):
    for v in kernel(measured):
        delta = flat(mul(b, col(v)))
        if any(delta):
            return {"source": v, "difference": delta}
    return None


def probe_certificate(c, b, basis, depth):
    """Select the earliest independent follow-ups, measured on im(B)."""
    seen = mul(c, b)
    chosen = []
    for row in basis:
        observed = mul([row["row"]], b)
        if extend(seen, observed):
            chosen.append(row)
            seen += observed
    missing = rank(b) - rank(seen)
    return {"closure_depth": depth, "basis": basis,
            "remaining_blind_dimension": missing, "selected": chosen,
            "minimum_complete_horizon": None if missing else
            max((len(row["word"]) for row in chosen), default=0),
            "persistent_witness": blind_witness(seen, b)}
