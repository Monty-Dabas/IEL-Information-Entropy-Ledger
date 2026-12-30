"""Finite rational positive-return compatibility and minimum retained memory.

A consumer must declare its source operators and Euclidean orthonormal port.
No causal geometry, clock, source authenticity or physical law is inferred.
"""
from .exact import _reduce, eye, mul, rank, sub, tr
from .model import require


def return_defect(t, l, r):
    """P10: first/second moment agreement iff exact intertwining, on this profile."""
    n, k = len(t), len(r)
    require(n > 0 and k > 0 and all(len(row)==n for row in t) and
            all(len(row)==k for row in r) and len(l)==n and
            all(len(row)==k for row in l), "invalid return dimensions")
    require(t == tr(t) and r == tr(r), "self-adjoint returns required")
    require(mul(tr(l), l) == eye(k), "isometric port required")
    first = mul(tr(l), t, l)
    error = sub(mul(t, l), mul(l, r))
    second = sub(mul(tr(l), t, t, l), mul(r, r))
    gram = mul(tr(error), error)
    matches_first = first == r
    if matches_first:
        require(second == gram, "P10 identity failed")
    return {"first_matches": matches_first, "second_matches": not any(map(any, second)),
            "intertwines": not any(map(any, error)), "second_defect": second,
            "residual_gram": gram}


def retained_memory(seed, operators):
    """P3/AEG: smallest common invariant row hull containing the seed."""
    require(seed and seed[0] and all(len(row)==len(seed[0]) for row in seed),
            "nonempty rectangular seed required")
    n = len(seed[0])
    require(all(len(op)==n and all(len(row)==n for row in op) for op in operators),
            "invalid operator dimensions")
    def basis(rows):
        reduced, pivots = _reduce(rows, n)
        return reduced[:len(pivots)]
    u = basis(seed)
    ranks = [len(u)]
    while True:
        v = basis(u + [row for op in operators for row in mul(u, op)]) if u else []
        if len(v) == len(u):
            return {"basis": u, "ranks": ranks, "extra_coordinates": len(u)-ranks[0]}
        u = v
        ranks.append(len(u))
