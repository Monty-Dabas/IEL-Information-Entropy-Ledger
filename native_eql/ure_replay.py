from pathlib import Path
from hashlib import sha256
import json,sys,copy
from native_eql.ciel_transaction import replay
from native_eql.ure_typed_audit import audit_arithmetic
from covariant.ure_relational_replay import run as causal
ROOT=Path(__file__).parent
def check(b):
    if not b:raise RuntimeError("IEL URE replay mismatch")
def run():
    raw=(ROOT/"ciel_tx_fixture.json").read_bytes();s=json.loads(raw)
    old=replay(s);got=audit_arithmetic(s["records"])
    check(got["balances"]==old["balances"] and got["claims"]==old["claims"] and not got["authorization"])
    # Old replay is still mandatory: stale hash, nonce, and prebalance must refuse.
    bad=0
    for f in [lambda t:t["records"][1].update(nonce="0"),lambda t:t["records"][1]["ciel"].update(senderBefore="0"),lambda t:t["records"][1].update(previous="0x"+"ff"*32)]:
        z=copy.deepcopy(s);f(z)
        try:replay(z)
        except (ValueError,KeyError):bad+=1
        else:raise RuntimeError("receipt corruption accepted")
    return {"schema":"iel-ure-typed/1","fixture_sha256":sha256(raw).hexdigest(),"typed_arithmetic":got,"legacy_receipt_refusals":bad,"causal_guarded":causal(),"live_finality_verified":False,"authorization":False}
if __name__=="__main__":
    raw=json.dumps(run(),sort_keys=True,indent=2)+"\n"
    if "--verify" in sys.argv:check(raw==(ROOT/"URE_TYPED_CERTIFICATE.json").read_text())
    print(raw,end="")
