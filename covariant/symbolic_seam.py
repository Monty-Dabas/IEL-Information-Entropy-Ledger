"""Exact TVSP directional tower. Run from the IEL root with
python3.12 -IB covariant/symbolic_seam.py (optional SymPy 1.14).

Work on a positive Hessian chart around s=0 with c>0, D=ca-b²>0.
The flat response component is f=(1+v)H_vv. Along (0,t) both e_v
and W=h(1,-b/c) are parallel, h=sqrt(D(0)/D). Thus differentiating
A_n=(nabla^(n+1) f)(e_v,...,e_v,W) gives A_(n+1), with A_0=-bh.
This proves A_n=-b h^(n) for all available orders.

Write g=h'/h. Then g'=2g²-D''/(2D) and
A_0 A_2-3 A_1² = -b² h² D''/(2D).
For b nonzero the odd-factor tower throughout an interval requires
D''=0 there. Conversely affine D gives (h g^n)'=(2n+1) h g^(n+1),
so induction proves A_n=-b h (2n-1)!! g^n at every depth. The raw
identity includes g=0. Normalized crossings require nonzero divisors.
At a single point D''=0 tests only the first obstruction. Indeed adding
epsilon*t^(m+1) to affine D preserves A_0,...,A_m at zero but changes
A_(m+1) there by b*epsilon*(m+1)!/(2D(0)), m>=1.
"""

import sympy as sp


def equal(actual, expected, label):
    diff = actual - expected
    terms = list(diff) if isinstance(diff, sp.MatrixBase) else [diff]
    for term in terms:
        if sp.cancel(term) != 0:
            raise ArithmeticError(f"{label} failed with residual {term}")


def six_channels(s, t):
    """Differentiate TLM-1 (1), (15) in both slots before restricting to s=0."""
    mu, d = sp.symbols("mu d", real=True)
    u = 10*s - 10*t + s**2 + s*t + 5*t**2/2 + mu*s**2*t/2
    H = sp.hessian(u, (s, t))
    a, c, delta = H[0, 0], H[1, 1], H.det()
    S, V, P = 1+s, 1+t, -u.diff(t)
    channels = sp.Matrix([-S*delta/c, -S*a, -V*c, -V*delta/a, P/c, P*a/delta])
    w = sp.Matrix([1, -sp.Rational(1, 5)])
    r = (channels.jacobian([s, t])*w).subs(s, 0)
    D = delta.subs(s, 0)
    equal(D, 9+5*mu*t, "TLM determinant")
    expected = sp.Matrix([
        (3*mu-d)/5, (mu-1-d)/5, 1,
        3 + 10*(mu-2)/(d+1) + 5*(mu-2)/(d+1)**2,
        0, -sp.Rational(2, 5) + (4*mu+3)/d + 3*(10*mu+9)/(5*d**2),
    ])
    equal(r, expected.subs(d, D), "six transverse readings divided by h")

    # For lambdaV, A_0=h*r_V and A_n=d^n A_0/dt^n. A weak geometric
    # reference law across all depths forces J=A_0 A_2/A_1² constant
    # wherever the ratios exist. At mu=1, A_0=-3 sqrt(D)/5, so the
    # derivatives are proportional to D^(1/2-n) at every order.
    amplitude = 3*r[1]/sp.sqrt(D)
    J = sp.cancel(amplitude*amplitude.diff(t, 2)/amplitude.diff(t)**2)
    equal(J, -1 + 4*(mu-1)**2/(D+mu-1)**2, "lambdaV J")
    equal(J.diff(t).subs({t: 0, mu: 2}), -sp.Rational(2, 25), "lambdaV J' at mu=2")
    equal(J.subs(mu, 1), -1, "lambdaV J at mu=1")
    equal(J.diff(t).subs(mu, 1), 0, "lambdaV J' at mu=1")
    equal(amplitude.subs(mu, 1), -3*sp.sqrt(9+5*t)/5, "lambdaV power at mu=1")


