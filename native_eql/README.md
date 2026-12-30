# IEL-native EQL monetary settlement — test-only v0.1

## Audit and design decision

IEL main audited at `0f6ce3b08b98c6c078f66f1e9abbee5d37bfe1b4`:
`iel1_core.py`, `iel1_storage_v2.py`, `iel1_cli_v2.py`,
`covariant/ledger.py`, SECURITY and README. IEL is a deterministic
local replay, with no account/key/ownership model, concurrent-writer
coordination, distributed consensus, or financial finality. The append
and state save are separate local writes. Alternate fully rehashed
histories can pass without an independently retained head. The covariant
receipts evidence layer is not an authorization mechanism.

Baseline replay: 15 challenges, 30 examples, 30 reversals, 30 missing inputs
rejected, 90 transitions, digest
`76b9913291e2743a9daf37241830673d8f43be2b6d90e03dbc9eea35ca1207e5`.
Relational history distinction replay and 2-entry demo ledger both passed.
These are synthetic, not evidence of financial readiness.

Use Ethereum as the sole ordering/settlement authority, with an IEL
monetary application layer in the EQL public repository. Existing IEL
math and v0.6 tEQL monetary policy remain untouched. This is **not** an
independent IEL L1, independent currency issuance, independent consensus,
or a cross-chain bridge. "Native" refers to the application accounting unit.
Depositing tEQL locks it in an immutable escrow and creates the same
number of native claim units; sends reassign claims; withdrawals redeem
exactly the same number of underlying tokens. No independent mint, fee,
admin seizure, or discretionary bridge signer exists. Direct accidental
donations produce no claims and are not recoverable by this prototype.

Contract and source: [Equilibria public repository](https://github.com/Monty-Dabas/equilibria-protocol-public).
See its `contracts/IELNativeSettlementTest.sol` and
`scripts/deploy_iel_settlement.js`. Deployment is restricted to local
Hardhat/Sepolia, and the deploy script is Sepolia-only. The script checks
the compiled tEQL and settlement bytecode including immutable values.
The contract probes the asset interface; arbitrary clones with the same
symbol are not independently authenticated by the constructor. Only the
independently verified official tEQL address is admissible for this pilot.

## Exact invariants

Let b(a) be an account's nonnegative integer claim balance, C=sum b(a),
and V the vault's actual underlying tEQL balance. Initially C=0 and V>=0.
For exact standard non-rebasing tEQL and successful atomic EVM execution:
1. Deposit x>0: V'=V+x, b'(a)=b(a)+x, C'=C+x.
2. Send x<=b(a): V'=V, b'(a)=b(a)-x, b'(b)=b(b)+x, C'=C.
3. Withdraw x<=b(a): V'=V-x, b'(a)=b(a)-x, C'=C-x.
Thus C=sum b(a), C<=V, and all balances remain nonnegative inductively.
A direct donation only increases V and cannot create a claim. An accepted
operation increments the sender nonce; conflicting operations with the
same nonce cannot both succeed in a single canonical EVM history.
Different nonces cannot allow cumulative spending beyond available
balance; the contract rechecks it at execution. Reverts are atomic.
This property depends on Ethereum canonical ordering, finality,
correct asset implementation, signature/account security and EVM semantics.
No statement about independent consensus or malicious validators follows.

Each receipt commits SHA-256 of a fixed-width ABI encoding of domain,
chain ID, settlement, sequence, previous head, kind, actor, recipient,
amount, nonce, evidence digest, resulting claims and entropy.
The IEL entropy coordinate evolves by 1+isqrt(amount in atomic units),
theta increments, and I remains 1 (a protocol label, **not** money or
physical entropy). The Python replay independently folds the event history
through the existing IEL core and produces its own typed commit chain.
Distinct histories may produce identical balances but distinct heads,
conditional on collision resistance. The supplied evidence digest does
not certify the underlying claim or real-world truth.

## Reproduce
```sh
python -B -m unittest native_eql.test_replay -v
python -B -m native_eql.replay native_eql/local_receipts.json
```
The local fixture comes from the EQL Hardhat test, not Sepolia.
The read-only [explorer](../docs/eql-explorer/index.html) accepts the local
fixture or a user-supplied JSON snapshot. It verifies receipt hashes,
nonces, arithmetic and supplied checkpoint; it does not independently
authenticate RPC output, transaction signatures, block inclusion,
canonical finality, completeness outside the supplied checkpoint,
economic policy or asset eligibility. The EQL snapshot script queries a
configured Sepolia RPC for finalized block and logs from deployment;
compare block hash and checkpoint with independent sources.

## Launch gates
- Baseline IEL replay, contract and negative controls, Python and browser replay.
- Dedicated funded test signer and verified tEQL deployed first.
- Deploy settlement on Sepolia and check runtime/immutable roles.
- Execute deposit, send and redeem; retrieve finalized snapshot from trusted RPCs,
  verify event and recipient's resulting balance; publish genuine snapshot.
- External security audit, adversarial testnet, liquidity/compliance/governance
  review and explicit founder/company allocations before any production launch.

No Sepolia deployment, live balance, production treasury allocation,
independent security review, or real funds asserted.
