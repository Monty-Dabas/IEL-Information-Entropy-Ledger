"""Append-only evidence checkpoint with independently anchored prefix state."""
import json
from hashlib import sha256
from codec import encode,decode,require,MAX

CATEGORIES=("acquire","zero","blind")
DOMAIN=b"IEL-evidence-checkpoint-v1\0"
ZERO="00"*32

def canonical(record):
    return json.dumps(record,sort_keys=True,separators=(",",":"),ensure_ascii=True,allow_nan=False).encode("ascii")

def category(record):
    value=record["minimum"]
    require(value is None or type(value) is list,"invalid evidence minimum")
    return 2 if value is None else 1 if not value else 0

def commitment(state):
    return sha256(DOMAIN+b"checkpoint\0"+canonical(state)).hexdigest()

def initial():
    return {"sequence":0,"relative_counts":encode((0,0,0),0).hex(),"head":ZERO}

def advance(state,record,expected_checkpoint):
    require(commitment(state)==expected_checkpoint,"untrusted prefix checkpoint")
    n=state["sequence"]
    require(type(n) is int and 0<=n<MAX,"invalid sequence")
    counts=list(decode(bytes.fromhex(state["relative_counts"]),n,len(CATEGORIES)))
    cat=category(record)
    counts[cat]+=1
    h=bytes.fromhex(state["head"])
    require(len(h)==32,"invalid head")
    digest=sha256(DOMAIN+b"event\0"+(n+1).to_bytes(8,"big")+h+sha256(canonical(record)).digest()).hexdigest()
    return {"sequence":n+1,"relative_counts":encode(counts,n+1).hex(),"head":digest}
