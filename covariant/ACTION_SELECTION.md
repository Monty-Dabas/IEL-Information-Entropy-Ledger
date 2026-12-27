# Native recognition-cost selection and EMK seam bifurcation

27 December 2026 · Continuation of [GEL](GEL_THEOREM.md) and [seam field dynamics](SEAM_FIELD.md).

**Result.** A normalized information cost satisfying an exact recognition/conditional-mean ledger is uniquely quadratic on its admitted linear carrier. Covariance, cut symmetry and local information normalization alone do not select it. The selected quadratic EMK field action then has an exactly solvable symmetry-breaking branch, strict local minima on the full twelve-coordinate connection and two measurable source thresholds. A nonlinear competing action gives distinct calibrated source and stiffness predictions while preserving the earlier structural invariances.

## 1. Source audit and the remaining selection problem

Retain the positive-pairing curvature action, full EMK connection and explicit source from [SEAM_FIELD](SEAM_FIELD.md). The following existing sources separate earlier conditional selections from this continuation.

- [CID-1/QTH-1 corrected](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/curvature-information-duality-corrected/README.md) proves the classical covariance ledger as an exact between/within-block identity. It treats quantum measurement discard separately. It does not select a nonlinear physical action.
- [EMK-C1](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/emk-ugd-algebra/CONNECTION_CALCULUS.md) supplies the noncommuting direction frame, full curvature, gauge covariance and observer descent. It leaves source selection open.
- [AGD-1](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-action-geometry-dynamics/THEOREM.md) derives a geometry generator from an inherited selected cut action and explicit quantization contract. It explicitly retains those choices as assumptions.
- [Native area-weighted cut action](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-area-weighted-cut-action/THEOREM.md) and [native UGD propagation action](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/ugd-kahler-propagation/NATIVE_PROPAGATION_ACTION.md) give additional declared action constructions; these are retained as separate sectors.
- [H21 conformal information metric](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-conformal-information-metric/THEOREM.md) obtains a selected Gaussian-state information metric, not a gravitational kinetic action.
- [H201 interaction-sector selector gap](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-interaction-sector-selector-gap/THEOREM.md) already exhibits distinct physical interaction germs sharing incident cut traces and even an extra minimal-norm condition. No assumption of universal action selection from trace equality is made here.
- [Native interaction and lawful cuts](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/uncut-cut-measurement/NATIVE_INTERACTION_AND_LAWFUL_CUTS.md) preserves full source and complementary channels under explicit interaction and observation contracts.

The new question is whether promoting the already proved *classical recognition-cost ledger* into a constitutive law for curvature cost forces the selected field action. It does, subject to the stated normalization and independence of the field-potential sectors.

## 2. ASC-1 · Unique cost from the exact recognition ledger

Let V be a finite real response-packet carrier with positive information pairing W. The carrier contains the full curvature packet and all complementary channels. Under passive coordinate transformations transport W and the packet together. Let c:V→R be an even cost, c(0)=0 and twice differentiable at zero, normalized by

\[
c(x)=\tfrac12\langle x,x\rangle_W+o(\|x\|^2) \quad(x\to0).
\]

Impose the following **constitutive recognition-cost condition** on every finite probability packet X and every finite observation partition O:

\[
\mathbb E[c(X)]=\mathbb E[c(\mathbb E[X|O])]
                 +\mathbb E[c(X-\mathbb E[X|O])].
\]

CID-1 supplies exactly this identity for quadratic covariance-related costs. The new condition is that the physical curvature cost itself obeys the same ledger for every such packet, not just that its local metric obeys total covariance.

**Selection theorem.** These hypotheses force

\[
\boxed{c(x)=\tfrac12\langle x,x\rangle_W\quad\text{for all }x.}
\]

**Proof.** Use two equal-weight outcomes x+y and x-y and the one-block partition. Evenness gives
\[
c(x+y)+c(x-y)=2c(x)+2c(y).
\]
Set y=x to obtain c(2x)=4c(x). Iterating gives c(x)=4^n c(x/2^n). Substitute the fixed information normalization near zero and pass to the limit; the scaled remainder tends to zero by the little-o definition. Hence c is the indicated quadratic form. Conversely, expand the squared norm of X=m+(X-m), where m is its conditional mean. The mixed expectation vanishes conditionally, yielding the full ledger. No global radial symmetry, primitive clock, Hilbert-space completion or differential field equation was assumed.

