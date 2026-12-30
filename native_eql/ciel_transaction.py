"""Independent C-IEL v2 receipt replay and exact pre/post money recognition."""
import hashlib,json,sys
from covariant.model import decide,wire,require
from iel1_core import State,Transition,apply,commit_entry
from native_eql.replay import uint,hexbytes,addr,word,aw,ZERO

DOMAIN=hashlib.sha256(b"IEL-EQL-CIEL-SETTLEMENT-v2").digest()
def H(words):return "0x"+hashlib.sha256(b"".join(words)).hexdigest()
def replay(s):
    chain=s["chainId"];require(chain in (31337,11155111) and s["mode"]==("local-hardhat-ciel-synthetic" if chain==31337 else "sepolia-finalized-ciel-snapshot"),"wrong mode")
    v=s["settlement"];addr(v);addr(s["asset"]);balance={};nonces={};head=ZERO;claims=0;state=State(1,0,0);iel="0"*64;seen=set();certs=[]
    for i,r in enumerate(s["records"],1):
        a,b=r["actor"],r["recipient"];addr(a);addr(b);k=r["kind"];x=uint(r["amount"]);nonce=uint(r["nonce"]);tx=hexbytes(r["tx"],32);lg=uint(r["logIndex"]);uint(r["block"])
        require(type(k) is int and k in (1,2,3) and x>0 and nonce==nonces.get(a,0) and uint(r["index"])==i and r["previous"]==head and (tx,lg) not in seen,"invalid order or nonce")
        seen.add((tx,lg));nonces[a]=nonce+1
        evidence=hexbytes(r["evidence"],32);require(any(evidence),"missing evidence")
        a0,b0=balance.get(a,0),balance.get(b,0)
        if k==1:
            require(a==b and "ciel" not in r,"wrong deposit");balance[a]=a0+x;claims+=x
        elif k==2:
            require(a!=b and b!=v and a0>=x,"invalid spend")
            c=r["ciel"];source=hexbytes(c["sourceEvidence"],32)
            require(any(source) and uint(c["senderBefore"])==a0 and uint(c["recipientBefore"])==b0 and c["priorHead"]==head,"stale recognition cut")
            expected=H([DOMAIN,word(chain),aw(v),aw(a),aw(b),word(x),word(nonce),word(a0),word(b0),hexbytes(head,32),source])
            require(expected==c["certificate"]==r["evidence"],"transfer certificate mismatch")
            # Coordinates (pre sender, pre recipient, amount, post sender, post recipient).
            # Exact observed pre-state and amount + conservation relations determine post-state.
            M=[[1,0,0,0,0],[0,1,0,0,0],[0,0,1,0,0],[1,0,-1,-1,0],[0,1,1,0,-1]]
            y=[a0,b0,x,0,0]
            # covariant decide checks homogeneous residual with affine constant coordinate.
            Ma=[row+[0] for row in M]+[[0,0,0,0,0,1]]
            y=y+[1]; targets=[[0,0,0,1,0,-(a0-x)],[0,0,0,0,1,-(b0+x)]]
            result=decide(Ma,y,targets);require(result["verdict"]=="FORCED","poststate not forced")
            certs.append({"index":i,"typed_verdict":result["verdict"],"onchain_certificate":expected,"sender_after":str(a0-x),"recipient_after":str(b0+x)})
            balance[a]=a0-x;balance[b]=b0+x
        else:
            require(a==b and a0>=x and "ciel" not in r,"invalid withdrawal");balance[a]=a0-x;claims-=x
        require(claims==uint(r["claims"])==sum(balance.values()),"claim conservation")
        tau=Transition({"type":"iel-eql-ciel-v2","receipt":r},x);state=apply(state,tau)
        require(state.E==uint(r["entropy"]),"entropy mismatch")
        head=H([DOMAIN,word(chain),aw(v),word(i),hexbytes(head,32),word(k),aw(a),aw(b),word(x),word(nonce),evidence,word(claims),word(state.E)])
        require(head==r["head"],"receipt head mismatch")
        iel=commit_entry(i,iel,state,tau).commit_hash
    cp=s["checkpoint"];require(cp["head"]==head and uint(cp["claims"])==claims and uint(cp["sequence"])==state.theta and uint(cp["vaultBalance"])>=claims,"checkpoint mismatch")
    return {"mode":s["mode"],"chainId":chain,"claims":str(claims),"balances":{a:str(b) for a,b in sorted(balance.items())},"head":head,"iel_head":iel,"state":state.to_dict(),"certificates":certs,"checkpoint_authenticated":False}
if __name__=="__main__":print(json.dumps(replay(json.load(open(sys.argv[1],encoding="utf8"))),sort_keys=True,indent=2))
