# C-IEL monetary decision and transaction gates v0.7 (test only)

## Pinned source and adoption scope

IEL baseline: [b34da095](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/tree/b34da095816ce03e6d80fcf24f87fe0a1601e156).
Use the actual `covariant.application_gate.evaluate`,
`covariant.adaptive_evidence.minimum_plan`, `covariant.model.decide`,
`covariant.return_memory.return_defect` and unchanged IEL-1 commitments.
See [DEC30](../covariant/DEC30_APPLICATION_UPGRADES.md),
[T1–T10](../covariant/THEOREM.md), [GEL](../covariant/GEL_THEOREM.md),
[TVSP strong odd law](../covariant/SEAM_THEOREM.md), and
[entropy gates v5 §2, fixed-sector premise](https://github.com/Monty-Dabas/Publications/blob/302a12a7bb749c0ee91bdf89fa126ff92dcd2760/papers/entropy-gates/THEOREM.md).
Adaptive EMK: [AEG](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/ADAPTIVE_EMK_GEOMETRY.md),
[return memory](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/blob/bb6aac5f08f8ca6d2d8312ecb85eda57a2fc5e3b/calculus/04-emk-connection/INTRINSIC_MEMORY_CALCULUS.md).
Separate implementation in [EQL](https://github.com/Monty-Dabas/equilibria-protocol-public).
All historical source/certificates remain scoped and unmodified. This is an
application specialization, not a new foundational physical law.

## M1 — recognized source and adaptive blindness

Engineering observation model x=(d,r), each normalized economic reading
in [0,10000], with calibrated external source (not inferred from
circulation or a physical entropy measurement). Target t=(1,-1), p=d-r.
Registered rows (sum, desired proxy, reference proxy) are (1,1),(1,0),(0,1).
For any two rows, the determinant is ±1; t lies in their span. A single
row does not span t. Its nullspace contains a vector changing the target:
for sum (1,-1), for desired (0,1), for reference (1,0). Consequently
missing evidence cannot uniquely determine nominal pressure; request a
second registered reading, do not guess. For all three rows enforce
s=d+r at the nominal readings. The C-IEL typed gate establishes FORCED
for the nominal p; the Solidity arithmetic checks exactly this profile.
Inconsistent observed center is conservatively refused even if uncertain
ranges could overlap. Calibration and data authentication are external.

## M2 — entropic robust interval

Let true readings differ from nominal by at most e_s,e_d,e_r
(nonnegative integer bound). For sum/desired, p=2d-s, hence
|p-p_hat|<=2e_d+e_s. For sum/reference, p=s-2r gives e_s+2e_r.
For direct pair p=d-r gives e_d+e_r. Intersect all available bounds
sharing the consistent center (take minimum radius), then clip to the
declared physical normalized domain [-10000,10000]. Every compatible p
remains in [L,U] by triangle inequality; exact extrema are not claimed
for arbitrary correlated bounded errors. No stochastic independence
assumed. Adding a consistent observation at the same center cannot
widen the interval. Expansion iff L>25; contraction iff U<-25;
otherwise HOLD. At equality/contact the signed action is refused.
This is the interval-margin specialization of entropic gates v5,
not a thermodynamic heat model. Existing 25 bps deadband, 1% cap,
cooldown, treasury consent and 2-of-3 immutable reporter quorum remain
engineering parameters. Monetary supply action has the same RMP2 bound
and conservation proof as v0.6. Failed mathematical admission reverts;
no quorum or arbitrary outside observer can bypass it. Report includes
domain, epoch, freshness, exact current supply, previous policy head,
full observation packet and evidence commitment; execution advances head.
Two colluding reports can still fabricate measurements. There is no
market stability, price peg or revenue theorem.

## M3 — EMK and retained return

Two recovered 2x2 maps P,Q in a shared declared source/target frame
must be nonsingular and P-Q=0; this is stronger than visible projection
agreement. Under simultaneous invertible frame change
P'=S P T^-1, Q'=S Q T^-1, P'-Q'=S(P-Q)T^-1, so vanishing is invariant.
No route recovery from unmeasured probes or actual path guarantee follows.
For symmetric T=[[a,b],[b,c]], isometric port L=(1,0)^T and R=(a),
the P10 second-return defect is L^T T^2 L-R^2=b^2.
Zero iff b=0 iff TL=LR. This detects a hidden-return failure even
when first return agrees; arbitrary non-self-adjoint returns refused.
The adapter invokes actual C-IEL return_defect.

## M4 — Lambda and lifted sector

At each of two declared endpoints with four positive integer layers
A_0..A_3, require A_(n+1) A_0=(2n+1)A_1 A_n for n=1,2.
This is equivalent to the odd-adjusted ratios being equal on the
observed prefix. Let R_n=B_n/A_n. Cross-multiplication B_1 A_0^3 =
A_1 B_0^3 gives R_1=R_0^3; dividing the endpoint recurrences proves
R_(n+1)/R_n=R_1/R_0=R_0^2 through the supplied prefix.
The independent Python checker uses exact fractions, the contract
uses bounded integer cross-products. Nonzero layers are essential.
The verdict is PREFIX_ONLY, not a functional identity on an interval,
not all-depth, and not proof of an economic generator. Phase in millionth
turns and integer winding must match fixed-sector endpoint records;
same phase with different winding rejects (the path itself is unknown).

## T1 — C-IEL transaction cut

v0.7 native settlement uses the separately deployed tEQL7 asset.
Deposit/withdraw exact escrow rules are unchanged from v1. For send,
pre-state sender balance A, recipient B, amount x, nonce and prior
receipt head must match the live state and x<=A with x>0.
The two conservation rows A-x-A'=0 and B+x-B'=0 determine
post-balances A'=A-x, B'=B+x uniquely; the independent C-IEL
recognizer checks FORCED using exact atomic units and affine constant.
The event retains a SHA-256 commitment to domain, chain, contract,
sender, recipient, amount, nonce, prebalances, previous head and
source digest. It is checked against the live receipt sequence;
arbitrary source digest is not real-world truth. Nonce and exact head
prevent replay and stale cuts; competing operations are serialized
by Ethereum. Global receipt head pinning conservatively rejects
otherwise valid sends after unrelated transactions; clients may
refresh and review. No proof of independent IEL consensus or
future finality, no additional minted token. Donations are not rescued.
Source receipt evidence and actual finalized checkpoint are separately
authenticated prerequisites. v0.6 and v0.7 state/receipts do not mix.

## Reproduce

```
python -B -m native_eql.ciel_policy
python -B -m native_eql.ciel_transaction native_eql/ciel_tx_fixture.json
python -B -m unittest native_eql.test_ciel
```

19 synthetic packet cases: 7 admitted (including HOLD), 12 negative controls;
3,768 compatible finite grid points checked. Contract independently replays
all 19 Python case packets. Local three-operation receipt replay, both
Python and browser v2 verifier, and negative controls. These synthetic tests are not public receipts, independent security assessment, production allocation or true demand calibration. No mainnet deployment is authorized by this profile.

## Public testnet deployment evidence

Public Sepolia deployment (chain 11155111): tEQL7 [token](https://sepolia.etherscan.io/address/0x177d03a42a143bd4174998f2498401966041a412) ([creation](https://sepolia.etherscan.io/tx/0x7c1ca1ebe665483057a11a16888bbd1e1434ac87af1789a9574297524f4f5996), block 12444731), [settlement](https://sepolia.etherscan.io/address/0xad3c6df363de19ca863adddc629f725eb15fc5e9) ([creation](https://sepolia.etherscan.io/tx/0xb727efeb97de7d876efab48d8d6700ff17fb14411b8be40cf154dafba3dbc124), block 12444777). Deployment record and runtime bytecode checks: [Equilibria public release](https://github.com/Monty-Dabas/equilibria-protocol/tree/e99f3fe294dc4b55279f1df36c67f4e13651b6f4). 1,000 initial tEQL7, 1,000,000 test cap; no real monetary value. Ethereum testnet settlement is not independent IEL consensus, a production bridge, mainnet EQL, or independent explorer source verification.