A separate route for radial costs c(x)=phi(q(x)), q(x)=<x,x>_W/2, is independent scalar-energy additivity phi(a+b)=phi(a)+phi(b) for every a,b>=0 together with phi(q)/q→1 at zero. Since phi(q)=n phi(q/n), this also forces phi(q)=q. Orthogonal independent copies must really be independent for this condition; a sum of interacting curvature channels cannot be separated before composing their source.

Applying the selection to the full curvature packet gives precisely the quadratic curvature term of SEAM_FIELD. If the reference term satisfies an analogous independently normalized ledger on the connection carrier and the source coupling is independently required to be affine, the selected action is

\[
E(H)=\tfrac12\|F(H)\|_W^2+
\tfrac\mu2\|H-H_{ref}\|^2-\langle J,H-H_{ref}\rangle
\]

up to an irrelevant additive constant, **within the class of sums of those three declared sectors**. The field equation d_H^dagger F+mu(H-H_ref)=J follows as before. Mixed curvature is constructed before evaluating the cost. The source and two pairings, sector separation, affine source law and the constitutive validity of the ledger are not determined merely by the structural identity. The result is not uniqueness across all invariant actions.

## 3. ASC-2 · Explicit nonuniqueness and falsification

Let q=||F||_W²/2 and consider phi_gamma(q)=q+gamma q², gamma>=0. This action is smooth, nonnegative, has the same quadratic weak-curvature normalization and the same passive and cut invariances. It therefore gives a counterexample to uniqueness from those weaker hypotheses. Orthogonal scalar additivity fails by 2 gamma a b. In the two-point recognition ledger take a=q(x), b=q(y), d=<x,y>_W. The defect of the averaged cost minus mean cost and residual cost is exactly

\[
\boxed{\gamma(2ab+d^2)}.
\]

Direct expansion of q(x±y)=a+b±d proves the formula. For nonzero x,y, positive W and gamma>0 it is strictly positive. The code verifies the identity with off-diagonal positive information pairings. Independent-copy additivity implemented as a sum of separate nonlinear costs would not by itself imply that one scalar function of the total norm has the required property. The full two-point ledger is the stronger condition used here.

Even finitely many exact calibrations cannot select an unrestricted analytic action. For calibrated nonnegative curvature energies q_i and epsilon>0, add

\[
p(q)=\epsilon q^4\prod_i(q-q_i)^4.
\]

The action, first derivative and second derivative are unchanged at every q_i and at zero. The weak-field normalization, covariance, cut symmetry and nonnegative energy survive for q>=0. For q>max(q_i,0) the perturbation and its first two derivatives are strictly positive, by differentiating the product of positive increasing factors there. One concrete rational example uses q_i=1,2, epsilon=1/1000, heldout q=3. The heldout energy differs by 162/125, its slope by 1188/125 and its second derivative by 1566/25. Thus even calibration of the local stiffness does not prove the action unique. The exact added recognition-cost condition provides an independent mathematical restriction rather than fitting those finite measurements.

## 4. ASC-3 · The curvature action has an explicit new phase after the seam

Use SEAM_FIELD's unit reference stiffness, full three-slot real EMK connection with W_full=I/4, and source J=(0,0,j RK). In the cut-compatible diagonal coordinates H=(xR,yK,zRK) the selected action is

\[
E(x,y,z)=\tfrac12 x^2y^2+\tfrac12(z^2+2)(x^2+y^2)-3zxy+z^2-jz.
\]

Expanding the three squared curvature coefficients proves the identity. The symmetric (zero-order-parameter) solution is x=y=0,z=j/2. Its adverse stiffness is (z-1)(z-2), hence the source thresholds are j=2 and j=4. We now solve the other branches, rather than merely reporting instability.

The stationarity equations on x=y=r reduce to

\[
r(r^2+z^2-3z+2)=0,\qquad j=2z+r^2(2z-3).
\]

For r nonzero this gives

\[
\boxed{r_{\pm}=\pm\sqrt{(z-1)(2-z)},\qquad
 j=2z+(z-1)(2-z)(2z-3).}
\]

