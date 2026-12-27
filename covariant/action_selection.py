"""Action uniqueness under scalar-packet additivity; exact competing models."""
from fractions import Fraction as F
from . import exact as m
from .model import fields,name,number,require,wire,vector,matrix
from .seam_field import (R,K,RK,full_gradient,full_hessian,full_energy,inertia,
                         branch,curvature,differential,diag,dot,mv)
from .seam import mul,derivative

SCHEMA="covariant-iel/action-selection-1"

def radial(q,gamma):
    return q+gamma*q*q

def radial_branch(z,mu,gamma):
    """Action q+gamma q²+mu||H||²/2-J·H in the normalized EMK sector."""
    q=z*z/2; s=1+gamma*z*z
    j=(mu+s)*z
    modes=[mu+s]*7+[mu+s+2*gamma*z*z,
           mu+s*(z*z-3*z+1),mu+s*(z*z+3*z+1),
           mu+s*(z*z-z+1),mu+s*(z*z+z+1)]
    return {"q":q,"source_z":j,"mode_stiffness":modes,
            "seam_integer":sum(v<0 for v in modes),"nullity":sum(v==0 for v in modes),
            "energy":radial(q,gamma)+mu*z*z/2-j*z}

def radial_full(z,mu,gamma):
    H=[m.zeros(2,2),m.zeros(2,2),m.scale(z,RK)]
    W=m.scale(F(1,4),m.eye(3));Z=[m.zeros(2,2) for _ in range(3)]
    # q curvature energy, gradient in normalized pairing, coordinate gradient is half.
    qgrad=full_gradient(H,W,F(0),Z)
    g=[x/2 for A in qgrad for row in A for x in row]
    Q=full_hessian(H,W,F(0))
    v=m.col(g)
    return m.add(m.add(m.scale(1+gamma*z*z,Q),
                 m.scale(2*gamma,m.mul(v,m.tr(v)))),m.scale(mu/2,m.eye(12)))

def evaluate_poly(p,t):
    out=F(0)
    for a in reversed(p):out=out*t+a
    return out

def invisible_perturbation(nodes,t,eps):
    # q^4 prod_i(q-q_i)^4: same value, slope and Hessian at every calibrated node.
    p=[F(0)]*4+[eps]
    for q in nodes:
        for _ in range(4):p=mul(p,[-q,F(1)])
    dp=derivative(p); ddp=derivative(dp)
    for q in [F(0)]+nodes:
        require(all(evaluate_poly(A,q)==0 for A in (p,dp,ddp)),"calibration mismatch")
    return {"polynomial":p,"heldout_energy_difference":evaluate_poly(p,t),
            "heldout_slope_difference":evaluate_poly(dp,t),
            "heldout_hessian_difference":evaluate_poly(ddp,t)}

def bifurcation(x,y,z,j):
    H=[m.scale(x,R),m.scale(y,K),m.scale(z,RK)]
    J=[m.zeros(2,2),m.zeros(2,2),m.scale(j,RK)]
    W=m.scale(F(1,4),m.eye(3));mu=F(1)
    gradient=full_gradient(H,W,mu,J); A=full_hessian(H,W,mu)
    stationary=all(not any(map(any,M)) for M in gradient)
    inc=inertia(A)
    return {"stationary":stationary,"inertia":inc,"energy":full_energy(H,W,mu,J),
            "symmetric_energy":-j*j/4,"order_parameter":[x,y],
            "decision":"MISMATCH" if not stationary else ("MINIMUM" if inc==[12,0,0] else ("SADDLE" if inc[0] and inc[2] else "NONSTRICT"))}

