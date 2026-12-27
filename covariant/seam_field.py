"""Exact EMK curvature action, information pairing and spectral seam index.

All calculations are on a declared finite real EMK representation.
"""
from fractions import Fraction as F
from . import exact as m
from .model import fields, name, number, require, vector, matrix, wire

SCHEMA="covariant-iel/seam-field-1"
R=[[0,-1],[1,0]]
K=[[0,1],[1,0]]
RK=m.mul(R,K)
G=[R,K,RK]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b,strict=True))

def mv(A,x):
    return m.flat(m.mul(A,m.col(x)))

def outer(a,b):
    return m.mul(m.col(a),[b])

def diag(v):
    return [[x if i==j else F(0) for j in range(len(v))] for i,x in enumerate(v)]

def covariance(stats,groups):
    """Uniform finite measure, exact total covariance, declared partition."""
    n=len(stats); d=len(stats[0])
    mean=[sum(row[j] for row in stats)/n for j in range(d)]
    total=m.zeros(d,d); kept=m.zeros(d,d); discarded=m.zeros(d,d)
    for row in stats:
        v=[a-b for a,b in zip(row,mean,strict=True)]
        total=m.add(total,m.scale(F(1,n),outer(v,v)))
    for label in sorted(set(groups)):
        block=[row for row,g in zip(stats,groups,strict=True) if g==label]
        center=[sum(row[j] for row in block)/len(block) for j in range(d)]
        v=[a-b for a,b in zip(center,mean,strict=True)]
        kept=m.add(kept,m.scale(F(len(block),n),outer(v,v)))
        for row in block:
            v=[a-b for a,b in zip(row,center,strict=True)]
            discarded=m.add(discarded,m.scale(F(1,n),outer(v,v)))
    require(total==m.add(kept,discarded),"covariance ledger")
    return total,kept,discarded

def inertia(A):
    """Exact symmetric congruence, returns positive, zero, negative counts."""
    A=[list(map(F,row)) for row in A]
    require(A==m.tr(A),"symmetric form required")
    pos=zero=neg=0
    while A:
        n=len(A)
        i=next((i for i in range(n) if A[i][i]),None)
        if i is None:
            pair=next(((i,j) for i in range(n) for j in range(i+1,n) if A[i][j]),None)
            if pair is None:
                zero+=n;break
            i,j=pair
            T=m.eye(n); T[j][i]=F(1)
            A=m.mul(m.tr(T),A,T)
        idx=[i]+[k for k in range(n) if k!=i]
        A=[[A[i][j] for j in idx] for i in idx]
        p=A[0][0]
        pos+=p>0;neg+=p<0
        A=[[A[i][j]-A[i][0]*A[0][j]/p for j in range(1,n)] for i in range(1,n)]
    return [pos,zero,neg]

def curvature(h):
    x,y,z=h
    f=[x*y-z,y*z-x,z*x-y]
    H=[m.scale(x,g) for x,g in zip(h,G,strict=True)]
    for (i,j,k,sgn),value in zip(((0,1,2,2),(1,2,0,-2),(2,0,1,2)),f,strict=True):
        bracket=m.sub(m.mul(H[i],H[j]),m.mul(H[j],H[i]))
        actual=m.sub(bracket,m.scale(sgn,H[k]))
        require(actual==m.scale(sgn*value,G[k]),"EMK curvature mismatch")
    D=[[y,x,-1],[-1,z,y],[z,-1,x]]
    return f,D

def differential(h,W,mu,j):
    f,D=curvature(h)
    Wf=mv(W,f)
    grad=[a+mu*x-y for a,x,y in zip(mv(m.tr(D),Wf),h,j,strict=True)]
    S=m.add(m.mul(m.tr(D),W,D),m.scale(mu,m.eye(3)))
    C=[[0,Wf[0],Wf[2]],[Wf[0],0,Wf[1]],[Wf[2],Wf[1],0]]
    A=m.add(S,C)
    energy=(dot(f,Wf)+mu*dot(h,h))/2-dot(j,h)
    return {"curvature":f,"jacobian":D,"gradient":grad,"positive_form":S,
            "curvature_hessian":C,"hessian":A,"inertia":inertia(A),"energy":energy}

