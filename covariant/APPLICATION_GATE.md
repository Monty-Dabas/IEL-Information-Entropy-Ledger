# Evidence before action

**Imagine being able to ask an AI, a bank or a public service why a result should be trusted, then check the answer yourself.**

The Covariant IEL application gate gives a typed numeric claim a decision and a replayable IEL record. It can establish agreement with an independently supplied observation contract, identify a contradiction, ask for a missing measurement or flag mutually inconsistent readings. One gate serves many domains.

## Try it

From the IEL checkout with Python 3.12:

```sh
python3.12 -B -m covariant.application_gate check
python3.12 -B -m unittest covariant.test_application_gate -v
```

The [example registry](examples/applications/registry.json) holds ten synthetic evidence contracts, the [requests](examples/applications/requests.json) propose twelve values and the [certificate](examples/applications/certificate.json) retains every decision. Save one request as a JSON object with exactly `claim_id` and `value`, then use:

```sh
python3.12 -B -m covariant.application_gate evaluate registry.json request.json > receipt.json
python3.12 -B -m covariant.application_gate replay registry.json receipt.json --head HEAD_KEPT_SEPARATELY
```

Values are exact integers or reduced rational strings. Questions, units, the observation matrix and actual readings belong to the operator-controlled registry. A model supplies only the registered claim id and proposed number. Authenticating the registry and selecting the correct claim for a user's question are separate responsibilities. Use sample data. These receipts include the request, witnesses and registry digest.

## Derivation from Covariant IEL

Let the registered observations be A x = y over the rationals and the desired scalar be t x. For candidate v, augment the state to z=(x,1), the observation matrix to M=diag(A,1), and the observation response to b=(y,1). Use the residual row R=(t,-v). Then the claim is exactly R z = 0. This is the same all-completions decision implemented in [model.decide](model.py).

- If M z=b has no solution, a left-null witness w gives w M=0 and w b≠0. Recheck the source.
- If M z=b is consistent but adjoining R z=0 makes it inconsistent, every admissible completion contradicts the proposed value. Reject it.
- If the combined system is consistent and R lies in the row span of M, equality holds for every observation-compatible completion. Release the exact typed value.
- Otherwise choose a solution z0 to the combined system and d in ker M with R d≠0. Both z0 and z0+d fit the observations, while only the former fits the claim. Request additional evidence. A single direct measurement of the residual's missing distinction suffices algebraically, although instrumentation or access to it is a separate question.

These cases exhaust the finite exact model. For an invertible coordinate change x=S u, replacing A,t by AS,tS preserves the completion set bijectively and all four verdicts. An offset or additional variable has to be declared in the model. A score based on the fraction of supported statements cannot compensate for one unclosed claim.

Each certificate commits the registry digest, candidate, decision and mathematical witness to one unchanged IEL-1 transition. Typed replay reconstructs it and compares an externally retained head. A newly hashed false verdict fails even when its IEL arithmetic is internally consistent. This profile is for exact rational observations. It does not address noisy measurements, arbitrary natural language, remote identity, real-world source authenticity or independent proof of a payment's execution.

## What people can do with it

| Domain | Working example |
|---|---|
| AI and education | Check a typed library-policy answer or an arithmetic total. |
| Energy | Distinguish total generation from an unknown individual site. Supply a second meter reading to close the gap. |
| Finance | Check the sum implied by two recorded items. An account holder's authorization remains separate. |
| Internet | Check a transmission-size difference against two independently retained counters. |
| Climate | Check a declared rational average of two reports. Calibration and sampling representativeness remain external. |

The fixtures admit seven correct values, reject two contradictions, ask for evidence twice and flag one inconsistent source. All twelve outcomes, including the nonadmissions, are recorded. They are executable examples using synthetic observations.

## Use the shared recognition engine to select the next observation

The existing operator-only adaptive planner now supports the canonical
Recognition Kernel Framework at
[836b3e3](https://github.com/Monty-Dabas/Recognition-Kernel-Framework/tree/836b3e3b48605492ac3c52ea80b1e18ba8af4a9b).
No additional solver, release authority, acquisition callback or receipt format
is introduced. Select a trusted checkout of that revision and run:

```sh
python3.12 -B -m covariant.adaptive_evidence --rkf-checkout /path/to/rkf registry.json catalog.json grid-site
```

For the existing synthetic grid-site case (total 120 MW), an operator catalog
with rows [1,1], [1,0], [0,1] selects the second probe, site A. Only after the
operator supplies a valid actual site-A reading can the unchanged gate evaluate
site B. The archived synthetic reading of 70 MW makes the candidate 50 MW
releaseable and 49 MW rejectable. The planner itself never releases a number or
acquires a measurement.

Each registered row is a typed URE view; already available observations are
validated as a single exact record. Each authorized catalog probe is a unit-cost
read recipe, and the PDRC purpose is the registered target. Thus the selected
minimum probe set uses the same cardinality and earliest catalog-index ordering
as IEL's existing planner. No novel units, coordinate meaning or sensor data
are inferred. The original registry/catalog digest and blind witness are retained.
The optional backend reports `engine_revision` and `explored_states` (not legacy
rank-reduction counts). A budget HOLD requests no evidence and has no release
authority. The original planner remains available by omitting the flag; its
frozen reports and receipts are unchanged. A contradictory source is still
rechecked before any planning. The checkout must be trusted by the operator and
the imported source files must match the pinned byte hashes.

The normal/optimized Python 3.12 interface tests cover all ten existing
registry cases, 85 matched exact single-target catalog problems (including
blind, zero and redundant rows), the existing grid example and authority
refusals. They are ordinary integration tests, not a new mathematical theorem
or a claim of end-to-end acceleration. No signing, settlement, consensus,
sensor acquisition, or real-world authentication changes.
