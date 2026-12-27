# Covariant IEL

**[Evidence before action](APPLICATION_GATE.md)** brings the all-completions theorem to AI, energy, education, payments and networking. Try the twelve exact examples with the shared application gate.

**Can a detector tell two explanations apart?** Suppose the possible outputs are (1, 2) and (1, −2). A detector that sees only the first coordinate reports 1 in either case. Rotate each intact preparation by a quarter-turn. The same detector now reads −2 or +2. A second setup permits only a sign flip of the hidden coordinate. Every possible sequence of those flips still gives 1.

The verifier finds the first distinguishing experiment in the first setup and a proof of persistent blindness in the second. These are synthetic exact experiments on specified matrices. Hardware calibration and the ability to rerun a preparation are external requirements.

[Mathematical derivation and proofs T1–T10](THEOREM.md) · [Plan](examples/plan.json) · [Readings](examples/readings.json) · [Expected results](examples/certificate.json) · [Direct controls](test_covariant.py)

## Generalized Euler and Lambda seam dynamics

[GEL-1–7 proofs and source recovery](GEL_THEOREM.md) · [Scalar crossing classification and TVSP counterexamples](SEAM_THEOREM.md) · [Exact GEL certificates](examples/gel/certificate.json) · [Exact seam certificates](examples/seams/certificate.json). Recover full seam operators from paired probe responses, distinguish incomplete or inconsistent evidence, derive the generator transformation, compute finite mixed curvature, and retain winding after visible phase return. A full-rank response frame is required for unique generic seam recovery.

```sh
python3.12 -B -m covariant check-gel
python3.12 -B -m covariant check-seams
python3.12 -B -m unittest covariant.test_gel covariant.test_seam -v
```

## Quantum seam flagship

[Physical order-response model and constrained process reconstruction](QUANTUM_SEAM.md). Inspect a predicted order-dependent probability, recover a proper rotation from two complete probe outputs, and replay independent negative controls against the IEL ledger.

```sh
python3.12 -B -m covariant check-quantum-seam
python3.12 -B -m unittest covariant.test_quantum_seam -v
```

## Seam field equation

[Full EMK curvature action, information pairing, spectral seam integer and physical specializations](SEAM_FIELD.md). The exact twelve-coordinate Hessian carries a single unstable mode between two thresholds in the unit-stiffness branch.

```sh
python3.12 -B -m covariant check-field
python3.12 -B -m unittest covariant.test_seam_field -v
```

## Action selection and symmetry breaking

[Recognition-cost uniqueness theorem, exact nonuniqueness controls and full EMK bifurcation](ACTION_SELECTION.md). The action is selected conditionally by a full recognition-cost identity; covariance and weak-field matching alone admit counterexamples.

```sh
python3.12 -B -m covariant check-action
python3.12 -B -m unittest covariant.test_action_selection -v
```

## Run from the repository root

Use Python 3.12 with the standard library. The following commands rebuild the 15-event journal in a temporary directory, inspect a single case and exercise the theorem controls.

```sh
python3.12 -B -m covariant check
python3.12 -B -m covariant example unseen-flip
python3.12 -B -m covariant example fixed-detector
python3.12 -B -m unittest covariant.test_covariant -v
```

A successful replay includes negative and ambiguous cases. In the published set two joint claims pass on their given input. Only one of these also has identical oriented action on every input. The final IEL-1 counters are (42, 30, 15). The expected head is

```text
0f5510e9285908919184c7415099ceb837e5cc47a43607020bdd3bf0fc0314da
```

## Reading a result

| Example | What to inspect |
|---|---|
| `calibrated-units` and `actual-stretch` | The same numerical map sends (1, 1) to (2, 1/2). Only the calibrated unit change preserves both pairings. |
| `cancelling-strain` | A stretch and its inverse restore the endpoint. Both intermediate operations violate the declared metric. |
| `EMK-order` | The products RK and KR disagree in sign despite equal lengths. |
| `unseen-flip` | Two routes separately fit the detector, each with a different possible target. Together they conflict. The probe recommendation contains the word `quarter` and row (0, −1). |
| `repeat-after-quarter-turn` | With an actual second synthetic reading of −2, the first route is forced and the reflection is excluded. |
| `fixed-detector` | The missing direction stays invisible under every permitted sequence. The horizon is null. |
| `one-joint-versus-two-local` | One cross-lab difference measurement could replace two independent local measurements if joint instrumentation is available. |
| `closed-on-this-input` | A swap and the identity agree on (3, 3) but differ on other inputs. |