def branch(z,w1,w,mu):
    """On h=(0,0,z), W=diag(w1,w,w), source j_z=(w1+mu)z."""
    require(z>=0 and w1>0 and w>0 and mu>0,"positive branch parameters required")
    h=[F(0),F(0),z]; W=diag([w1,w,w]); j=[F(0),F(0),(w1+mu)*z]
    report=differential(h,W,mu,j)
    v=[F(1),F(1),F(0)]; u=[F(1),F(-1),F(0)]
    # Positive curvature correction and a rank-one adverse packet.
    S=m.add(report["positive_form"],m.scale(w1*z/2,outer(u,u)))
    C=w1*z/2
    B=C*dot(v,mv(m.inv(S),v))
    require(m.sub(S,m.scale(C,outer(v,v)))==report["hessian"],"source split mismatch")
    eigen=[w*(1+z*z-2*z)+mu-w1*z,w*(1+z*z+2*z)+mu+w1*z,w1+mu]
    require(report["inertia"]==[sum(x>0 for x in eigen),sum(x==0 for x in eigen),sum(x<0 for x in eigen)],"inertia mismatch")
    require(report["inertia"][2]==int(B>1) and report["inertia"][1]==int(B==1),"threshold mismatch")
    extra={}
    if w1==w==1:
        H=[m.zeros(2,2),m.zeros(2,2),m.scale(z,RK)]
        J=[m.zeros(2,2),m.zeros(2,2),m.scale((1+mu)*z,RK)]
        Wfull=m.scale(F(1,4),m.eye(3))
        H12=full_hessian(H,Wfull,mu)
        modes=[1+mu]*8+[z*z+1+mu-3*z,z*z+1+mu+3*z,z*z+1+mu-z,z*z+1+mu+z]
        require(inertia(H12)==[sum(v>0 for v in modes),sum(v==0 for v in modes),sum(v<0 for v in modes)],"full mode inertia")
        require(all(not any(map(any,A)) for A in full_gradient(H,Wfull,mu,J)),"full stationarity")
        extra={"full_mode_stiffness":modes,"full_inertia":inertia(H12)}
    return report|extra|{"source":j,"source_floor":S,"adverse_weight":C,"adverse_vector":v,
                   "threshold_matrix":[[B]],"seam_integer":int(B>1),"critical":B==1,
                   "mode_stiffness":eigen,"threshold_holonomy":-1 if B>1 else 1}

def compile_field(plan):
    fields(plan,"schema cases")
    require(plan["schema"]==SCHEMA and type(plan["cases"]) is list and plan["cases"],"bad plan")
    cases={}
    for c in plan["cases"]:
        require(type(c) is dict,"bad case")
        k=c.get("kind")
        fields(c,{"field":"id kind statistics groups mu",
                  "branch":"id kind w1 w mu","information":"id kind statistics groups adverse",
                  "full":"id kind pairing mu","abelian":"id kind weight"}.get(k,""))
        key=name(c["id"]);require(key not in cases,"duplicate case")
        if k=="branch":
            for v in ("w1","w","mu"):require(number(c[v])>0,"nonpositive parameter")
        elif k=="full":
            require(m.positive_definite(matrix(c["pairing"],3,3)) and number(c["mu"])>0,"invalid pairing")
        elif k=="abelian":
            require(number(c["weight"])>0,"invalid pairing")
        else:
            stats=c["statistics"];require(type(stats) is list and 1<=len(stats)<=128,"bad statistics")
            stats=[vector(row,3 if k=="field" else 1) for row in stats]
            groups=c["groups"];require(type(groups) is list and len(groups)==len(stats) and all(type(g) is int for g in groups),"bad partition")
            total,kept,discarded=covariance(stats,groups)
            if k=="field":require(number(c["mu"])>0 and m.positive_definite(kept),"field pairing not positive")
            else:require(number(c["adverse"])>=0,"negative adverse coefficient")
        cases[key]=c
    return cases

def evaluate_field(c,obs):
    require(c["id"]==obs["id"],"wrong case")
    k=c["kind"]
    if k=="branch":
        fields(obs,"id z claimed_index")
        z=number(obs["z"]);r=branch(z,number(c["w1"]),number(c["w"]),number(c["mu"]))
        require(type(obs["claimed_index"]) is int and obs["claimed_index"] in (0,1),"bad claim")
        ok=r["seam_integer"]==obs["claimed_index"]
        r|={"decision":"PROVED" if ok else "MISMATCH","certified":ok}
    elif k=="full":
        fields(obs,"id connection source")
        require(type(obs["connection"]) is list and len(obs["connection"])==3 and type(obs["source"]) is list and len(obs["source"])==3,"bad connection")
        H=[matrix(A,2,2) for A in obs["connection"]];J=[matrix(A,2,2) for A in obs["source"]]
        W=matrix(c["pairing"],3,3);mu=number(c["mu"])
        grad=full_gradient(H,W,mu,J);ok=all(not any(map(any,A)) for A in grad)
        r={"curvature":full_curvature(H),"gradient":grad,"energy":full_energy(H,W,mu,J),
           "decision":"STATIONARY" if ok else "MISMATCH","certified":ok}
    elif k=="abelian":
        fields(obs,"id connection current")
        r=abelian_field(vector(obs["connection"],3),number(c["weight"]))
        ok=r["current"]==vector(obs["current"],3)
        r|={"decision":"COMPATIBLE" if ok else "MISMATCH","certified":ok}
    else:
        stats=[vector(row,3 if k=="field" else 1) for row in c["statistics"]]
        total,kept,discarded=covariance(stats,c["groups"])
        r={"full_information":total,"recognized_information":kept,"discarded_information":discarded}
        if k=="field":
            fields(obs,"id h source")
            d=differential(vector(obs["h"],3),kept,number(c["mu"]),vector(obs["source"],3))
            ok=not any(d["gradient"])
            r|=d|{"decision":"STATIONARY" if ok else "MISMATCH","certified":ok}
        else:
            fields(obs,"id")
            # Two-node scalar field: S=I+g dd^T, adverse c dd^T.
            d=[F(1),F(-1)];c0=number(c["adverse"])
            results=[]
            for g in (total[0][0],kept[0][0]):
                S=m.add(m.eye(2),m.scale(g,outer(d,d)))
                A=m.sub(S,m.scale(c0,outer(d,d)))
                B=c0*dot(d,mv(m.inv(S),d))
                require(inertia(A)[2]==int(B>1),"spectral index mismatch")
                results.append({"g":g,"threshold":B,"inertia":inertia(A),"seam_integer":int(B>1)})
            r|={"decision":"PROVED","certified":True,"full":results[0],"recognized":results[1]}
    return wire(r|{"kind":k})

