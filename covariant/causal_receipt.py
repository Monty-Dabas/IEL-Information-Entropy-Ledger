"""Exact OCT/SRC causal recognition receipt; logical order, not physical time."""
from hashlib import sha256
from itertools import combinations
import json
from iel1_core import State, Transition, apply, commit_entry, canonical_json

SCHEMA = "iel-recognition-causal/1"

def digest(x):
    return sha256(canonical_json(x).encode()).hexdigest()

def partitions(items):
    if not items:
        yield ()
        return
    x, *rest = items
    for p in partitions(rest):
        yield ((x,),) + p
        for i, cell in enumerate(p):
            yield p[:i] + ((x,) + cell,) + p[i+1:]

def distinctions(p):
    return frozenset((i,j) for a,b in combinations(p,2) for u in a for v in b
                     for i,j in [(min(u,v),max(u,v))])

def refine(a,p):
    result = []
    for cell in p:
        groups = {}
        for v in cell:
            profile = tuple(sum(a[v][u] for u in b) for b in p)
            groups.setdefault(profile, []).append(v)
        result.extend(tuple(g) for g in groups.values())
    return tuple(result)

def compile_relation(a, origin):
    """Enumerate genuine intermediate cuts, not arbitrary proof prefixes."""
    if type(a) is not list or not 1 <= len(a) <= 6:
        raise ValueError("expected 1..6 roles")
    n = len(a)
    if any(type(r) is not list or len(r) != n or
           any(type(v) is not int or abs(v)>10**6 for v in r) for r in a):
        raise ValueError("bounded integer relation required")
    if (type(origin) is not list or not origin or
        any(type(c) is not list or not c or any(type(v) is not int for v in c) for c in origin)
        or sorted(v for c in origin for v in c) != list(range(n))):
        raise ValueError("invalid origin partition")
    p = tuple(tuple(c) for c in origin)
    initial = distinctions(p)
    while True:
        nxt = refine(a,p)
        if distinctions(nxt) == distinctions(p):
            break
        p = nxt
    terminal = distinctions(p)
    events = terminal-initial
    candidates = {e:set() for e in events}
    for q in partitions(list(range(n))):
        d = distinctions(q)
        if initial <= d <= terminal:
            for e in distinctions(refine(a,q))-d:
                candidates[e].add(d-initial)
    # The supports are alternative conjunctions; replacing them by their intersection loses evidence.
    return {e: tuple(sorted((h for h in hs if not any(k<h for k in hs)),
                             key=lambda h:(len(h), sorted(h)))) for e,hs in sorted(candidates.items())}

def event(x):
    if type(x) is not list or len(x)!=2 or any(type(v) is not int for v in x) or not x[0]<x[1]:
        raise ValueError("event must be a canonical role pair")
    return tuple(x)

def evaluate(relation, origin, sequence):
    rules = compile_relation(relation, origin)
    if type(sequence) is not list or len(sequence)>16:
        raise ValueError("invalid proof sequence")
    seen = set()
    statuses = []
    for raw in sequence:
        e = event(raw)
        if e not in rules:
            statuses.append("OUTSIDE_CONTRACT")
        elif e in seen:
            statuses.append("DUPLICATE")
        elif not any(h <= seen for h in rules[e]):
            statuses.append("MISSING_SUPPORT")
        else:
            statuses.append("SUPPORTED")
            seen.add(e)
    decision = ("REJECT_HISTORY" if any(s!="SUPPORTED" for s in statuses)
                else "COMPLETE_LOGICAL_PROOF" if seen == set(rules) else "INCOMPLETE_PROOF")
    contract = {"schema": SCHEMA, "relation": relation, "origin": origin}
    payload = {"type": SCHEMA, "contract_sha256": digest(contract),
               "sequence": sequence, "step_status": statuses, "logical_count": len(seen),
               "required_count": len(rules), "decision": decision}
    # Use unchanged IEL-1 commitment, independently of the logical clock.
    tau = Transition(payload, 1)
    state = apply(State(42,0,0),tau)
    entry = commit_entry(1,"0"*64,state,tau)
    return {"record": {"tau":tau.to_dict(),"state_after":state.to_dict(),"entry":entry.to_dict()},
            "head":entry.commit_hash}

def replay(relation, origin, certificate, expected_head):
    actual = evaluate(relation,origin,certificate["record"]["tau"]["payload"]["sequence"])
    if canonical_json(actual)!=canonical_json(certificate) or actual["head"]!=expected_head:
        raise ValueError("receipt or independently retained head mismatch")
    return actual

def example():
    a = [[0]*5 for _ in range(5)]
    for i,j in [(0,4),(1,4),(2,3),(3,4)]:
        a[i][j]=a[j][i]=1
    return a, [list(range(5))]

def demo():
    a,p = example()
    roots = [list(e) for e,h in compile_relation(a,p).items() if h==(frozenset(),)]
    orders = [roots+[[0,2],[1,2]], list(reversed(roots))+[[1,2],[0,2]],
              [[3,4],[0,2]], roots, roots+[[0,2],[0,2],[1,2]]]
    return [evaluate(a,p,s) for s in orders]

if __name__ == "__main__":
    print(json.dumps(demo(),indent=2,sort_keys=True))
