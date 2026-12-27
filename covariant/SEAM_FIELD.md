# Seam field equation from EMK curvature, information pairing and spectral threshold

27 December 2026 · Conditional field dynamics, exact full-connection stability and certified source response.

**Result.** A variational field equation on an admitted EMK connection carrier connects its curvature to a declared source through an independently specified information pairing. In a full twelve-coordinate connection example, exactly one stiffness mode turns negative between two explicit thresholds. The native seam integer of the earlier RH architecture supplies the same spectral counting mechanism via an exact Schur-complement identity. These results are mathematical theorems for the declared field action; the universal physical selection of that action is a separate problem.

## 1. Source identification and retained types

| Existing result and immutable source | Used here |
| --- | --- |
| [EMK-C1, connection calculus](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/emk-ugd-algebra/CONNECTION_CALCULUS.md) and [EMK-T1 master tensor](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/emk-ugd-algebra/README.md#emk-t1--the-master-tensor-and-recognition-time-sector) | Inner derivations, noncommuting frame subtraction, geometric and mixed channel curvature, Bianchi identity. Channel masks/ledgers remain part of the source. |
| [RKF T48](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/48_emk_algebra_cut_graded_curvature_theorem.md) | Explicit real EMK square algebra, cut involution and even/odd mixed bracket. |
| [CID-1/QTH-1 corrected information–curvature duality](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/curvature-information-duality-corrected/README.md) | Classical information covariance equals recognized plus discarded covariance. Its quantum comparison has a separately typed measurement gap. Curvature obstruction can be metric-independent even when an energy split depends on the metric. |
| [RKF T02 seam-integer reduction](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/02_seam_integer_single_sector_reduction.md), [RH source pointer](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/representation-complete-native-seam-integer/README.md) | Positive floor S, finite adverse source V, B=V* S^-1 V, k=rank 1_(1,infinity)(B); threshold holonomy. The old rank-at-most-five is specific to the arithmetic packet. |
| [Curvature-to-seam spectral flow](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/thermodynamics/02_curvature_to_seam_spectral_flow.md), [SC-03 distributional seam curvature](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/singularity_calculus/03_distributional_seam_curvature.md) | Signed spectral flow and regular hypersurface jump current. These are distinct constructions. |
| [H85 native moving Lambda gravity response](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-moving-lambda-gravity-response/THEOREM.md) | Physical source selection and a connection-compatible TVSP-to-gravity adapter are independent gates. |

The RH source is a spectral sign count, not an integer winding of an arbitrary physical orbit. Nothing below identifies the arithmetic operator with a physical Hessian or proves RH. The old fixed-shift sign report and unshifted endpoint remain exactly as stated by their source. The present finite construction uses the same **operator form**, with new physical-model inputs.

Let the full response carrier consist of the real 2×2 matrix algebra in three declared inner EMK directions. The primitive basis is I, R, K, RK, with R²=-I, K²=I, KR=-RK, and the cut involution X↦KXK. Direction labels are algebraic rather than spatial coordinates. Preserve the full algebra, pairing, source and mixed curvature before evaluating any diagonal restriction. A physical dimension, time or calibration must be supplied by an adapter. Transport the observer and dual pairing together under passive frame changes.

## 2. Native curvature and a field equation

Write G=(R,K,RK), delta_i X=[G_i,X], [G_i,G_j]=c_ij^l G_l, with c_12^3=2, c_23^1=-2, c_31^2=2. For a connection nabla_i X=H_i X-XG_i and H_i=G_i+A_i, EMK-C1 gives

\[
F_{ij}=[H_i,H_j]-c_{ij}^{\,l}H_l.
\]

The directional derivative of this curvature for a variation P is the linear map

\[
(d_H P)_{ij}=[P_i,H_j]+[H_i,P_j]-c_{ij}^{\,l}P_l.
\]

This follows by expanding F(H+epsilon P) and extracting the first coefficient. The second coefficient is [P_i,P_j]. With the original frame and transformed connection, passive conjugation H_i↦T H_i T^-1 transports F and d_H equivariantly. Transform the carrier pairings as well. For instance in real coordinates the Frobenius inner product below becomes the transported pairing <X,Y>_T=<T^-1 X T,T^-1 Y T>. An untransported Frobenius pairing is invariant under orthogonal T, not every invertible T.

Let W be a positive definite form on the three curvature channels (12,23,31). Pair two curvature packets by sum W_ij tr(F_i^T P_j)/2. The factor 1/2 normalizes the EMK basis to unit norm in the real representation. Use the analogous unit pairing on the three H slots. Declare reference H_ref (zero in the executable case), independently prescribed dual source J and positive stiffness mu. Consider the action

\[
\mathscr E(H)=\tfrac12\langle F,F\rangle_W
+\tfrac\mu2\|H-H_{\rm ref}\|^2-\langle J,H-H_{\rm ref}\rangle.
\]

**Theorem (conditional seam field equation).** Stationarity under every full-carrier variation P is equivalent to

\[
\boxed{d_H^{\dagger_W} F+\mu(H-H_{\rm ref})=J.}
\]

Here the adjoint is from the W-paired curvature carrier to the connection carrier. Indeed the first variation is <F,d_H P>_W+mu<H-H_ref,P>-<J,P>. The adjoint definition and nondegenerate pairing give the displayed equation. This is a nonlinear field equation even for finite constant inner-frame coefficients. It is not the statement F=J; the source couples to the curvature response. All cross-channel terms are included. A quadratic reference term may break active gauge symmetry if the reference is held fixed, while passive coordinate covariance holds when the reference and pairings are transported.

For the full action the Hessian quadratic/bi-linear form is

\[
\mathscr H(P,Q)=\langle d_HP,d_HQ\rangle_W
+\langle F,([P_i,Q_j]+[Q_i,P_j])_{ij}\rangle_W
+\mu\langle P,Q\rangle.
\]

This follows from the second variation of the curvature expression, using the symmetry of W. The first and last terms are positive on nonzero P when mu>0; the middle mixed-curvature term can carry negative modes. This is the exact source of the adverse spectral packet in this model. The source J is held fixed under the variation. Allowing it to depend on H without varying that dependency would change the equation.

### Cut specialization and retained complement

The source cut conjugation by K has signs epsilon=(-1,+1,-1) on G. Use the combined involution on the connection slots H_i↦epsilon_i K H_i K and the corresponding curvature involution F_ij↦epsilon_i epsilon_j K F_ij K. The frame constants have epsilon_i epsilon_j=epsilon_l whenever c_ij^l is nonzero. Hence the curvature is equivariant. Decompose H=H^++H^- into the two eigenspaces of the combined involution. By bilinear expansion and the frame sign relation,

\[
\pi_+ F(H)=F(H^+)+([H_i^-,H_j^-])_{ij}.
\]

The mixed plus/minus terms and linear minus contribution are odd and project to zero; the minus/minus bracket is even. Thus the visible zero specialization commutes with curvature construction exactly when this retained complementary bracket vanishes. On the fully cut-compatible carrier H^-=0 it follows immediately, and with invariant pairing/reference/source the action is invariant under the cut. Differentiation on the fixed subspace is consistent because odd variations then have zero first variation. Neither a generic projection nor the disappearance of one visible scalar is a field-closure theorem. For H_1=K, H_2=R, H_3=0, the combined visible connection is zero, yet its projected full F_12 is -2RK, entirely from the complementary bracket. This exact control retains the source instead of silently discarding its contribution. The diagonal branch in section 5 lies in the fixed subspace, and the full Hessian additionally checks every complementary direction.

## 3. Information pairing from recognition data

For finite rational source statistics t_s with fixed positive probabilities p_s and declared observation partition, define W=Cov(t_s). At a given observation block obtain conditional mean m_b and block weight p_b. Expanding t_s-mean=(t_s-m_b)+(m_b-mean) and summing, the cross terms vanish by the definition of the conditional mean. Thus

\[
W=W_{\rm rec}+W_{\rm disc},\quad
W_{\rm rec}=\operatorname{Cov}(m_b),\quad
W_{\rm disc}=\sum_b p_b\operatorname{Cov}(t_s|b).
\]

Both are positive semidefinite. A declared pairing used in the action must be positive on its admitted carrier (or be quotiented/regularized explicitly); the code rejects a degenerate field pairing. Uniform statistics on the eight sign triples give W=I. Taking W/4 as the curvature pairing is the normalization used below for raw EMK curvature coefficients. This scaling is declared, not derived from the statistics. The information metric measures distinguishability of the declared responses; the EMK curvature is still computed by its own connection law. Information covariance is not assumed to be spacetime curvature.

## 4. Threshold index and connection to RH architecture

For a finite stiffness form M=S-V C V^T with S positive definite and C positive definite on the adverse label carrier, define B=C^(1/2) V^T S^-1 V C^(1/2). Real symmetric congruence reduces the block matrix

\[
\begin{pmatrix}S&V C^{1/2}\\ C^{1/2}V^T&I\end{pmatrix}
\]

in two ways: first to diag(S,I-B), second to diag(M,I), by block triangular eliminations. Sylvester inertia invariance follows because invertible coordinate maps preserve maximal positive and negative subspace dimensions; kernel dimension follows from rank. Hence

\[
\boxed{n_-(M)=n_-(I-B)=\operatorname{rank}1_{(1,\infty)}(B),\qquad
n_0(M)=\dim\ker(I-B).}
\]

This is the finite Schur-complement mechanism of T02, showing exactly how a source-induced negative physical stiffness would be counted by the RH-type seam integer. At a regular threshold crossing, the sign of the eigenvalue derivative determines entry into or exit from the unstable sector. Count zero separately: k=0 at a threshold does not prove strict stability. In the dynamic adapter with positive mass form, congruence gives the same negative count for mass-normalized stiffness. A negative stiffness eigenvalue yields exponentially growing and decaying solutions of the linearized second-order equation.

For continuous finite self-adjoint B(x), separated spectral clusters keep constant rank by continuity (the ordered eigenvalues are Lipschitz in operator norm by the min-max characterization). On a differentiable path at a simple crossing, the eigenvalue derivative is v^T B'v for normalized eigenvector v, by differentiating the eigenvalue equation. At regular multiple crossings use the restriction of B' to the critical eigenspace (first-order symmetric perturbation); the exact example below has simple crossings only. In the simple case the seam index changes by +1 when B crosses above 1 and by -1 in the reverse direction. Thus on a path with finitely many such crossings, its distributional derivative is the signed sum of delta masses at those crossings. This index current is distinct from SC-03's differential-form jump curvature unless an explicit map identifies their supports and charges.

## 5. Exact full EMK branch and two seam thresholds

Use the full carrier with W_full=I/4, reference zero, mu>0. For diagonal connection coordinates H_1=xR,H_2=yK,H_3=zRK the channel curvature coefficients are

\[
f=(xy-z,\ yz-x,\ zx-y),\quad
(F_{12},F_{23},F_{31})=(2 f_1 RK,-2 f_2 R,2 f_3K).
\]

By normalization the restricted field energy is E=1/2 ||f||²+mu/2 ||h||²-j·h. Put h=(0,0,z), z>=0. The independent affine source j=(0,0,(1+mu)z) produces stationarity. More precisely a prescribed source j_z determines z=j_z/(1+mu). On the full carrier the source is J=(0,0,(1+mu)z RK). Direct substitution in the first variation gives zero for all twelve coordinate directions.

The crucial Hessian calculation is on all twelve coordinates of H, in the orthonormal basis (I,R,K,RK) for each of the three slots. The full Hessian decomposes into eight scalar blocks 1+mu and two blocks:

\[
\begin{pmatrix}z^2+1+\mu&-3z\\-3z&z^2+1+\mu\end{pmatrix},\qquad
\begin{pmatrix}z^2+1+\mu&-z\\-z&z^2+1+\mu\end{pmatrix}.
\]

To verify, insert the three H slots in the second variation formula: in the first pair the variations are the R component of H_1 and K component of H_2, and in the second pair the K component of H_1 and R component of H_2. Diagonal terms in these slots are z² from the commutators, 1 from the frame term and mu from the reference stiffness; the off-diagonal terms are -3z and -z respectively, from the derivative and mixed-curvature terms combined. Other entries are the diagonal frame and reference stiffness. The Python certificate independently forms the full second derivative for every pair of matrix units, transforms into this basis, and checks every coefficient of the degree-at-most-two polynomial in z at the distinct nodes -1,0,1. Dependence on mu is exactly additive mu I in this orthonormal basis. Equality of degree-two polynomials at those three nodes is an exact proof of the identity for all real z.

The eight trivial modes and the second pair are strictly positive for z>=0, mu>0; z²-z+1+mu=(z-1/2)²+3/4+mu>0. The opposite mode of the first pair is also positive. Thus a single mode can become nonpositive:

\[
\boxed{\lambda_{\rm seam}=z^2-3z+1+\mu.}
\]

For mu=1 this is (z-1)(z-2). The entire twelve-coordinate carrier has one negative mode for 1<z<2, one null mode at each endpoint and twelve positive modes elsewhere. This is stronger than a stability result restricted to three diagonal coordinates. The action is an admitted constitutive choice; it is not a universal physical stability derivation.

On the three-coordinate restriction split the Hessian as follows. D=df/dh, W=I, C_curv has off-diagonal entries (-z,0,0) in the xy,xz,yz slots, respectively. Set u=(1,-1,0), v=(1,1,0). Then

\[
M=D^TD+\mu I+\tfrac z2 uu^T-\tfrac z2 vv^T,
\quad S=D^TD+\mu I+\tfrac z2 uu^T.
\]

S is positive definite. With a single adverse label (weight z/2, vector v) the exact threshold is

\[
\boxed{B(z)=\frac{z}{(z-1)^2+\mu}.}
\]

At z=0 the adverse term vanishes and B=0. For z>0, B>1 iff lambda_seam<0. On the full carrier a separate valid floor uses the positive corrections of both blocks and the adverse parts have rank at most two. The two thresholds in that representation are 3z/(z²+1+mu) and z/(z²+1+mu), the latter strictly below one. Both floor conventions give the same sign integer, not the same threshold eigenvalues. The original RH five-label packet is another representation with its own S,V; none of these model coefficients are transferred to it.

For mu=1 and z=3/2, lambda=-1/4, B=6/5 and k=1. At z=1,2 the strict count is zero, with a null mode. The threshold derivative of lambda is -1,+1 at the two crossings, giving

\[
\frac{dk}{dz}=\delta(z-1)-\delta(z-2)
\]

in distributions. Endpoints outside the unstable region can have the same integer despite a nontrivial intermediate history. For a dimensionless unit-mass clock adapter the unstable mode at z=3/2 has linear solutions exp(±t/2), while positive modes oscillate. The physical interpretation requires a calibrated mechanical or other energy and mass, not simply the algebraic parameter z. For mu>5/4 the unstable interval disappears because min_z lambda=mu-5/4. At mu=5/4 there is a tangency at z=3/2 without an index jump. Thus geometry alone does not select a universal critical source: the constitutive stiffness genuinely controls the phase diagram.

## 6. Independent information-loss test

Consider a different two-node scalar field, with positive base stiffness S=I+g dd^T and adverse source form 4 dd^T, d=(1,-1)^T. Here g is the statistical covariance of the declared scalar response under the chosen information view. The exact scalar stiffness eigenvalues are 1 and 1+2g-8. The adverse label gives B=8/(1+2g).

Declare four equally weighted observations -3,-1,1,3 and partition them into {-3,1} and {-1,3}. The full covariance is 5, recognized covariance is 1 and discarded covariance is 4. The full threshold B=8/11 is below one and the coarse threshold B=8/3 exceeds one. With fixed same adverse source, a purely metric reduction causes a stability-decision difference. Interpolate the pairing g(s)=5-4s, 0<=s<=1, for the exact crossing s=3/8; the difference-mode stiffness is 3-8s. This is an illustration on a declared response model. Coarse-graining cannot be identified with changing an actual mechanical spring without the constitutive calibration.

More generally if positive floors S_rec<=S_full and the same adverse source V,C is retained, then S_rec^-1>=S_full^-1 by conjugating by the square root of the smaller form and inverting its eigenvalues. Consequently B_rec>=B_full; min-max gives k_rec>=k_full. This comparison needs the identical source map and order on floors. It is not asserted for simultaneous changes of the curvature-dependent adverse term or arbitrary information metrics.

## 7. Emergence of physical equations in declared specializations

**Newton/mechanical specialization.** With a clock adapter t, a positive mass pairing M_mass and the action kinetic minus potential, variation of integral (1/2 <dot H,M_mass dot H>-E(H)) gives M_mass ddot H = J-d_H^dagger F-mu(H-H_ref). The boundary term vanishes for fixed endpoints by integration by parts. This is a Newton-type equation for generalized connection coordinates. Linearization around an equilibrium produces exactly the Hessian and index above. No primitive dimensionful time or mass constant is derived by the finite algebra.

**Maxwell-type Abelian specialization.** On a cochain complex D:C^0→C^1, C:C^1→C^2 with CD=0 choose F=C A, action 1/2 F^T W F-J^T A. First variation gives C^T W F=J and D^T J=0 by CD=0. Gauge shifts A↦A+Dphi preserve F; the source term respects them if current is conserved. The exact triangle certificate uses orientation D=[[-1,1,0],[0,-1,1],[1,0,-1]], C=[1,1,1]. For A=(1,1,1), W=1, F=3, J=(3,3,3); (3,3,2) fails. In a smooth commuting Abelian representation with a declared Lorentzian metric and compatible pairing, the same variation gives the standard sourced Maxwell equation d*F=*J with the chosen sign convention, and dF=0 by d²=0. The Lorentzian causal and dimensional calibration are additional hypotheses, not obtained from the Euclidean finite certificate.

**Quantum specialization.** The earlier [quantum seam flagship](QUANTUM_SEAM.md) gives the independently calibrated mixed-order probability law. Its carrier and Born interpretation remain separately justified inputs. The present classical Hessian index is not an energy spectrum of a quantum Hamiltonian, a Yang–Mills mass gap, or a quantized winding.

**Gravitational specialization remains open.** Einstein dynamics would require a four-dimensional spacetime/tangent or tetrad carrier, a Lorentzian pairing, connection/cut adapter, independent stress-energy source, and an action with the required geometric symmetries and conservation. Neither choosing an extra Lambda depth nor replacing the stress tensor with k supplies those data. H85 already specifies part of the connection-compatibility test. The field equation here has no derived Newton constant, speed of light, cosmological constant, or equivalence-principle limit.

## 8. Reproduction and falsification

[Implementation](seam_field.py) · [tests](test_seam_field.py) · [plan](examples/seam-field/plan.json) · [synthetic readings](examples/seam-field/readings.json) · [certificate](examples/seam-field/certificate.json).

```sh
python3.12 -B -m covariant check-field
python3.12 -B -m covariant field unstable
python3.12 -B -m covariant field information-loss
python3.12 -B -m covariant field full-emk
python3.12 -B -m unittest covariant.test_seam_field -v
```

Fifteen typed events, eleven admitted claims and four intentional nonadmissions: false index, wrong restricted source, wrong full source and nonconserved Abelian current. Tests verify exact full action derivatives via degree-four energy differences, the full Hessian polynomial identity, threshold crossings, information loss, passive covariance and rejection of a false rehashed report. Fixture observations are synthetic. The full-emk source packet is generated from the mathematical model to test replay; it is not independently observed hardware data.

The strongest testable next step is a calibrated analog of the curvature action with three independently accessible amplitudes and both source sweeps, measuring all stiffness modes, then comparing the predicted two critical points with alternative constitutive models at held-out controls. Because mu changes the critical points, it must be fixed before that comparison. Without selection of the energy, pairing, source, and physical calibration, no universal physical seam law follows from the structural EMK and RH identities alone.
