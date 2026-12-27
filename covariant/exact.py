"""Small dense rational matrices for the finite covariant IEL verifier.

Matrices are rectangular lists of rows. Inputs may contain integers or
Fractions. Elimination works on a fresh copy, with deterministic pivots.
"""

from fractions import Fraction


def _q(value):
    if type(value) is Fraction:
        return value
    if type(value) is not int:
        raise TypeError("expected an integer or Fraction")
    return Fraction(value)


def zeros(m, n):
    return [[Fraction(0)] * n for _ in range(m)]


def eye(n):
    result = zeros(n, n)
    for i in range(n):
        result[i][i] = Fraction(1)
    return result


def col(values):
    return [[_q(x)] for x in values]


def flat(column):
    return [_q(x) for (x,) in column]


def tr(A):
    return [list(map(_q, row)) for row in zip(*A, strict=True)]


def mul(A, B, *more):
    A = [list(map(_q, row)) for row in A]
    for right in (B, *more):
        columns = tr(right)
        A = [[sum((x * y for x, y in zip(row, c, strict=True)), Fraction(0))
              for c in columns] for row in A]
    return A


def add(A, B):
    return [[_q(x) + _q(y) for x, y in zip(a, b, strict=True)]
            for a, b in zip(A, B, strict=True)]


def scale(s, A):
    k = _q(s)
    return [[k * _q(x) for x in row] for row in A]


def sub(A, B):
    return add(A, scale(-1, B))


def hcat(A, B):
    return [list(map(_q, a)) + list(map(_q, b)) for a, b in zip(A, B, strict=True)]


def block_diag(A, B):
    return hcat(A, zeros(len(A), len(B[0]))) + hcat(zeros(len(B), len(A[0])), B)


def _reduce(A, width):
    """Gauss-Jordan reduction of the first width columns, carrying any extras."""
    M = [list(map(_q, row)) for row in A]
    pivots = []
    for j in range(width):
        i = len(pivots)
        k = next((r for r in range(i, len(M)) if M[r][j]), None)
        if k is None:
            continue
        M[i], M[k] = M[k], M[i]
        p = M[i][j]
        M[i] = [x / p for x in M[i]]
        for r, row in enumerate(M):
            if r != i and row[j]:
                M[r] = [x - row[j] * y for x, y in zip(row, M[i], strict=True)]
        pivots.append(j)
    return M, pivots


def rank(A):
    return len(_reduce(A, len(A[0]))[1]) if A else 0


def independent(A):
    """Return the original indices of the first independent rows, in order."""
    return _reduce(tr(A), len(A))[1]


def extend(A, rows):
    return [i - len(A) for i in independent(A + rows) if i >= len(A)]


def inv(A):
    n = len(A)
    if not n or any(len(row) != n for row in A):
        raise ValueError("expected a nonempty square matrix")
    M, pivots = _reduce(hcat(A, eye(n)), n)
    if len(pivots) != n:
        raise ValueError("singular matrix")
    return [row[n:] for row in M]


def positive_definite(A):
    """Test symmetry and successive positive Schur pivots without square roots."""
    if not A or any(len(row) != len(A) for row in A) or A != tr(A):
        return False
    M = tr(A)
    while M:
        p = M[0][0]
        if p <= 0:
            return False
        M = [[x - row[0] * y / p for x, y in zip(row[1:], M[0][1:], strict=True)]
             for row in M[1:]]
    return True


def kernel(A):
    """Return one null vector per free column, in increasing column order."""
    n = len(A[0])
    M, pivots = _reduce(A, n)
    basis = []
    for j in range(n):
        if j not in pivots:
            vector = [Fraction(0)] * n
            vector[j] = Fraction(1)
            for i, k in enumerate(pivots):
                vector[k] = -M[i][j]
            basis.append(vector)
    return basis


def solve(A, b):
    """Return (x, None) with Ax=b, or (None, w) with wᵀA=0 and wᵀb≠0."""
    n = len(A[0])
    M, pivots = _reduce(hcat(hcat(A, col(b)), eye(len(A))), n)
    for row in M[len(pivots):]:
        if row[n]:
            return None, row[n + 1:]
    x = [Fraction(0)] * n
    for i, j in enumerate(pivots):
        x[j] = M[i][n]
    return x, None
