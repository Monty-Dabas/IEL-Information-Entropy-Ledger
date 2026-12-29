# Causal recognition receipts (OCT/SRC transfer, 29 December 2026)

The existing IEL hash chain verifies what was recorded, not whether the order is justified by a relation. This extension checks an additional typed logical contract before committing the outcome; it does not alter the scalar IEL-1 state or imply that ledger entropy is thermodynamic entropy.

## Exact construction

For a declared integer relation A and origin partition, repeatedly split each old cell by its complete intercell response profile. By SRC-1–2 this is the unique least retained refinement, and terminates in at most n minus the original cell count strict rounds. For each newly distinguished pair e, enumerate genuine intermediate cuts between the origin and terminal cut. Retain inclusion-minimal distinction sets H for which e is not yet present but appears under the next refinement. A proof step is supported iff at least one full H is already present. The proof of OCT-2 establishes correspondence at genuine cuts and extension of any valid prefix. A set of individual mandatory events is insufficient in general (OCT-3, OCT-6).

The checker rebuilds the rules from the independent relation and origin (1–6 roles, bounded integer entries); it accepts no caller-supplied prerequisite list. It rejects duplicate, out-of-contract or inadequately supported events, distinguishes complete from incomplete proofs, and commits the sequence, step decisions and contract digest through the unchanged IEL core. A receipt is checked against independently supplied relation/origin and a separately retained expected head. The hash alone does not authenticate the relation or reality of the observations.

## Native five-role control

The reciprocal edges 04, 14, 23, 34 derive seven roots and two depth-two assertions (02, 12). Each depth-two assertion needs either {03,13,23,34} or {04,14,24,34}. Only 34 belongs to both, so the prefix 34,02 violates the full support although it obeys individual necessary precedence. Exact dynamic-programming replay counts 38,304 complete orders. Two different complete histories have the same IEL state and different commitments; an incomplete, duplicate, and missing-support history are not released. Unmarked regular response generates no distinction. Mathematical proof orders are not physical clock ticks, independent source authentication, action authorization, or quantum-event activation.

Run from repository root:

```sh
python -B -m covariant.causal_receipt
python -B -m unittest covariant.test_causal_receipt -v
```

[Exact frozen receipts](examples/causal_receipt.json). Upstream: [SRC, pinned](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/seam-residue-generated-cut/THEOREM.md) and [OCT, pinned](https://github.com/Parveen117/Publications/blob/b881b5ceb8f60432a738e2e8864646cb80a89cb9/papers/observation-causal-time/THEOREM.md). The algorithms are finite; partition enumeration is intentionally bounded, not a scalable general-purpose scheduler.
