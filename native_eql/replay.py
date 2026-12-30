"""Independent IEL-native settlement receipt replay; no network or private keys."""
import hashlib, json, math, re, sys
from iel1_core import State, Transition, apply, admissible, commit_entry

MAX=2**256-1
DOMAIN=hashlib.sha256(b"IEL-EQL-SETTLEMENT-v1").digest()
ZERO="0x"+"00"*32
def check(condition, message):
    if not condition: raise ValueError(message)
def uint(x):
    check(type(x) is str and re.fullmatch(r'0|[1-9][0-9]{0,77}',x), "noncanonical integer")
    v=int(x); check(v<=MAX,"uint256 overflow"); return v
def hexbytes(x,n):
    check(type(x) is str and re.fullmatch(r'0x[0-9a-f]{'+str(n*2)+r'}',x), "invalid hex")
    return bytes.fromhex(x[2:])
def addr(x):
    b=hexbytes(x,20); check(any(b),"zero address"); return b
def word(v): return v.to_bytes(32,"big")
def aw(x): return b'\x00'*12+addr(x)
def replay(snapshot):
    chain=snapshot["chainId"]; check(type(chain) is int and chain in (31337,11155111),"not test chain")
    check(snapshot["mode"]==("local-hardhat-synthetic" if chain==31337 else "sepolia-finalized-rpc-snapshot"),"mode/chain mismatch")
    settlement=snapshot["settlement"]; addr(settlement);addr(snapshot["asset"])
    balances={}; nonces={}; head=ZERO; claims=0; state=State(1,0,0); iel_head="0"*64
    certs=[];seen=set()
    for index,r in enumerate(snapshot["records"],1):
        a,b=r["actor"],r["recipient"];addr(a);addr(b);kind=r["kind"];check(type(kind) is int and kind in (1,2,3),"kind")
        amt=uint(r["amount"]);nonce=uint(r["nonce"]); evidence=hexbytes(r["evidence"],32); tx=hexbytes(r["tx"],32); block=uint(r["block"]); log_index=uint(r["logIndex"])
        check((tx,log_index) not in seen,"duplicate receipt log");seen.add((tx,log_index))
        check(amt>0 and any(evidence) and uint(r["index"])==index and r["previous"]==head,"invalid receipt order or evidence")
        check(nonce==nonces.get(a,0),"stale nonce");nonces[a]=nonce+1
        if kind==1:
            check(a==b,"wrong deposit recipient");balances[a]=balances.get(a,0)+amt;claims+=amt
        elif kind==2:
            check(a!=b and b!=settlement and balances.get(a,0)>=amt,"invalid native spend")
            balances[a]-=amt;balances[b]=balances.get(b,0)+amt
        else:
            check(a==b and balances.get(a,0)>=amt,"invalid withdrawal");balances[a]-=amt;claims-=amt
        check(claims==sum(balances.values()) and claims==uint(r["claims"]),"claim conservation")
        tau=Transition(payload={"type":"iel_eql_settlement","chain":chain,"settlement":settlement,"receipt":r},effect_units=amt)
        nxt=apply(state,tau);check(admissible(state,nxt) and nxt.E==uint(r["entropy"]),"IEL entropy or sequence mismatch")
        material=b''.join((DOMAIN,word(chain),aw(settlement),word(index),hexbytes(head,32),word(kind),aw(a),aw(b),word(amt),word(nonce),evidence,word(claims),word(nxt.E)))
        head="0x"+hashlib.sha256(material).hexdigest()
        check(head==r["head"],"receipt hash mismatch")
        entry=commit_entry(index,iel_head,nxt,tau);iel_head=entry.commit_hash;state=nxt
        certs.append({"index":index,"settlement_head":head,"iel_commit":iel_head})
    cp=snapshot["checkpoint"]
    check(cp["head"]==head and uint(cp["sequence"])==state.theta and uint(cp["claims"])==claims,"checkpoint mismatch")
    check(uint(cp["vaultBalance"])>=claims,"underbacked checkpoint")
    return {"mode":snapshot["mode"],"chainId":chain,"settlement":settlement,"asset":snapshot["asset"],"balances":{a:str(v) for a,v in sorted(balances.items())},"claims":str(claims),"state":state.to_dict(),"head":head,"iel_head":iel_head,"certificates":certs,"checkpoint_authenticated":False}
if __name__=="__main__":
    print(json.dumps(replay(json.load(open(sys.argv[1],encoding="utf8"))),sort_keys=True,indent=2))
