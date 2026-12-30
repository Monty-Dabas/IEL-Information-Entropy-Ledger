# Canonical repository governance

The canonical repository is https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger (formerly linked under Parveen117).
The repository owner, **@Monty-Dabas**, controls acceptance of changes and publication of releases.

## Changes and review

- External suggestions may be submitted through issues or pull requests. Submission does not grant write access or permission to merge.
- Only the owner, or an integration explicitly authorized by the owner, may update the canonical repository. Do not add other write collaborators without the owner's explicit authorization.
- A fork, copied repository, or modified certificate is a separate work; it is not an owner-approved canonical release merely because it shares a name or history.
- Preserve prior authors, contributors, source citations, licenses, notices and claim boundaries. This governance policy does not change copyright ownership or existing reuse permissions.
- Keep release tags, archived files and dated provenance snapshots unchanged. Publish corrections in a new commit and a new version, linking the earlier record.

## Enforcement

`.github/CODEOWNERS` routes review requests; it does not itself remove write access or protect branches.
Actual enforcement is through GitHub collaborator permissions, branch/tag rules and release immutability.
The target configuration is owner-controlled writes, blocked force pushes/deletions, and immutable new releases.
Audit authorized Apps, deploy keys and Actions permissions as well as human collaborators; keep the Zenodo archival integration working.

## Citation and evidence

Use [RESEARCH_PROVENANCE.md](RESEARCH_PROVENANCE.md) for the dated content record and the exact archived versions.
An archive timestamp helps document availability of particular content. It does not by itself establish novelty, a universal result, or patent priority.

## Evidence before canonical commitment (30 December 2026)

**Trust is computable within declared evidence and rules.** Git records how bytes changed; IEL adds a replayable account of which declared distinctions supported a decision, which were missing, and which contradicted it. Neither a commit hash nor a successful replay independently establishes the truth of a scientific statement, the identity of a signer, or the authority to publish. Existing access control and owner approval remain necessary.

This policy applies prospectively to new substantive research, certificate, application and release changes in this repository. The proposed cross-repository adoption starts with the Recognition Kernel Framework and Publications and extends to application repositories only after their owners/integrations adopt and verify it. It does not retroactively invalidate archived results, impose a new licence, or require a full historical replay for a documentation-only change.

### Decision record and gates

For each substantive change, retain a review record in the PR or owner-authorized integration record containing:

1. Repository, proposed base and candidate commit/tree, affected paths, claim or intent and scope. Pin every relevant external source by immutable revision and digest where available. Identify material assumptions and distinguish source-authenticated inputs from supplied fixtures.
2. Exact reproduction command, verifier revision/environment, evidence hashes, observed outputs, relevant negative controls and comparison baseline; state which checks actually ran and which did not. Keep mathematical proof, finite replay, simulation, physical measurement, independent reproduction and production qualification distinct.
3. The change-specific evidence decision: **SUPPORTED** (the declared checks establish the scoped claim), **REQUEST_EVIDENCE** (state the missing observation/verification), **CONTRADICTION** (retain the conflict), or **NOT_APPLICABLE** (explain why a check does not apply). Never turn an unavailable check into a pass. Policy labels describe review state and are not an assertion that arbitrary source code is reducible to the finite IEL numeric gate.
4. Where the declared source is a compatible finite rational observation contract, use the pinned [adaptive evidence planner and certificate](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/DEC30_APPLICATION_UPGRADES.md) to request the least sufficient catalog subset or record an exact blind witness. Only trusted operators may supply the catalog or acquire readings; never manufacture the missing evidence. Revalidate acquisitions with the existing gate. The [causal receipt](https://github.com/Monty-Dabas/IEL-Information-Entropy-Ledger/blob/c8eeb86bef3bc694617f63fdf70eca21a29811f9/covariant/CAUSAL_RECEIPT.md) can check declared finite prerequisite order; it is not a clock or permission system.
5. A distinct owner/authorized integration decision and applicable CI/review outcome. A supported mathematical or computational result cannot itself authorize a merge. Unresolved evidence blocks a claim of completion or a release relying on that claim; bounded work may be published explicitly as open or provisional rather than misclassified as established. A failed required check or contradiction must be resolved or the affected release withheld, not relabelled as success.

### History continuity and correction

- Preserve base/head references, reviewed evidence and the final integrated commit. For an applicable IEL integration, append a receipt *after* the candidate is fixed (bind the receipt to that exact candidate and evidence digests); record the actual merge outcome separately. Do not require a receipt to contain its own enclosing commit hash. A changed candidate needs a new review receipt.
- Verify record links and replay in normal verification mode; retain an authenticated prior checkpoint/head outside the writable ledger when protection against wholesale rewrite, rollback or truncation matters. Authenticate signers and checkpoints with separately managed trusted keys/anchors. A self-consistent replacement chain is not proof of historical continuity. Keep secrets and private evidence out of public receipts; public records can refer to approved digests and authorized verification procedures.
- Preserve adverse results, earlier versions and the reasons for corrections. Superseding evidence must link to its predecessor and identify the changed claim/scope. Never replace a frozen certificate merely to make a failing test pass.

### Adoption and enforcement boundary

This is a governance/documentation policy, not a newly enabled CI gate, signature service, branch-protection rule or proof of production security. The first rollout is a reviewable IEL policy pilot. Before automated mandatory enforcement, implement a versioned receipt schema and candidate-binding validator, replay negative controls for omitted evidence, wrong source pins, unsupported order, stale candidates and rewritten history, and exercise the actual branch/release policy with the owner's approval. Keep existing rules and owner access untouched; do not block the existing archive integration. Other repositories should reuse the validated policy rather than copy unverifiable promises. See [SECURITY.md](SECURITY.md) for the research-grade implementation boundary.
