"""C-IEL monetary admission: bounded registered observer profile, not a market oracle."""
import copy, json
from fractions import Fraction as F
from pathlib import Path
from covariant.application_gate import evaluate, SCHEMA, digest, parse
from covariant.adaptive_evidence import minimum_plan
from covariant.return_memory import return_defect
from covariant.exact import sub
from covariant.model import wire, require
from iel1_core import State, Transition, apply, commit_entry

ROWS=[[1,1],[1,0],[0,1]]
TARGET=[1,-1]
FIELDS=set("mask readings errors routeA routeB returnMap tower0 tower1 phase0 phase1 winding0 winding1 source calibration".split())
def intvec(x,n,lo,hi):
    require(type(x) is list and len(x)==n and all(type(v) is int and lo<=v<=hi for v in x),"invalid bounded integer vector")
    return x
def b32(x):
    require(type(x) is str and len(x)==66 and x.startswith("0x") and all(c in "0123456789abcdef" for c in x[2:]) and int(x,16)!=0,"missing provenance")
def matrix(v):return [v[:2],v[2:]]
def evaluate_packet(z):
    require(type(z) is dict and set(z)==FIELDS,"wrong packet fields")
    b32(z["source"]);b32(z["calibration"])
    mask=z["mask"];require(type(mask) is int and 0<=mask<=7,"mask")
    y=intvec(z["readings"],3,0,20000);e=intvec(z["errors"],3,0,10000)
    for i in range(3):
        require((mask&(1<<i) and y[i]<=(20000 if i==0 else 10000)) or (not mask&(1<<i) and y[i]==e[i]==0),"observation bound or unused")
    rows=[ROWS[i] for i in range(3) if mask&(1<<i)]
    bank=[ROWS[i] for i in range(3) if not mask&(1<<i)]
    selected,defect,witness,_=minimum_plan(rows,[TARGET],bank)
    require(defect==0 and selected==[],"blind target; acquire missing observations")
    require(mask in (3,5,6,7),"blind target")
    s,a,b=y
    if mask==3:b=s-a
    elif mask==5:a=s-b
    elif mask==6:s=a+b
    require(0<=a<=10000 and 0<=b<=10000 and s==a+b,"evidence conflict")
    p=a-b
    registry={"schema":SCHEMA,"cases":[{"id":"eql-pressure","question":"Normalized net monetary pressure","unit":"basis points","source":z["source"],"rows":rows,"readings":[y[i] for i in range(3) if mask&(1<<i)],"target":TARGET}]}
    typed=evaluate(registry,{"claim_id":"eql-pressure","value":p})
    require(typed["record"]["tau"]["payload"]["decision"]=="RELEASE_TYPED_VALUE","C-IEL nonadmission")
    radii=[r for m,r in [(3,e[0]+2*e[1]),(5,e[0]+2*e[2]),(6,e[1]+e[2])] if mask&m==m]
    radius=min(radii);lo=max(-10000,p-radius);hi=min(10000,p+radius)
    A=matrix(intvec(z["routeA"],4,-1000000,1000000));B=matrix(intvec(z["routeB"],4,-1000000,1000000))
    require(A[0][0]*A[1][1]-A[0][1]*A[1][0]!=0 and not any(map(any,sub(A,B))),"EMK route defect")
    T=matrix(intvec(z["returnMap"],4,-1000000,1000000))
    ret=return_defect(T,[[1],[0]],[[T[0][0]]]);require(ret["first_matches"] and ret["second_matches"] and ret["intertwines"],"hidden return defect")
    a0=intvec(z["tower0"],4,1,1000000);a1=intvec(z["tower1"],4,1,1000000)
    for A in (a0,a1):
        require(all(F(A[n+1],(2*n+1)*A[n])==F(A[1],A[0]) for n in (1,2)),"Lambda prefix raw ratios")
    R=[F(b,a) for a,b in zip(a0,a1)]
    require(R[1]==R[0]**3 and all(R[n+1]*R[0]==R[n]*R[1] for n in (1,2)),"Lambda prefix normalized ratios")
    require(type(z["phase0"]) is int and type(z["phase1"]) is int and 0<=z["phase0"]<1000000 and z["phase0"]==z["phase1"],"phase changed")
    require(type(z["winding0"]) is int and type(z["winding1"]) is int and -(2**31)<=z["winding0"]<2**31 and z["winding0"]==z["winding1"],"winding changed")
    direction="EXPAND" if lo>25 else "CONTRACT" if hi< -25 else "HOLD"
    payload={"type":"ciel-eql-monetary/1","packet_sha256":digest(z),"typed_head":typed["head"],"pressure":p,"interval":[lo,hi],"direction":direction,"rank_defect":defect,"return":wire(ret),"tower":"PREFIX_ONLY","radii":radii}
    tau=Transition(payload,1);state=apply(State(42,0,0),tau);entry=commit_entry(1,"0"*64,state,tau)
    return {**payload,"certificate_head":entry.commit_hash}
