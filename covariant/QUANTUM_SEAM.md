# Quantum seam crossing: a physical order test and certified process recovery

27 December 2026 · A one-qubit application of [GEL-1–7](GEL_THEOREM.md).

## Physical question and domain

Can the mixed seam curvature be measured and its generator reconstructed using independently calibrated physical operations? Start with an ideal isolated qubit, Bloch vectors r=(x,y,z), density matrix (I+r·sigma)/2 and a declared orientation. In this application the quantum carrier and unitary/Born rules are inputs. No new physical law beyond these assumptions is claimed. The generic physical source-selection law in GEL remains open.

Let your two pulse controls be rotations about x and z of angles theta and phi. Declare independent dimensionless calibrations a=tan(theta/2), b=tan(phi/2), which may be rational. Define c_a=(1-a²)/(1+a²), s_a=2a/(1+a²) and similarly for b. The full seam maps on the Bloch carrier are

\[
U=\begin{pmatrix}1&0&0\\0&c_a&-s_a\\0&s_a&c_a\end{pmatrix},
\quad V=\begin{pmatrix}c_b&-s_b&0\\s_b&c_b&0\\0&0&1\end{pmatrix}.
\]

These are proper rotations by direct multiplication. Their corresponding spinor lifts are exponentials of -i theta sigma_x/2 and -i phi sigma_z/2. The Bloch representation loses global phase; the spinor lift and winding require the separate history of GEL-6. With Hamiltonians H_x=hbar omega_x sigma_x/2 and H_z=hbar omega_z sigma_z/2 for constant pulses, theta=omega_x t_x and phi=omega_z t_z. The units follow from the independently calibrated frequencies and pulse durations. The scalar control parameters are not Lambda depth.

## QSL-1 · Exact physical order-response law

The two orders U then V and V then U have mixed defect F=VU-UV. A source state r=e_z and x detector follow from the prepared and measured axes. Acting on the prepared vector,

\[
VUe_z=(s_as_b,-s_ac_b,c_a)^T,
\qquad UVe_z=(0,-s_a,c_a)^T.
\]

For measurement onto the +x eigenstate, p=(1+x)/2. Thus the physical response to the source controls is

\[
\boxed{\Delta p_x=\tfrac12 e_x^TFe_z
=\tfrac12\sin\theta\sin\phi
=\frac{2ab}{(1+a^2)(1+b^2)}.}
\]

**Proof.** Matrix multiplication gives the two outputs; trace of the density matrix against the projector (I+sigma_x)/2 gives p=(1+x)/2. Half-angle identities give the rational expression. The source quantities are the two pulse angles, determined without examining the order test. Their interaction predicts the signed difference without fitting a coupling. In the small-angle regime the leading term is theta phi/2; sin x/x tends to one by the factorial expansion. Vanishing either control gives zero, reversing one sign reverses the response. More generally, using generators L_x,L_z of rotations, F=theta phi[L_z,L_x]+O(|theta phi|(|theta|+|phi|)). Expand the two convergent operator product series and cancel terms with one control absent. This explicitly connects the source commutator of the two controls to measurable curvature on a declared physical carrier.

At a=b=1/2, the two probabilities are 41/50 and 1/2. The difference is exactly 8/25=0.32. With the pulse sequence reversed the signed difference changes sign. This is a standard quantum prediction expressed and certified through the GEL seam construction. It is a feasible physical calibration target rather than evidence that ordinary quantum theory fails.

An experiment must acquire fresh counts for both sequences, randomize their order to control drift, retain the pulse records, and publish estimates and uncertainty. If each probability has an independently justified absolute error bound epsilon, the uncertainty on the difference is at most 2epsilon. A residual outside that bound (including control-calibration error) rejects the ideal model under the declared assumptions. This module tests exact expectation packets; it does not infer error bars from shot counts or calibrate real equipment.

## QSL-2 · Reconstruct a quantum seam with two preparations

Assume the unknown Bloch seam S is a proper rotation. Prepare the +x and +y states and measure x,y,z for both. Call the resulting full Bloch vectors a_1 and a_2. Then S e_x=a_1, S e_y=a_2. The orientation-preserving cross-product identity S(u×v)=(Su)×(Sv) follows from preservation of oriented volume and the dot product. Consequently

\[
\boxed{S=[a_1\ a_2\ a_1\times a_2],\qquad E=S-I.}
\]

The complete GEL residue is available because the missing third source column is determined by the independently declared proper-rotation constraint. Unit lengths and orthogonality are required. For another ordered axis pair, multiply by the inverse of the corresponding input basis. The source and detector axes must be calibrated independently. One preparation cannot suffice: identity and every rotation about the prepared axis agree on its output. As a physical further counterexample, complete dephasing in the z basis also agrees with identity on the +z preparation.