This branch exists for 1<z<2. With y=z-3/2, write j=3+(5/2)y-2y^3. Its derivative is 5/2-6y²>=1 throughout the interval. Thus every 2<j<4 selects a unique z and exactly two signed broken diagonal configurations. The source distinguishes their shared magnitude, while the symmetry of the action permits both signs. It provides no deterministic branch choice without initial history or a perturbation.

### Global diagonal-sector minimum and full local stability

For j>0, a configuration at negative z is improved by changing z to -z and flipping the sign of one of x,y (the curvature part is unchanged; the linear source decreases). For z>=0 and p=xy, use x²+y²>=2|p|. If p<0, all xy terms are nonnegative relative to x=y=0. If p>=0, equality in the lower bound occurs at x=y=±sqrt(p). Minimizing over p>=0 gives p=max(0,-(z-1)(z-2)). After this minimization the effective energy is

\[
E_j(z)=z^2-jz-\tfrac12[\max(0,-(z-1)(z-2))]^2.
\]

Its derivative is 2z-j outside (1,2), and j_branch(z)-j inside. These derivative functions join continuously at 1,2 and are strictly increasing throughout z>=0. The effective energy is coercive. For 2<j<4 the unique minimizing z lies inside (1,2), and the two signed branches are global minima **of the diagonal sector**.

They are also stationary in the full twelve-coordinate connection: for diagonal H_i=h_i G_i, each F_ij is a multiple of the remaining basis element G_k. In the first variation, the bracket with G_j has a G_k component only from the G_i component of the varied slot (central and other basis components are orthogonal to G_k). The frame-subtraction term likewise selects only G_k in slot k. The reference and source terms select only the declared diagonal coordinates. Thus all complementary first variations vanish identically, and stationarity of the three-coordinate restriction is full stationarity. The full Hessian in the orthonormal (I,R,K,RK) basis of each slot splits into three scalar blocks 2 and four other blocks. The diagonal tangent block is

\[
\begin{pmatrix}
r^2+z^2+2&2r^2-3z&r(2z-3)\\
2r^2-3z&r^2+z^2+2&r(2z-3)\\
r(2z-3)&r(2z-3)&2r^2+2
\end{pmatrix}.
\]

The complementary blocks are
\[
\begin{pmatrix}z^2+2&-r^2-z\\-r^2-z&z^2+2\end{pmatrix},\quad
\begin{pmatrix}r^2+2&-r(z+1)\\-r(z+1)&r^2+2\end{pmatrix},\quad
\begin{pmatrix}r^2+2&r(3-z)\\r(3-z)&r^2+2\end{pmatrix}.
\]
These identities follow by applying the full second variation to each pair of normalized EMK basis directions. Independently the certificate forms the full Hessian in matrix-unit coordinates, transfers it to the EMK basis, and checks every polynomial coefficient: the entries have total degree at most two in r,z; evaluations at (0,0),(±1,0),(0,±1),(1,1) uniquely determine the six coefficients.

For p=r²=(z-1)(2-z) between 0 and 1/4, the antisymmetric xy vector has eigenvalue z²+2-p+3z>0. The remaining two-dimensional tangent block in symmetric xy and z coordinates has upper diagonal 2p>0 and determinant 2p[2(1+p)-(2z-3)²]>0. In the three complementary blocks the off-diagonal magnitudes are at most 9/4, 3/2, and 1 respectively, strictly less than their respective diagonals (at least 3,2,2). Thus the entire Hessian is positive definite: both branches are strict local minima in the full connection carrier for every source 2<j<4. Global minimality on the unrestricted twelve-coordinate carrier is not claimed.

At the midpoint j=3 the symmetric state (0,0,3/2) has full inertia (11 positive,0 zero,1 negative). The two new states are

\[
\boxed{(x,y,z)=(\pm1/2,\pm1/2,3/2)}
\]

with corresponding signs and full inertia (12,0,0). Energies are -9/4 and -73/32 respectively, so the energy difference along the fixed-z connection path between each minimum and the central saddle is exactly 1/32. This supplies a specific barrier along an explicit path; it is not a proof of the minimum barrier over every possible unrestricted path. Near j=2, let z=1+u; then j-2=u+3u²-2u³ and r²=u-u². The branch amplitude therefore grows as sqrt(j-2) to leading order. Similarly it vanishes as sqrt(4-j) at the upper threshold. This observable distinguishes the two regimes in the selected model. A clock adapter and dynamics are needed to predict which minimum is reached, the switching time or fluctuations.