def template():
    return {"mask":7,"readings":[10000,5200,4800],"errors":[10,10,10],"routeA":[1,0,0,1],"routeB":[1,0,0,1],"returnMap":[2,0,0,3],"tower0":[1,1,3,15],"tower1":[2,8,96,1920],"phase0":250000,"phase1":250000,"winding0":0,"winding1":0,"source":"0x"+"11"*32,"calibration":"0x"+"22"*32}
def cases():
    result=[]
    def add(name,changes):
        p=template();p.update(changes)
        try:c=evaluate_packet(p);result.append({"id":name,"packet":p,"admitted":True,"interval":c["interval"],"direction":c["direction"],"certificate":c})
        except ValueError as error:result.append({"id":name,"packet":p,"admitted":False,"reason":str(error)})
    add("robust-expand",{})
    add("robust-contract",{"readings":[10000,4800,5200]})
    add("ambiguous-hold",{"readings":[10000,5020,4980]})
    add("touch-deadband",{"readings":[10000,5020,4980],"errors":[15,7,8]})
    add("sum-demand",{"mask":3,"readings":[10000,5200,0],"errors":[10,10,0]})
    add("sum-reference",{"mask":5,"readings":[10000,0,4800],"errors":[10,0,10]})
    add("two-direct",{"mask":6,"readings":[0,5200,4800],"errors":[0,10,10]})
    add("blind",{"mask":1,"readings":[10000,0,0],"errors":[10,0,0]})
    add("conflict",{"readings":[9999,5200,4800]})
    add("hidden-route",{"routeB":[1,0,1,1]})
    add("singular-route",{"routeA":[0,0,0,1],"routeB":[0,0,0,1]})
    add("hidden-return",{"returnMap":[2,1,1,3]})
    add("non-symmetric-return",{"returnMap":[2,1,0,3]})
    add("tower-prefix-defect",{"tower1":[2,8,96,1919]})
    add("tower-weak-only",{"tower1":[2,2,6,30]})
    add("tower-zero",{"tower0":[1,0,0,0]})
    add("winding-blind",{"winding1":1})
    add("phase-shift",{"phase1":250001})
    add("absent-source",{"source":"0x"+"00"*32})
    return result
def certificate():
    cs=cases(); counts={"cases":len(cs),"admitted":sum(c["admitted"] for c in cs),"rejected":sum(not c["admitted"] for c in cs)}
    # Independent exhaustive finite model check: all compatible grid points
    # satisfy each admitted interval; test both orientations and observations masks.
    count=0
    for mask in (3,5,6,7):
        for a in range(0,7):
            for b in range(0,7):
                y=[a+b,a,b]; y=[v if mask&(1<<i) else 0 for i,v in enumerate(y)]
                e=[2 if mask&(1<<i) else 0 for i in range(3)]
                z=template();z.update(mask=mask,readings=y,errors=e)
                lo,hi=evaluate_packet(z)["interval"]
                for A in range(0,10):
                    for B in range(0,10):
                        actual=[A+B,A,B]
                        if all(abs(actual[i]-y[i])<=e[i] for i in range(3) if mask&(1<<i)):
                            require(lo<=A-B<=hi,"interval missed compatible point");count+=1
    counts["compatible_grid_points"]=count
    return {"scope":"finite synthetic normalized observations; no market or field validation","counts":counts,"cases":cs}
if __name__=="__main__": print(json.dumps(certificate(),sort_keys=True,indent=2))
