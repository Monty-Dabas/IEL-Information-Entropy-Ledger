"""Secondary typed arithmetic diagnostic; callers MUST retain existing receipt verifier.
Not a validator of signatures, receipt heads, finality, consensus or authorization."""
from applications.recognition_unified.typed import compile_graph,encode_node,step_node,read_node

def graph():
    I7=[[int(i==j) for i in range(7)] for j in range(7)]
    # pre: actor, recipient, amount, nonce, claims, constant, unused diagnostic coordinate.
    # post: actor, recipient, next nonce, claims, constant.
    edges={}
    for kind,delta in ((1,1),(3,-1)):
        edges[str(kind)]=("pre","post",[(1,0,delta,0,0,0,0),(1,0,delta,0,0,0,0),(0,0,0,1,0,1,0),(0,0,delta,0,1,0,0),(0,0,0,0,0,1,0)])
    edges["2"]=("pre","post",[(1,0,-1,0,0,0,0),(0,1,1,0,0,0,0),(0,0,0,1,0,1,0),(0,0,0,0,1,0,0),(0,0,0,0,0,1,0)])
    return compile_graph({"pre":7,"post":5},{"pre":I7[:6],"post":[[int(i==j) for i in range(5)] for j in range(5)]},edges)

def audit_arithmetic(records):
    """Only for already receipt-validated records. No authorization bit ever set."""
    g=graph();balances={};nonces={};claims=0;checks=0
    for r in records:
        actor,recipient=r["actor"].lower(),r["recipient"].lower()
        k=r["kind"];x=int(r["amount"]);nonce=int(r["nonce"])
        a,b=balances.get(actor,0),balances.get(recipient,0)
        if type(k) is not int or k not in (1,2,3) or x<=0 or nonce!=nonces.get(actor,0) or (k==2)==(actor==recipient) or (k in (2,3) and a<x):raise ValueError("typed arithmetic precondition")
        s=encode_node(g,"pre",(a,b,x,nonce,claims,1,0))
        if k==1:expected=(a+x,a+x,nonce+1,claims+x,1)
        elif k==2:expected=(a-x,b+x,nonce+1,claims,1)
        else:expected=(a-x,a-x,nonce+1,claims-x,1)
        actual=read_node(g,step_node(g,s,str(k)))
        if actual!=expected:raise ValueError("typed arithmetic mismatch")
        aa,bb,nn,claims,c=expected
        balances[actor]=aa;balances[recipient]=bb;nonces[actor]=nn
        if claims!=int(r["claims"]) or sum(balances.values())!=claims:raise ValueError("typed claim mismatch")
        checks+=5
    return {"balances":{k:str(v) for k,v in sorted(balances.items())},"nonces":{k:str(v) for k,v in sorted(nonces.items())},"claims":str(claims),"scalar_comparisons":checks,"pre_rank":len(g["basis"]["pre"]),"authorization":False}
