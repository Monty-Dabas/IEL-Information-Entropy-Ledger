"""Exact Bloch-vector seam recovery and independently calibrated order tests."""
from fractions import Fraction as F
from . import exact as m
from .model import fields, name, number, require, vector, wire

SCHEMA = "covariant-iel/quantum-seam-1"
E = {"x":[F(1),F(0),F(0)],"y":[F(0),F(1),F(0)],"z":[F(0),F(0),F(1)],
     "-z":[F(0),F(0),F(-1)]}

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def cross(a,b):
    return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]

def apply(A,v):
    return m.flat(m.mul(A,m.col(v)))

def rotation(axis,u):
    c,s=(1-u*u)/(1+u*u),2*u/(1+u*u)
    if axis=="x":
        return [[F(1),F(0),F(0)],[F(0),c,-s],[F(0),s,c]]
    if axis=="z":
        return [[c,-s,F(0)],[s,c,F(0)],[F(0),F(0),F(1)]]
    raise ValueError("bad axis")

def recover_rotation(probes, readings):
    """Recover a promised proper rotation from two independent axis probes."""
    if len(probes)<2:
        return {"decision":"UNDERDETERMINED","certified":False,"settings":3*len(probes)}
    x,y=(E[k] for k in probes[:2])
    a,b=readings[:2]
    if dot(a,a)!=1 or dot(b,b)!=1 or dot(a,b)!=0:
        return {"decision":"OFF_MODEL","certified":False,"settings":3*len(probes)}
    S=m.mul(m.tr([a,b,cross(a,b)]),m.inv(m.tr([x,y,cross(x,y)])))
    require(m.mul(m.tr(S),S)==m.eye(3),"rotation reconstruction failed")
    mismatches=[k for k,v in zip(probes,readings,strict=True) if apply(S,E[k])!=v]
    return {"decision":"MISMATCH" if mismatches else "RECOVERED",
            "certified":not mismatches,"rotation":S,"residue":m.sub(S,m.eye(3)),
            "settings":3*len(probes),"heldout_mismatches":mismatches,
            "unmeasured_axis":next((k for k in ("x","y","z") if k not in probes),None)}

def affine(probes, readings):
    """Complete four-preparation conventional affine reconstruction."""
    X=m.tr([E[k]+[F(1)] for k in probes])
    return m.mul(m.tr(readings),m.inv(X))

def compile_quantum(plan):
    fields(plan,"schema cases")
    require(plan["schema"]==SCHEMA and type(plan["cases"]) is list and plan["cases"],"bad plan")
    cases={}
    for c in plan["cases"]:
        require(type(c) is dict,"bad case")
        kind=c.get("kind")
        fields(c,{"rotation":"id kind probes","order":"id kind a b"}.get(kind,""))
        key=name(c["id"])
        require(key not in cases,"duplicate case")
        if kind=="rotation":
            p=c["probes"]
            require(type(p) is list and 1<=len(p)<=3 and all(k in ("x","y","z") for k in p) and len(set(p))==len(p),"bad probes")
        else:
            number(c["a"]); number(c["b"])
        cases[key]=c
    return cases

def evaluate_quantum(c,obs):
    require(c["id"]==obs["id"],"wrong case")
    if c["kind"]=="rotation":
        fields(obs,"id readings")
        p=c["probes"]
        require(type(obs["readings"]) is list and len(obs["readings"])==len(p),"wrong number of readings")
        Y=[vector(v,3) for v in obs["readings"]]
        require(all(dot(v,v)<=1 for v in Y),"unphysical Bloch vector")
        r=recover_rotation(p,Y)
    else:
        fields(obs,"id x_after_xz x_after_zx")
        a,b=number(c["a"]),number(c["b"])
        U,V=rotation("x",a),rotation("z",b)
        Fmat=m.sub(m.mul(V,U),m.mul(U,V))
        expected=(apply(m.mul(V,U),E["z"])[0],apply(m.mul(U,V),E["z"])[0])
        obsx=(number(obs["x_after_xz"]),number(obs["x_after_zx"]))
        require(all(abs(v)<=1 for v in obsx),"unphysical expectation")
        delta=2*a*b/((1+a*a)*(1+b*b))
        require((expected[0]-expected[1])/2==delta,"order identity")
        ok=expected==obsx
        r={"decision":"COMPATIBLE" if ok else "MISMATCH","certified":ok,
           "predicted_expectations":list(expected),"observed_expectations":list(obsx),
           "predicted_probability_difference":delta,
           "observed_probability_difference":(obsx[0]-obsx[1])/2,
           "mixed_curvature":Fmat,"curvature_rank":m.rank(Fmat),"settings":2}
    return wire(r|{"kind":c["kind"]})
