"""GEL exact finite recognition certificates. No floating point arithmetic."""
from fractions import Fraction as F
from math import factorial

from . import exact as m
from .model import fields, matrix, name, number, require, wire

SCHEMA = "covariant-iel/gel-1"
EDGES = ("lower", "upper", "left", "right")


def cols(A, ids):
    return [[row[i] for i in ids] for row in A]


def recover(X, Y, B):
    """Solve (S-B)X=Y-BX. Return rank, witnesses and a canonical extension."""
    E = m.sub(Y, m.mul(B, X))
    r = m.rank(X)
    null = m.kernel(m.tr(X))
    out = {"rank": r, "missing_columns": len(X)-r, "residue": E,
           "invisible_covectors": null}
    correction = []
    for row in E:
        v, w = m.solve(m.tr(X), row)
        if w is not None:
            return out | {"decision": "INCONSISTENT", "relation_witness": w,
                          "residue_on_witness": sum(a*b for a,b in zip(row,w,strict=True))}
        correction.append(v)
    S = m.add(B, correction)
    require(m.mul(S, X) == Y, "internal recovery error")
    out |= {"extension": S, "correction": correction}
    if r < len(X):
        return out | {"decision": "UNDERDETERMINED"}
    return out | {"decision": "RECOVERED" if m.rank(S) == len(S) else "SINGULAR"}


def read_rect(A, k, n=None):
    require(type(A) is list and A and type(A[0]) is list and A[0], "bad probe matrix")
    R = matrix(A, n if n is not None else len(A[0]), k)
    require(len(R[0]) > 0 and len(R[0]) <= 16, "probe count outside supported range")
    return R


def edge_config(raw, k):
    fields(raw, "source baseline")
    X = read_rect(raw["source"], k)
    return X, matrix(raw["baseline"], k, k)


def compile_gel(plan):
    fields(plan, "schema cases")
    require(plan["schema"] == SCHEMA and type(plan["cases"]) is list and plan["cases"], "bad GEL plan")
    cases = {}
    for c in plan["cases"]:
        require(type(c) is dict, "bad GEL case")
        kind = c.get("kind")
        fields(c, {"recovery":"id kind dimension edge",
                   "jet":"id kind dimension edge source_derivative lower_generator upper_generator",
                   "square":"id kind dimension edges",
                   "cut":"id kind dimension visible",
                   "euler":"id kind a b step order",
                   "completion":"id kind order"}.get(kind,""))
        key = name(c["id"])
        require(key not in cases, "duplicate case")
        if kind in ("recovery","jet","square","cut"):
            k = c["dimension"]
            require(type(k) is int and 1 <= k <= 8, "bad carrier dimension")
            if kind == "cut":
                v = c["visible"]
                require(type(v) is int and 0 < v < k, "bad cut")
                prepared = (k,v)
            elif kind == "square":
                fields(c["edges"], " ".join(EDGES))
                prepared = {e:edge_config(c["edges"][e],k) for e in EDGES}
            else:
                X,B = edge_config(c["edge"],k)
                prepared = (X,B)
                if kind == "jet":
                    prepared += (matrix(c["source_derivative"],len(X[0]),k),
                                 matrix(c["lower_generator"],k,k),matrix(c["upper_generator"],k,k))
        else:
            n = c["order"]
            require(type(n) is int and 2 <= n <= 64, "bad series order")
            prepared = (n,) if kind == "completion" else (number(c["a"]),number(c["b"]),number(c["step"]),n)
        cases[key] = (c,prepared)
    return cases


def one_edge(config, target):
    X,B = config
    return recover(X,matrix(target,len(X[0]),len(X)),B)