The summary uses three distinct kinds of evidence.

1. **Observation.** `FORCED` means every completion fits the indicated map. `INCOMPATIBLE` gives a contradiction. `UNDETERMINED` supplies two completions, one fitting and one failing. The joint question requires the same source and target for both routes. Full reports give witnesses with source coordinates first, then target coordinates. A contradiction lists weights on the sensor equations first, then on the residual equations. Its strict error radius is a sufficient bound in fixed detector units.
2. **Transport.** Step checks use the metric and the compass with a declared parity. `certified` in the summary requires both routes to pass all steps and be forced for the given data. `same_oriented_action` further requires equal products and equal parity. The recorded source and carried information tensors compare a complete source basis, including the parity correction. Even if the products agree, the recorded histories can differ.
3. **Experimental design.** `blind` counts missing target readings on the two-path difference space. `still_blind` counts those remaining after all allowed probes. `probe_horizon` is the shortest maximum word length that suffices, zero if the existing detector already suffices. `joint_extra` and `local_extra` are universal costs for recovering the joint residual of arbitrary independent records. A particular contradiction may be available immediately. A suggested probe is never treated as an observation.

## Create a dedicated journal

Choose a new directory for each run. Keep the plan and, where continuity matters, an independently authenticated copy of the commitment outside that directory.

```sh
python3.12 -B -m covariant build covariant/examples/plan.json covariant/examples/readings.json my-comparisons
python3.12 -B -m covariant verify covariant/examples/plan.json my-comparisons --head 0f5510e9285908919184c7415099ceb837e5cc47a43607020bdd3bf0fc0314da
python3.12 -B iel1_cli_v2.py verify --dir my-comparisons
```

The first command creates `ledger.jsonl` with complete witnesses and `state.json`. The second rederives every report, the plan binding, serialized transitions, chain and state. The third checks compatibility with the original ledger. A mathematically false claim in a consistently recorded payload can pass the third check alone. Use `verify --require-all` to request exit status 3 when the journal replays but at least one joint claim is uncertified. A malformed or mismatched record gives exit status 2. The ordinary successful verification status is 0.

A head comparison made inside `build` is only a local consistency check. In `check` the head comes from the published fixture. Omitting `--head` in `verify` allows another fully consistent sequence of readings under the same plan. A printed hash by itself cannot establish provenance or the time of a measurement.

## Bring a different finite model

Copy the example JSON inputs and choose all frames, arrows, signs, allowed follow-ups and comparison questions before collecting the observed values. Authenticate that plan separately when the evidence matters. A plan digest binds the selected data to the report. It cannot prove when the plan was chosen.

- Use JSON integers and reduced fraction strings such as `"-2/3"`. Booleans, floats, duplicate keys, singular transports, invalid compass forms, inconsistent readings and misconnected paths are rejected.
- A frame supplies a positive definite symmetric metric, a compatible quarter-turn and a rectangular detector matrix. Use a zero row for a silent detector. Every edge declares source and target, an invertible map and parity 1 or −1. The ordered list `probes` names the compatible edges permitted as follow-up actions.
- Paths list edges in execution order. The empty path stays at its start. For one route comparison, repeat that path in both slots. The ordered readings list must contain one entry per case with matching ID and two arrays of detector outputs. Each event compares one pair independently.
- The profile uses a new single-writer directory with the fixed base genesis. It rejects mixed journals. There is no migration or change to the original IEL-1 format. Incomplete writes require a fresh run in a new directory. Exact dense arithmetic and the original append implementation are intended for small, locally reviewed inputs.

[Implementation](model.py) · [Probe closure](probes.py) · [IEL integration](ledger.py) · [Rational linear algebra](exact.py) · [Security scope](../SECURITY.md)
