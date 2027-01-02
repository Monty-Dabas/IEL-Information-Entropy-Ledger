"""IEL commitment of knowledge links; not a proof of semantic relevance."""
import re
from iel1_core import State, Transition, apply, admissible, commit_entry, canonical_json

SCHEMA="iel-knowledge-link/1"
FIELDS={"index_sha256","observation_sha256","receipt_sha256","origin","event"}

def evaluate(events):
    if type(events) is not list or len(events)>4096:
        raise ValueError("invalid event list")
    state=State(42,0,0)
    head="0"*64
    records=[]
    seen={}
    for ev in events:
        if type(ev) is not dict or set(ev)!=FIELDS:
            raise ValueError("invalid evidence fields")
        if any(type(ev[k]) is not str or not re.fullmatch(r"[0-9a-f]{64}",ev[k])
               for k in ("index_sha256","observation_sha256","receipt_sha256")):
            raise ValueError("invalid digest")
        if any(type(ev[k]) is not str or not 1<=len(ev[k])<=256 for k in ("origin","event")):
            raise ValueError("invalid identity")
        key=(ev["origin"],ev["event"])
        if key in seen:
            if seen[key]!=ev:
                raise ValueError("conflicting evidence")
            continue
        seen[key]=dict(ev)
        tau=Transition({"type":SCHEMA,"evidence":dict(ev)},1)
        nxt=apply(state,tau)
        if not admissible(state,nxt):
            raise ArithmeticError("IEL invariant violation")
        entry=commit_entry(len(records)+1,head,nxt,tau)
        records.append({"tau":tau.to_dict(),"state_after":nxt.to_dict(),"entry":entry.to_dict()})
        state,head=nxt,entry.commit_hash
    return {"schema":SCHEMA,"records":records,"head":head}

def replay(certificate,expected_head):
    events=[r["tau"]["payload"]["evidence"] for r in certificate["records"]]
    actual=evaluate(events)
    if canonical_json(actual)!=canonical_json(certificate) or actual["head"]!=expected_head:
        raise ValueError("receipt or retained head mismatch")
    return actual