def compile_action(plan):
    fields(plan,"schema cases")
    require(plan["schema"]==SCHEMA and type(plan["cases"]) is list and plan["cases"],"bad plan")
    cases={}
    for c in plan["cases"]:
        require(type(c) is dict,"bad case")
        k=c.get("kind")
        fields(c,{"ledger":"id kind gamma pairing","additivity":"id kind gamma","radial":"id kind mu gamma",
                  "blind":"id kind nodes epsilon","bifurcation":"id kind source",
                  "calibrate":"id kind mu z_train z_test"}.get(k,""))
        key=name(c["id"]);require(key not in cases,"duplicate case")
        if k in ("ledger","additivity","radial"):require(number(c["gamma"])>=0,"negative quartic")
        if k=="ledger":require(m.positive_definite(matrix(c["pairing"],2,2)),"invalid information pairing")
        if k in ("radial","calibrate"):require(number(c["mu"])>0,"bad stiffness")
        if k=="blind":
            require(type(c["nodes"]) is list and 1<=len(c["nodes"])<=12 and all(number(x)>=0 for x in c["nodes"]),"bad calibration nodes")
            require(number(c["epsilon"])>0,"bad epsilon")
        if k=="bifurcation":number(c["source"])
        if k=="calibrate":require(number(c["z_train"])>0 and number(c["z_test"])>0 and c["z_train"]!=c["z_test"],"bad calibration")
        cases[key]=c
    return cases

def evaluate_action(c,obs):
    require(c["id"]==obs["id"],"wrong id")
    k=c["kind"]
    if k=="ledger":
        fields(obs,"id mean residual")
        W=matrix(c["pairing"],2,2);x=vector(obs["mean"],2);y=vector(obs["residual"],2);g=number(c["gamma"])
        a,b=dot(x,mv(W,x))/2,dot(y,mv(W,y))/2;cxy=dot(x,mv(W,y))
        defect=(radial(a+b+cxy,g)+radial(a+b-cxy,g))/2-radial(a,g)-radial(b,g)
        require(defect==g*(2*a*b+cxy*cxy),"recognition cost identity")
        r={"defect":defect,"decision":"LEDGER_COMPATIBLE" if not defect else "LEDGER_VIOLATION","certified":defect==0}
    elif k=="additivity":
        fields(obs,"id q1 q2")
        a,b=number(obs["q1"]),number(obs["q2"]);g=number(c["gamma"])
        require(a>=0 and b>=0,"negative packet norm")
        d=radial(a+b,g)-radial(a,g)-radial(b,g)
        r={"defect":d,"decision":"ADDITIVE_AT_PAIR" if d==0 else "NONADDITIVE","certified":d==0}
    elif k=="radial":
        fields(obs,"id z claimed_index")
        z=number(obs["z"]);mu=number(c["mu"]);g=number(c["gamma"])
        require(z>=0 and type(obs["claimed_index"]) is int,"bad radial case")
        r=radial_branch(z,mu,g)
        inc=inertia(radial_full(z,mu,g));require(inc==[12-r["seam_integer"]-r["nullity"],r["nullity"],r["seam_integer"]],"radial full Hessian mismatch")
        ok=r["seam_integer"]==obs["claimed_index"]
        r|={"decision":"PROVED" if ok else "MISMATCH","certified":ok,"full_inertia":inc}
    elif k=="blind":
        fields(obs,"id heldout")
        nodes=[number(v) for v in c["nodes"]];t=number(obs["heldout"])
        require(t>max(nodes+[F(0)]),"heldout must exceed calibration nodes")
        r=invisible_perturbation(nodes,t,number(c["epsilon"]))
        r|={"decision":"NONUNIQUE","certified":True}
    elif k=="bifurcation":
        fields(obs,"id h claim")
        require(obs["claim"] in ("MINIMUM","SADDLE","NONSTRICT"),"unknown claim")
        r=bifurcation(*vector(obs["h"],3),number(c["source"]))
        ok=r["decision"]==obs["claim"];r|={"certified":ok}
        if not ok:r["decision"]="MISMATCH"
    else:
        fields(obs,"id train_source test_source")
        mu=number(c["mu"]);z=number(c["z_train"]);t=number(c["z_test"])
        g=(number(obs["train_source"])/z-1-mu)/(z*z)
        require(g>=0,"outside calibrated family")
        p=radial_branch(t,mu,g);ok=p["source_z"]==number(obs["test_source"])
        r={"gamma":g,"predicted":p,"observed_test_source":number(obs["test_source"]),
           "decision":"COMPATIBLE" if ok else "MISMATCH","certified":ok}
    return wire(r|{"kind":k})