# Full three-direction EMK connection, rather than only diagonal coordinates.
FRAME=((0,1,2,2),(1,2,0,-2),(2,0,1,2))

def bracket(A,B):
    return m.sub(m.mul(A,B),m.mul(B,A))

def full_curvature(H):
    return [m.sub(bracket(H[i],H[j]),m.scale(s,H[k])) for i,j,k,s in FRAME]

def curvature_derivative(H,P):
    return [m.sub(m.add(bracket(P[i],H[j]),bracket(H[i],P[j])),m.scale(s,P[k]))
            for i,j,k,s in FRAME]

def pairing(Fs,Ps,W):
    return sum(W[i][j]*sum(x*y for a,b in zip(Fs[i],Ps[j],strict=True)
                             for x,y in zip(a,b,strict=True))
               for i in range(3) for j in range(3))/2

def full_gradient(H,W,mu,J):
    """Derivative of 1/2 <F,F>_W + mu/2 <H,H> - <J,H>."""
    Fs=full_curvature(H)
    result=[]
    for i in range(3):
        M=m.zeros(2,2)
        for r in range(2):
            for c in range(2):
                P=[m.zeros(2,2) for _ in range(3)];P[i][r][c]=F(1)
                # <H,P> uses the same normalized Frobenius pairing.
                M[r][c]=2*(pairing(Fs,curvature_derivative(H,P),W)
                            +mu*pairing(H,P,m.eye(3))-pairing(J,P,m.eye(3)))
        result.append(M)
    return result

def full_energy(H,W,mu,J):
    Fs=full_curvature(H)
    return (pairing(Fs,Fs,W)+mu*pairing(H,H,m.eye(3)))/2-pairing(J,H,m.eye(3))

def abelian_field(A,g):
    """One oriented triangle: discrete Maxwell equation on a single face."""
    D=[[-1,1,0],[0,-1,1],[1,0,-1]]; C=[[1,1,1]]
    require(m.mul(C,D)==m.zeros(1,3),"boundary of boundary")
    f=mv(C,A)
    j=mv(m.tr(C),[g*f[0]])
    require(mv(m.tr(D),j)==[0,0,0],"current conservation")
    return {"curvature":f,"current":j,"divergence":mv(m.tr(D),j)}

def full_hessian(H,W,mu):
    """Coordinate Hessian of full curvature action, independent of affine source."""
    basis=[]
    for i in range(3):
        for r in range(2):
            for c in range(2):
                P=[m.zeros(2,2) for _ in range(3)];P[i][r][c]=F(1)
                basis.append(P)
    Fs=full_curvature(H)
    derivatives=[curvature_derivative(H,P) for P in basis]
    result=m.zeros(12,12)
    for i,P in enumerate(basis):
        for j,Q in enumerate(basis):
            second=[m.add(bracket(P[a],Q[b]),bracket(Q[a],P[b])) for a,b,_,_ in FRAME]
            result[i][j]=(pairing(derivatives[i],derivatives[j],W)+pairing(Fs,second,W)
                          +mu*pairing(P,Q,m.eye(3)))
    return result

def cut_projection(H):
    """Combined frame/cut involution. Its complement is retained explicitly."""
    signs=(-1,1,-1)
    plus=[];minus=[]
    for s,A in zip(signs,H,strict=True):
        transformed=m.scale(s,m.mul(K,A,K))
        plus.append(m.scale(F(1,2),m.add(A,transformed)))
        minus.append(m.scale(F(1,2),m.sub(A,transformed)))
    return plus,minus

def cut_curvature(H):
    plus,minus=cut_projection(H)
    signs=(-1,1,-1)
    observed=[m.scale(F(1,2),m.add(A,m.scale(signs[i]*signs[j],m.mul(K,A,K))))
              for A,(i,j,_,_) in zip(full_curvature(H),FRAME,strict=True)]
    visible=full_curvature(plus)
    residue=[bracket(minus[i],minus[j]) for i,j,_,_ in FRAME]
    require(observed==[m.add(a,b) for a,b in zip(visible,residue,strict=True)],"cut curvature identity")
    return observed,visible,residue
