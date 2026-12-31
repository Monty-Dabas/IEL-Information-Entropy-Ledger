"""Exact prefix/suffix replay over existing frozen adaptive evidence."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import json,copy
from streaming_checkpoint import initial,advance,commitment,canonical,category,DOMAIN
from codec import decode,require
HERE=Path(__file__).resolve().parent
SOURCE=HERE.parents[1]/"covariant/examples/applications/adaptive_certificate.json"

def run(records):
    state=initial()
    for r in records:state=advance(state,r,commitment(state))
    return state

def build():
    raw=SOURCE.read_bytes()
    prior=json.loads((HERE/"CERTIFICATE.json").read_text())
    require(sha256(raw).hexdigest()==prior["source_sha256"],"frozen source mismatch")
    records=json.loads(raw)["records"]
    whole=run(records)
    # Independent batch count and sequential reference digest.
    counts=Counter(category(r) for r in records)
    require(decode(bytes.fromhex(whole["relative_counts"]),len(records),3)==tuple(counts[i] for i in range(3)),"count mismatch")
    h=bytes(32)
    for i,r in enumerate(records,1):
        h=sha256(DOMAIN+b"event\0"+i.to_bytes(8,"big")+h+sha256(canonical(r)).digest()).digest()
    require(h.hex()==whole["head"],"head mismatch")
    comparisons=0
    for split in range(len(records)+1):
        prefix=run(records[:split]);anchor=commitment(prefix)
        for r in records[split:]:
            prefix=advance(prefix,r,anchor);anchor=commitment(prefix)
        require(prefix==whole,"prefix/suffix reconstruction")
        comparisons+=1
    rev=run(list(reversed(records)))
    require(rev["relative_counts"]==whole["relative_counts"] and rev["head"]!=whole["head"],"chronology alias")
    state=run(records[:1]);old=commitment(state)
    changed=copy.deepcopy(state);changed["head"]="11"*32
    try:advance(changed,records[1],old)
    except ValueError:pass
    else:raise ValueError("tamper accepted")
    require(run(records[:-1])!=whole,"truncation indistinguishable")
    return {"schema":"iel-streaming-evidence/1","source_sha256":prior["source_sha256"],
            "records":len(records),"matched_splits":comparisons,"negative_controls":3,
            "checkpoint":whole,"checkpoint_sha256":commitment(whole),"authorization":False}
if __name__=="__main__":print(json.dumps(build(),sort_keys=True,indent=2))