def main():
    s, t, b = sp.symbols("s t b", real=True)
    six_channels(s, t)
    c = sp.Symbol("c", positive=True)
    a = sp.Function("a")(t)
    u = 10*s - 10*t + a*s**2/2 + b*s*t + c*t**2/2
    H = sp.hessian(u, (s, t))
    H0 = H.subs(s, 0)
    D = H0.det()
    equal(D, c*a - b**2, "axis determinant")
    # Keep all transverse terms of the nonlinear Hessian until after
    # differentiating the two connections, including H_vv=c+a'' s²/2.
    S, V = [H.adjugate()*H.diff(x)/(2*H.det()) for x in (s, t)]
    F = (V.diff(s) - S.diff(t) + S*V - V*S).subs(s, 0)
    g = -D.diff(t)/(2*D)
    kappa = (H0*F)[0, 1]/D
    equal(H0*F, D*g**2/c * sp.Matrix([[0, 1], [-1, 0]]), "full curvature")
    equal(kappa, g**2/c, "Gaussian curvature")
    G = V.subs(s, 0)
    w = sp.Matrix([1, -b/c])
    equal(G*sp.Matrix([0, 1]), sp.zeros(2, 1), "parallel tangent")
    equal(G*w + g*w, sp.zeros(2, 1), "parallel transverse direction")
    h2 = D.subs(t, 0)/D
    equal(h2.diff(t), 2*g*h2, "positive transport scale")
    equal(g.diff(t), 2*g**2 - D.diff(t, 2)/(2*D), "Riccati defect")

    f = (1+t)*H[1, 1]
    df = sp.Matrix([[f.diff(s), f.diff(t)]]).subs(s, 0)

    def tower(row, connection, depth):
        # Evaluate derivative slots on e_v. The remaining covector is
        # contracted with the fixed w, so these entries are A_n/h.
        values = []
        for _ in range(depth+1):
            values.append(sp.factor((row*w)[0]))
            row = (row.diff(t) - row*connection).applyfunc(sp.factor)
        return values

    q0, q1, q2 = tower(df, G, 2)
    equal(q0, -b, "initial derivative")
    equal(q1, -b*g, "first crossing")
    equal(q0*q2 - 3*q1**2, -b**2*D.diff(t, 2)/(2*D), "depth defect / h²")

    def check_profile(d, affine):
        # Both profiles share b=1, c=5, D(0)=D'(0)=9.
        def specialize(expr):
            return expr.subs(a, (d+1)/5).doit().subs({b: 1, c: 5})

        h = sp.sqrt(9/d)
        q = [v.subs({b: 1, c: 5}) for v in tower(specialize(df), specialize(G), 7)]
        for n, val in enumerate(q):
            equal(val, -sp.diff(h, t, n)/h, f"parallel-slot derivative {n}")
            if affine:
                equal(val, -sp.factorial2(2*n-1)*specialize(g)**n, f"affine depth {n}")
                equal(val/val.subs(t, 0), (9/d)**n, f"odd scaling after removing h {n}")
        equal(specialize(kappa).subs(t, 0), sp.Rational(1, 20), "matched curvature")
        return q

    check_profile(9*(1+t), True)
    nonlinear = check_profile(9*(1+t+t**2), False)
    A = [v.subs(t, 0) for v in nonlinear[:4]]
    equal(sp.Matrix(A), sp.Matrix([-1, sp.Rational(1, 2), sp.Rational(1, 4),
                                   -sp.Rational(21, 8)]), "nonlinear amplitudes")
    equal(A[0]*A[2] - 3*A[1]**2, -1, "division-free obstruction")
    equal(A[1]/A[0], -sp.Rational(1, 2), "first odd ratio")
    equal(A[2]/(3*A[1]), sp.Rational(1, 6), "second odd ratio")
    # At zero every defined reference ratio R_n equals one. Test away
    # from the reference to distinguish R_1 from h³.
    point = sp.Rational(3, 5)
    h = 1/sp.sqrt(1 + point + point**2)
    r0, r1, r2 = [h*nonlinear[n].subs(t, point)/A[n] for n in range(3)]
    equal(r1, sp.Rational(275, 343), "nonlinear R_1")
    equal(h**3, sp.Rational(125, 343), "affine prediction on nonlinear input")
    equal(r2*r0, -sp.Rational(104375, 117649), "nonlinear R_2 R_0")
    equal(r1**2, sp.Rational(75625, 117649), "nonlinear R_1²")
    equal(r2*r0 - r1**2, -sp.Rational(180000, 117649), "weak crossing defect")
    print("PASS  six TLM channels, lambdaV J'(0) at mu=2 and mu=1")
    print("PASS  symbolic Hessian, curvature, parallel slots and D'' obstruction")
    print("PASS  affine and nonlinear covariant derivatives through depth 7")
    print("PASS  matched curvature 1/20 at zero, nonlinear ratios -1/2 and 1/6")
    print(f"PASS  at t={point}, R_1={r1} and h^3={h**3}")
    print(f"PASS  weak crossing fails by R_2 R_0 - R_1^2 = {r2*r0-r1**2}")


if __name__ == "__main__":
    main()
