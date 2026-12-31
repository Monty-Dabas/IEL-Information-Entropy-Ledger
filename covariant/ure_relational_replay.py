"""Guarded future-recognition of IEL causal supports; preserves ordered receipt hashes separately."""
from applications.recognition_unified.typed import compile_guarded,guarded_step
from covariant.causal_receipt import example,compile_relation,evaluate
from itertools import permutations
from functools import lru_cache

def check(b):
    if not b:raise RuntimeError("causal guarded replay mismatch")
def run():
    a,p=example();rules=compile_relation(a,p);events=sorted(rules)
    labels={e:f"{e[0]}:{e[1]}" for e in events}
    ids={e:1<<i for i,e in enumerate(events)};full=(1<<len(events))-1
    supports={e:[sum(ids[v] for v in s) for s in rules[e]] for e in events}
    def enabled(mask,e):return not mask&ids[e] and any(mask&v==v for v in supports[e])
    states={0};todo=[0];actions={l:{} for l in labels.values()}
    while todo:
        mask=todo.pop()
        for e in events:
            if enabled(mask,e):
                new=mask|ids[e];actions[labels[e]][str(mask)]=str(new)
                if new not in states:states.add(new);todo.append(new)
    outputs={str(s):"complete" if s==full else "incomplete" for s in states}
    q=compile_guarded(outputs,actions);checks=0
    for s in states:
        for e in events:
            if enabled(s,e):
                check(guarded_step(q,q["class"][str(s)],labels[e])==q["class"][str(s|ids[e])])
            else:
                try:guarded_step(q,q["class"][str(s)],labels[e])
                except ValueError:pass
                else:raise RuntimeError("illegal transition accepted")
            checks+=1
    @lru_cache(None)
    def count(s):
        if q["outputs"][s]=="complete":return 1
        return sum(count(f[s]) for f in q["actions"].values() if s in f)
    # independent direct set-based exhaustive order oracle (9!).
    brute=0;examples=[]
    for w in permutations(events):
        seen=set()
        for e in w:
            if not any(h<=seen for h in rules[e]):break
            seen.add(e)
        else:
            brute+=1
            if len(examples)<2:examples.append(w)
    check(count(q["class"]["0"])==brute==38304)
    cert=[evaluate(a,p,[list(e) for e in w]) for w in examples]
    check(all(c["record"]["tau"]["payload"]["decision"]=="COMPLETE_LOGICAL_PROOF" for c in cert))
    check(cert[0]["head"]!=cert[1]["head"] and cert[0]["record"]["state_after"]==cert[1]["record"]["state_after"])
    return {"events":len(events),"reachable_states":len(states),"guarded_classes":len(q["outputs"]),"matched_transition_checks":checks,"complete_orders":brute,"permutation_oracle":362880,"distinct_receipt_heads_retained":True,"network_transport_implemented":False}