### Exact CPTP strengthening

Suppose the same fixed completely positive trace-preserving qubit channel maps two distinct nonorthogonal pure inputs to pure outputs with the same inner-product magnitude as the input pair. The two inputs span the qubit. Choose Kraus operators K_j and define the environment isometry W psi=sum_j (K_j psi)⊗e_j; trace preservation gives W†W=I. A pure reduced output requires W psi_i=phi_i⊗eta_i, since a sum of positive output rank-one matrices has rank one only if each vector lies in that range. Preservation of the nonzero inner-product magnitude implies |<eta_1,eta_2>|=1, hence the normalized environment vectors differ only by phase. Absorb the phase into phi_2. By linearity W=U⊗eta on the span, with U†U=I. Hence the channel is unitary on the entire qubit. The +x and +y input states have overlap magnitude 1/sqrt(2); orthogonal Bloch outputs of unit norm have that same overlap. Thus in the exact ideal setting, the CPTP promise and the two complete pure-output packets also certify the rotation premise. The result does not extend to finite-shot near-purity without a robustness theorem, or to drifting devices with different channels for the two preparations.

## QSL-3 · Fair benchmark and boundary

Compare with ordinary affine tomography r↦Tr+d, where T has nine and d three real coefficients. Four affinely independent inputs +x,+y,+z,-z give a 4×4 invertible design matrix with columns (r,1). Three Pauli expectation settings per input determine all twelve coefficients by linear inversion. Unital-only linear tomography uses three input axes and nine settings. Under the same proper-rotation promise, conventional oriented-axis reconstruction uses the very same two probes and cross product as QSL-2, so GEL has no measurement-count advantage against that matched baseline. The added value is the retained residue, typed verdict and tamper-evident replay.

| Method | Input preparations | Pauli expectation settings | Assumption |
| --- | ---: | ---: | --- |
| General affine reconstruction | 4 | 12 | Fixed affine channel |
| Linear reconstruction | 3 | 9 | Fixed unital channel |
| Constrained conventional rotation recovery | 2 | 6 | Proper rotation |
| GEL rotation recovery | 2 | 6 | Proper rotation |
| GEL recovery plus independent third-axis check | 3 | 9 | Proper rotation with an additional check |

Settings are preparation/measurement pairs, not individual shots. No execution-speed, sample-complexity or quantum advantage is claimed. The test suite composes 125 parameter triples of rational calibrated rotations and checks exact agreement with general affine reconstruction, matched constrained reconstruction and the third-axis heldout output. Parameter triples can produce duplicate rotations. These are synthetic exact cases, no real device dataset.

Negative controls include a one-probe ambiguity, physical dephasing, amplitude damping, an impossible orientation reflection as a three-probe consistency check, and a false order-response event. The reflection is not a CPTP channel; it tests corrupted or off-domain evidence. A valid hash chain carrying a forged mathematical admission is rejected by typed replay. The exact verifier rejects nonphysical vectors outside the Bloch ball, and never replaces approximate observations with an exact fitted rotation. An independent finite-noise admission protocol is the next engineering step.

## QSL-4 · IEL flagship and reproduction

[Implementation](quantum_seam.py) · [Test suite](test_quantum_seam.py) · [Plan](examples/quantum-seam/plan.json) · [Synthetic readings](examples/quantum-seam/readings.json) · [Certificate](examples/quantum-seam/certificate.json).

Run from the repository root with Python 3.12:

```sh
python3.12 -B -m covariant check-quantum-seam
python3.12 -B -m covariant quantum-seam mixed-order
python3.12 -B -m covariant quantum-seam recover-two
python3.12 -B -m unittest covariant.test_quantum_seam -v
```

The nine exact fixture records contain five admitted claims and four intentional nonadmissions. Typed replay preserves the original IEL core, prior Covariant IEL, scalar crossing and GEL fixtures. The mathematical reconstruction is independent of the journal hash. A trusted observation source and separately anchored plan/commitment remain external. The present adapter is suitable for ideal quantum-calculator outputs or prepared exact rational fixtures; a real device and the separate NRQC code have not been modified or connected in this stage.

**Applications.** The same full-probe, compatibility and negative-control pattern can be carried to calibrated sensor transformations, evidence-preserving document conversion and AI transformation checks once their source and observation maps are independently specified. A quantum experiment is the first measurable flagship. To establish a new physical seam law beyond quantum mechanics, an additional native source condition must predict a distinct calibrated observable. GEL's mathematical identities alone do not supply that condition.
