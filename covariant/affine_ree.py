"""Offline source-chart transport of existing IEL evidence; no release authority."""
from fractions import Fraction as F
from pathlib import Path
from .application_gate import ROOT, read, compile_registry, evaluate, digest, scalar
from .exact import inv, mul, eye, solve, col, flat
from .model import decide, require
from .adaptive_evidence import minimum_plan, exhaustive_plan
import json

def chart(n):
    # invertible upper triangular, signed scales and translation.
    H=eye(n+1)
    for i in range(n):
        H[i][i]=F((-1)**i*(i+2))
        H[i][-1]=F(i+3,7)
        if i+1<n: H[i][i+1]=F(1,3)
    return H

def build():
    reg=read(ROOT/"registry.json")
    requests=read(ROOT/"requests.json")
    cases=compile_registry(reg)
    records=[]
    for req in requests:
        _,a,y,t=cases[req["claim_id"]]
        n=len(t)
        H=chart(n); K=inv(H)
        const=[F(0)]*n+[F(1)]
        m=[r+[F(0)] for r in a]+[const]
        readings=y+[F(1)]
        residual=[t+[-scalar(req["value"])]]
        mt=mul(m,K); rt=mul(residual,K)
        base=evaluate(reg,req)["record"]["tau"]["payload"]
        x,w=solve(mt,readings)
        if x is None:
            decision="RECHECK_SOURCE"
            require(not any(mul([w],mt)[0]) and sum(a*b for a,b in zip(w,readings)), "conflict witness")
        else:
            report=decide(mt,readings,rt)
            decision={"FORCED":"RELEASE_TYPED_VALUE","INCOMPATIBLE":"REJECT_VALUE","UNDETERMINED":"REQUEST_EVIDENCE"}[report["verdict"]]
        require(decision==base["decision"],"decision changed under invertible transport")
        targets=[t+[F(0)]]
        bank=[r+[F(0)] for r in eye(n)]
        orig,d,_,calls=minimum_plan(m,targets,bank)
        trans,dt,_,ct=minimum_plan(mt,mul(targets,K),mul(bank,K))
        ref,rc=exhaustive_plan(mt,mul(targets,K),mul(bank,K))
        require(orig==trans==ref and d==dt,"plan changed")
        records.append({"case":req["claim_id"],"decision":decision,"selected_indices":trans,
                        "rank_deficit":d,"original_reductions":calls,"transported_reductions":ct,
                        "matched_exhaustive_rank_calls":rc})
    try: inv([[F(0),F(0)],[F(0),F(1)]])
    except ValueError: pass
    else: raise ValueError("singular accepted")
    # Change coordinates without transporting the signed target: the same source can be misread.
    H=[[F(-2),F(0)],[F(0),F(1)]]
    m=[[F(1),F(0)],[F(0),F(1)]]
    mt=mul(m,inv(H)); readings=[F(3),F(1)]; r=[[F(1),F(-3)]]
    require(decide(mt,readings,mul(r,inv(H)))["verdict"]=="FORCED","valid transport")
    require(decide(mt,readings,r)["verdict"]=="INCOMPATIBLE","stale target control")
    return {"schema":"iel-affine-ree/1","registry_sha256":digest(reg),"requests_sha256":digest(requests),
            "records":records,"negative_controls":2,"release_authorized":False,
            "ree":{"adaptive_reductions":sum(r["transported_reductions"] for r in records),
                   "matched_exhaustive_rank_calls":sum(r["matched_exhaustive_rank_calls"] for r in records),
                   "physical_joules_measured":False}}

if __name__=="__main__":
    import sys
    p=Path(__file__).with_name("AFFINE_REE_CERTIFICATE.json")
    out=json.dumps(build(),sort_keys=True,indent=2)+"\n"
    if "--write" in sys.argv:p.write_text(out)
    else: require(p.read_text()==out,"certificate mismatch");print(out)