def euler(a,b,t,n):
    I = m.eye(2)
    R = [[0,-1],[1,0]]
    K = [[1,0],[0,-1]]
    G = m.add(m.scale(a,R),m.scale(b,K))
    delta = b*b-a*a
    require(m.mul(G,G) == m.scale(delta,I), "incorrect square")
    terms = [I]
    for j in range(1,n+1):
        terms.append(m.scale(t/j,m.mul(terms[-1],G)))
    total = m.zeros(2,2)
    for part in terms:
        total = m.add(total,part)
    C = sum(delta**j*t**(2*j)/factorial(2*j) for j in range(n//2+1))
    D = sum(delta**j*t**(2*j+1)/factorial(2*j+1) for j in range((n+1)//2))
    require(total == m.add(m.scale(C,I),m.scale(D,G)), "series split failure")
    norm = abs(t)*(abs(a)+abs(b))
    require(norm < n+2, "increase order for geometric tail bound")
    tail = F(0) if delta == 0 else norm**(n+1)/factorial(n+1)/(1-norm/(n+2))
    # Noncommuting phase/seam infinitesimal mixed direction.
    bracket = m.sub(m.mul(R,K),m.mul(K,R))
    require(bracket == m.scale(2,m.mul(R,K)), "EMK bracket")
    return {"decision":"PROVED","delta":delta,"generator":G,
            "sector":"hyperbolic" if delta>0 else ("circular" if delta<0 else "nilpotent"),
            "partial":total,"entry_error_bound":tail,"mixed_bracket":bracket}


def atan_bounds(q,n):
    s = sum((-1)**j*q**(2*j+1)/F(2*j+1) for j in range(n))
    end = s+(-1)**n*q**(2*n+1)/F(2*n+1)
    return min(s,end),max(s,end)


def completion(n, charges):
    # Rational brackets, with a proof of convergence in GEL-6.
    e0 = sum(F(1,factorial(j)) for j in range(n+1))
    e1 = e0+F(1,factorial(n+1))/(1-F(1,n+2))
    a,b = atan_bounds(F(1,5),n)
    c,d = atan_bounds(F(1,239),n)
    p0,p1 = 16*a-4*d,16*b-4*c
    R = [[0,-1],[1,0]]
    action = m.eye(2)
    require(type(charges) is list and charges and all(type(x) is int for x in charges),"bad winding record")
    for q in charges:
        for _ in range(q%4):
            action = m.mul(R,action)
    winding,rem = divmod(sum(charges),4)
    check = m.eye(2)
    for _ in range(rem):
        check = m.mul(R,check)
    require(action == check,"return mismatch")
    return {"decision":"PROVED","e_interval":[e0,e1],"pi_interval":[p0,p1],
            "phase":action,"winding":winding,"quarter_remainder":rem,"charge_total":sum(charges)}


def evaluate_gel(compiled, obs):
    c,p = compiled
    kind = c["kind"]
    fields(obs, {"recovery":"id target","jet":"id target target_derivative",
                 "square":"id targets","cut":"id first second","euler":"id","completion":"id charges"}[kind])
    require(c["id"] == obs["id"],"wrong case")
    if kind == "recovery":
        report = one_edge(p,obs["target"])
        certify = report["decision"] == "RECOVERED"
    elif kind == "jet":
        X,B,Xp,G0,G1 = p
        Y = matrix(obs["target"],len(X[0]),len(X))
        Yp = matrix(obs["target_derivative"],len(X[0]),len(X))
        report = recover(X,Y,B)
        certify = False
        if report["decision"] == "RECOVERED":
            S = report["extension"]
            Sp = recover(X,m.sub(Yp,m.mul(S,Xp)),m.zeros(len(X),len(X)))
            report["derivative_recovery"] = Sp
            if Sp["decision"] in ("RECOVERED","SINGULAR"):
                D = Sp["extension"]
                curvature = m.sub(m.sub(D,m.mul(G1,S)),m.scale(-1,m.mul(S,G0)))
                # Verify independently declared generators against both frame jets.
                source_defect = m.sub(Xp,m.mul(G0,X))
                target_defect = m.sub(Yp,m.mul(G1,Y))
                certify = not any(map(any,curvature+source_defect+target_defect))
                report |= {"decision":"COMPATIBLE" if certify else "OBSTRUCTED",
                           "seam_derivative":D,"mixed_curvature":curvature,
                           "source_defect":source_defect,"target_defect":target_defect,
                           "transported_generator":m.mul(m.add(D,m.mul(S,G0)),m.inv(S))}
            else:
                report["decision"] = "INCONSISTENT_JET"
    elif kind == "square":
        fields(obs["targets"]," ".join(EDGES))
        reports = {e:one_edge(p[e],obs["targets"][e]) for e in EDGES}
        report = {"edges":reports,"decision":"EDGE_UNRESOLVED"}
        certify = False
        if all(r["decision"] == "RECOVERED" for r in reports.values()):
            U0,U1,S0,S1 = (reports[e]["extension"] for e in EDGES)
            A,B = m.mul(S1,U0),m.mul(U1,S0)
            defect = m.sub(A,B)
            certify = not any(map(any,defect))
            report |= {"decision":"FLAT" if certify else "CURVED","route_A":A,"route_B":B,
                       "difference":defect,"loop":m.mul(m.inv(B),A),
                       "difference_rank":m.rank(defect)}
    elif kind == "cut":
        k,v = p
        U,V = (matrix(obs[key],k,k) for key in ("first","second"))
        require(m.rank(U)==k and m.rank(V)==k,"singular full transport")
        P = m.eye(k)
        for j in range(v,k):
            P[j][j] = F(0)
        Q = m.sub(m.eye(k),P)
        direct = m.mul(P,V,U,P)
        compressed = m.mul(P,V,P,U,P)
        residue = m.mul(P,V,Q,U,P)
        require(m.sub(direct,compressed)==residue,"cut composition identity")
        # Compatibility of the full arrows is stronger than a vanishing product.
        compat = all(m.mul(P,T)==m.mul(T,P) for T in (U,V))
        report = {"decision":"PROVED","generated_residue":residue,"direct":direct,
                  "visible_only":compressed,"cut_compatible":compat,
                  "first_full":U,"second_full":V}
        certify = True
    elif kind == "euler":
        report = euler(*p)
        certify = True
    else:
        report = completion(*p,obs["charges"])
        certify = True
    return wire(report | {"kind":kind,"certified":certify})