## 5. ASC-4 · A competing physical prediction with heldout source

For the quartic alternative curvature energy phi_gamma(q), take the symmetric branch H=(0,0,zRK), q=z²/2. The external source and adverse full stiffness are

\[
\boxed{j_\gamma(z)=(1+\mu+\gamma z^2)z,\qquad
 \lambda_\gamma(z)=\mu+(1+\gamma z^2)(z^2-3z+1).}
\]

The derivative follows from the radial chain rule and the old unit curvature Hessian; the full Hessian receives factor 1+gamma z² on the curvature Hessian plus 2gamma dq⊗dq. The additional term affects the H_3 RK direction only. The other full modes remain the old channel blocks with their curvature contribution multiplied by that factor, verified by exact coordinate reconstruction in action_selection.py. In particular gamma=1/4 at z=3/2, mu=1 gives stiffness -61/64 instead of -1/4. The two thresholds move; for gamma=1/4, lambda(4/5)>0, lambda(1)<0, lambda(2)<0, lambda(5/2)>0. Exactly two positive roots follow by strict convexity of z²-3z+1+1/(1+z²/4): the second derivative of the inverse term is bounded below by -1/2, so the sum has positive second derivative. Thus both roots are bracketed without approximate root fitting.

At the same externally imposed source j=9/4, mu=1, the quadratic symmetric branch gives z=9/8, while gamma=1/4 gives z=1. Both response functions are strictly increasing for z>=0. At z=1 the quartic action has negative stiffness -1/4, whereas at z=9/8 the quadratic one has -7/64. These are predictions for the constrained symmetric stationary branches; both can be unstable under unconstrained perturbations. A controlled experiment must prepare or hold the symmetric branch when estimating its stiffness, or measure the full emerging branch separately.

For an actual source-response test, fix mu before evaluation from the weak-field slope 1+mu. In the quartic family a single nonzero source calibration gives gamma=(j/z-1-mu)/z². For calibration (z,j)=(1,9/4), mu=1 gives gamma=1/4. The heldout z=3/2 then predicts j=123/32; the purely quadratic law gives j=3 at that z. The difference is 27/32. This is a proposed distinguishing measurement from two constitutive hypotheses, not an already observed new physical effect. At finite experimental resolution all controls, uncertainty, calibration independence and the mapping to actual physical units must be retained. A positive result would discriminate these models, not all possible analytic actions (ASC-2).

## 6. Typed certificates and application path

[Implementation](action_selection.py) · [tests](test_action_selection.py) · [plan](examples/action-selection/plan.json) · [readings](examples/action-selection/readings.json) · [certificate](examples/action-selection/certificate.json).

```sh
python3.12 -B -m covariant check-action
python3.12 -B -m covariant action positive
python3.12 -B -m covariant action negative
python3.12 -B -m covariant action finite-calibration-blindness
python3.12 -B -m covariant action heldout-pass
python3.12 -B -m unittest covariant.test_action_selection -v
```

Sixteen synthetic events include eleven admitted claims and five intentional nonadmissions. Exact controls verify recognition-cost defect, radial Hessian reconstruction, hidden-action calibration blindness, full polynomial Hessian on the broken branch, midpoint energies, heldout mismatch and rehashed false admission. The original profiles remain byte-for-byte frozen. A successful record replay does not certify independently acquired field evidence. A concrete technology use is an action-verification gate for system identification: retain normalization, assumptions and training points, return a proof of nonuniqueness when available, and predeclare an independently measured source/stiffness prediction. This can connect to quantum or material-response experiments once their physical source/observation adapters are calibrated. No existing physical source law, NRQC hardware or Einstein field equation has been modified.

**Remaining selection gate.** Establish from native physical principles or independent measurements that the curvature action cost obeys ASC-1's exact loss/retention ledger on admissible physical packets, with the required sector separation and pairings. Without that condition the stronger uniqueness claim is mathematically false. Under it the quadratic field-cost part is forced, and the entire selected branch has the exact bifurcation above.
