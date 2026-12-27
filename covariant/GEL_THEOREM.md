# Generalized Euler–Lambda seam dynamics (GEL-1–7)

27 December 2026 · Exact finite operator construction, counterexamples and typed IEL-1 verification.

**Central result.** A seam map is recoverable from its independently declared source probes, baseline and retained target responses exactly when the linear relations are respected and the source probes span the carrier. Its derivative is recoverable by a second linear problem. The resulting generator transformation contains a derivative term; compatible change of frame and genuine mixed transport obstruction can thereby be distinguished. A common scalar exponential across every derivative layer requires additional structure, classified in [the TVSP companion](SEAM_THEOREM.md).

## Source recovery and construction domain

The following immutable inputs distinguish the earlier work from this continuation.

| Source | Formula retained |
| --- | --- |
| [RKF F00-E](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorems/foundation/F00E_NATIVE_EULER_FROM_IOTA_COMPLEX.md), [F00-G](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorems/foundation/F00G_NATIVE_LOGARITHM_AND_POWERS.md) | Cut-complex field, central quarter-turn, factorial exponential with unit derivative, positive radial logarithm. F00-E explicitly leaves the fundamental period for a later normalization. |
| [Generalized Euler GE1](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/generalized-euler-evolution/THEOREM.md), [GE2](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/generalized-euler-evolution/GE2_CLOCK_FREE_RECOGNITION_GENERATOR.md) | Character-module generator and its domain; rational record refinement, symmetric averaging, memory and heat generator. |
| [GE3](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/generalized-euler-evolution/GE3_RETURNING_MEMORY.md), [GE4](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/generalized-euler-evolution/GE4_MINIMAL_OBSERVER_MEMORY.md) | Returning complementary channels and minimal observable memory. |
| [RKF T24](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/24_clock_free_recognition_seam_cut_calculus.md), [RRC guide](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/RECOGNITION_RESIDUE_CALCULUS.md) | Four cut corners, generated composition residue, independently declared compensation ledger. |
| [RKF T55](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/55_generalized_euler_emk_dock_theorem.md) | EMK phase–seam channel exchange, mixed bracket, two different gradings, declared lawful motion before residual testing. |
| [H258 return, §1](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-generalized-euler-return/return.tex), [source map](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-generalized-euler-return/SOURCE_MAP.md) | Original phase product with integer seam charges and separate real scale/cost and winding. |
| [Public vault operator exponential](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/verified/vault-latex/operator_exponential/main.tex), [phase-seam configuration](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/verified/vault-latex/clock_free/sections/03_phase_seam_configuration.tex), [memory holonomy](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/verified/vault-latex/clock_free/sections/03_phase_seam_holonomy.tex) | Anticommuting real generators, nonlinear phase/seam carrier, visible return with nonzero retained memory. |

The H258 source map identifies earlier private manuscript hashes by prefixes 5de3037805ef, acae54f2d599, b23fa1fb3e49 and dd22d632e5e9. GE1 has a [public pinned source audit](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/generalized-euler-evolution/SOURCE_AUDIT.md). This continuation uses the public extracts and audits. The private original manuscripts were not retrieved or republished.

### Primitive carrier

Use a typed family of finite cut-complex operator carriers V_n with decompositions P_n+Q_n=I, positive pairings, duals, oriented compass, and retained ordered arrows. An optional real coordinate representation suffices for the rational implementation; central iota can be represented by a real doubled carrier. Layer n denotes a declared operator carrier, with no identification of n with clock time. A parameter x is an independent dimensionless coordinate along a differentiable family of event arrows, when such a family is available. All finite arrow results use only ordered composition. An elapsed-time interpretation needs an independent adapter.

For passive changes T_n of coordinates use vectors v↦T_n v, covectors l↦l T_n^{-1}, metric H_n↦T_n^{-T} H_n T_n^{-1}, projector P_n↦T_n P_n T_n^{-1}, and transport U:m→n ↦T_n U T_m^{-1}. This transports both cut corners and the observer, preserving pairing and source history. Hold the original committed history separately; a new representation receives its own commitment. For a complex carrier replace transpose by adjoint. The implemented rational examples are finite real representatives in bases adapted to the cut, with fixed Euclidean input pairing where appropriate; arbitrary physical carrier selection is outside this construction.

## GEL-1 · Generator covariance

Let X(x) and Y(x) be full-rank square frames of source and receiving solutions, with X'=G_0 X, Y'=G_1 Y. A seam S relates the two by Y=S X. The product rule gives

\[
S'=G_1 S-SG_0,\qquad G_1=S G_0S^{-1}+S'S^{-1}.
\]

Conversely this equation and Y(x_0)=S(x_0)X(x_0) imply Y=SX by uniqueness of the finite linear initial-value problem for continuous generators. For completeness, on a compact interval with norm bound M the difference with zero initial value satisfies an integral inequality. Iterating the integral n times bounds the difference by its supremum times (M|x-x_0|)^n/n!, tending to zero. A local solution is given by the convergent ordered integral series, bounded by the ordinary exponential majorant. No time primitive is needed for this parameter-based result.

For rectangular or singular seams the intertwining equation before inversion survives, but it need not determine an upper generator on directions outside the image. Apply the rank theorem below.

For a sheet change T(x), the generator becomes TGT^{-1}+T'T^{-1}. Hence the defect K=S'+SG_0-G_1S changes to T_1 K T_0^{-1} by direct substitution. Vanishing and rank are coordinate-independent. A change in a generator alone is insufficient to establish physical change. For example G_0=0, S=I+xN, N^2=0, gives G_1=N. The connection term is exactly the generator in the new frame.

## GEL-2 · Deriving seams from retained recognition residue

### Reconstruction and obstruction

Declare a baseline B:V_0→V_1 and a source probe matrix X before evaluation, using all retained source and complementary coordinates. Obtain target packets Y independently. The vector recognition difference in this declared representation is E=Y-BX. This is a vector-valued adapter to the public recognition calculus; it is distinct from T24's form-valued residual. A linear seam consistent with those packets must obey

\[
(S-B)X=E.
\]

**Theorem.** A solution exists iff ker X⊆ker E. If rank X=d=dim V_0 it is unique; with any right inverse X^+,
\[
\boxed{S=B+EX^+.}
\]
If rank X=r<d, all solutions are S_0+L with L vanishing on im X, an affine family of dimension (d-r)dim V_1. At least d-r additional independent full output packets are necessary and sufficient to recover a general seam. For equal carrier dimensions invertibility is a separate rank test.

**Proof.** A relation Xc=0 requires Ec=0. Conversely define D(Xc)=Ec, well-defined by the relation condition, and extend D linearly from im X to V_0. Then S=B+D. The space of differences consists of arbitrary maps on V_0/im X. A choice of d independent columns gives a basis when r=d, proves uniqueness and gives the displayed expression; any right inverse gives the same result. Each new full independent source packet contributes at most one source dimension, and completing a basis attains the bound. For incomplete output channels, the measured map itself may be unidentified; the finite Covariant IEL probe-observability theorem supplies independent complementary readings before applying this result.

The rational verifier returns a linear relation witness c with Xc=0, Ec≠0 when inconsistent, or invisible covectors when underdetermined. For X=(1,0)^T the identity and shear [[1,1],[0,1]] agree exactly. No rule based on that single packet can choose the actual seam.

If X,Y are differentiable, repeat recovery using S'X=Y'-SX'. In the full-rank case this derives S', so independently declared G_0,G_1 can be compared against their compatibility defect. This is an inverse identification theorem with externally supplied paired observations, not a selection law for the universe's source responses. A retrospective baseline may not be used as evidence of closure.

### Generated rather than fitted residue

For two full transports U,V and a cut P with Q=I-P, the exact composition identity is

\[
PVUP=PVPUP+PVQUP.
\]

It is obtained by inserting I=P+Q. The second term is the T24 J_V C_U channel. It must be retained even when both visible corners are identities. With P=diag(1,0), U=[[1,0],[1,1]], V=[[1,1],[0,1]], both visible diagonal readings are 1 but the composed reading is 2. The generated residue is exactly 1. Hence the visible-only seam cannot be recovered from those two visible corners. Full probe recovery recovers both arrows and computes the residue.

The zero-reading specialization takes PUP on the visible carrier. It respects ordered composition whenever each retained arrow preserves both cut channels (or the relevant cross term vanishes for that composition). For cut-compatible generators and seams it also commutes with the derivative and exponential by blockwise application of products and sums. Under this condition pi_0(Construct(U,V))=Construct_0(pi_0(U),pi_0(V)). In the mixed case the explicit cross term is the obstruction; retaining the complement gives the full construction and then a well-defined projection. A vanishing particular cross term does not prove all subsequent histories cut-compatible.

## GEL-3 · Exponential change, necessary conditions

On the finite carrier the ordered evolution is U(x,y). For a constant generator G, the native factorial series gives U(x,y)=Exp_Sigma((x-y)G). If G(x) commutes pairwise throughout the interval, differentiation of the series for Exp_Sigma(integral G) proves the variable-generator formula. General continuous noncommuting G requires the ordered integral expansion from GEL-1. A fixed-generator exponential U(x,0)=Exp_Sigma(xA) on the whole carrier for all x forces G(x)=A by differentiation and invertibility. Equality at one endpoint cannot establish that identity.

Across a seam S, compatibility yields U_1(x,y)S(y)=S(x)U_0(x,y) by the same uniqueness argument. The recovered seam can be an arbitrary invertible operator admitted by the data. A real matrix logarithm may not exist (a negative scalar on a one-dimensional real carrier is an example), and where it exists the generator need not be unique (I is both Exp(0) and a full rotation).

For a scalar nonzero directional response A_n=Y^(n) there is an exact path formula with G_n=A_(n+1)/A_n on an interval containing no relevant zero:
\[
\frac{R_{n+1}(x)}{R_n(x)}
=\operatorname{Exp}_\Sigma\left(\int_0^x (G_{n+1}-G_n)(s)\,ds\right).
\]
This follows by differentiating the positive normalized ratio's logarithm. A common multiplier on all layers and the full interval is equivalent to depth-independent G_(n+1)-G_n. [The companion proof](SEAM_THEOREM.md) classifies exactly when this happens in an admitted scalar family, including a failure within the same TVSP source. The generator scale can change with the layer while the scalar native exponential retains its unit normalization.

## GEL-4 · The recovered original Euler sectors and EMK bracket

The public vault formula assumes R^2=-I, K^2=I, RK=-KR. In the admitted real two-channel representation set A=aR+bK and delta=b²-a². Then A²=delta I. Grouping the absolutely convergent factorial series into even and odd terms gives

\[
\boxed{\operatorname{Exp}_\Sigma(xA)=C_\delta(x)I+S_\delta(x)A},\quad
C_\delta=\sum_{j\ge0}\frac{\delta^j x^{2j}}{(2j)!},\quad
S_\delta=\sum_{j\ge0}\frac{\delta^j x^{2j+1}}{(2j+1)!}.
\]

Termwise differentiation gives C'=delta S, S'=C and C²-delta S²=1 using the initial values. Circular (delta<0), hyperbolic (delta>0) and nilpotent (delta=0, exactly I+xA) therefore share a single entire series. These are distinct sectors of one admitted generator representation, not separate definitions of the scalar constant e. If the recovered generator contains a scalar part cI, the additional factor is Exp_Sigma(cx). A general recovered generator also has an RK-component and requires its own square or polynomial identity.

T55 uses a different, complex exchange generator D=alpha R+iota beta K. Central iota gives [alpha R,iota beta K]=2 iota alpha beta RK. The real formula above and T55's complex generator must not be interchanged. To see the T55 exchange, write a cut-complex state M=P+iota Q with real P,Q. Then [M,D]=alpha[P,R]+beta[K,Q]+iota(alpha[Q,R]+beta[P,K]). Thus the R channel rotates each component by commutator and the K channel exchanges them. The first mixed bracket is supplied by the anticommutation identity, not an empirical curvature estimate.

In the code the exact partial series terminates at degree n, verified against the even/odd sum. The induced infinity norm of xA is at most L=|x|(|a|+|b|). When L<n+2, the remainder in every matrix entry is at most L^(n+1)/((n+1)!(1-L/(n+2))) by a geometric majorant. For A²=0 the remainder is exactly zero. No transcendental matrix entries are asserted equal to their finite rational approximants.

## GEL-5 · Curvature between layers

In a finite rectangle recover the four maps independently from prepared source and measured target probes. Along lower/upper layers let U_0,U_1 be the maps; let S_0,S_1 be the crossing at the two ends. The two routes differ by

\[
F=S_1 U_0-U_1 S_0,\qquad H=(U_1 S_0)^{-1}S_1 U_0.
\]

When the maps are invertible, F=0 iff H=I. Under passive coordinate changes at vertices, F transforms by the target and inverse source frame, and H by conjugacy at the source. The proof is direct cancellation; rank and flatness survive. Ordered paths remain recorded even if H=I.

For differentiable families U_j(x+h,x)=I+hG_j(x)+o(h) and S(x+h)=S(x)+hS'(x)+o(h), the first-order defect is h(S'+SG_0-G_1S)+o(h). This connects the finite mixed curvature to GEL-1. It is a mixed discrete/continuous transport identity. Its identification with a physical metric curvature needs a specified connection and calibration. With constant noncommuting generators, an ordered commutator loop Exp(hA)Exp(hB)Exp(-hA)Exp(-hB) has second-order term h²[A,B], by multiplying the four factorial expansions through order 2. The finite remainder is O(h³) on bounded h. In the EMK real sector [R,K]=2RK. No quantization of generic EMK curvature follows from phase periodicity.

## GEL-6 · Rational construction, e, pi and winding

The native unit equation f'=f, f(0)=1 selects f(x)=Exp_Sigma(x) using the earlier factorial series. Once the completed real cut field is identified with the real chart, e=Exp_Sigma(1). If the generator is a multiple c then its real unit-step multiplier is e^c. Changing units or generator changes this multiplier and does not require changing the unit exponential itself. A circular generator with angular calibration omega has period 2pi/|omega| when omega≠0. Pi belongs to the period normalization in that chart. This stage does not assert a new derivation of numerical physical constants from raw seam data.

For e, sum n! inverses through n=N. Its remaining positive tail is at most 1/((N+1)!(1-1/(N+2))). These are shrinking rational brackets. If e=a/b were rational, choose N≥max(b,2). The positive number N!(e-sum) would be an integer strictly below 1, a contradiction.

For pi use the real circular chart with pi normalized as the positive half-turn. The tangent addition law gives pi=16 atan(1/5)-4 atan(1/239): tan(2 atan(1/5))=5/12, tan(4 atan(1/5))=120/119; subtracting atan(1/239) gives tangent 1 and the angle lies in the first quadrant. Integrating the finite geometric identity for 1/(1+x²) gives alternating rational bounds for atan(q), 0<q<1, with the next term as error. Subtraction uses opposite interval endpoints. These brackets shrink to pi. Irrationality in the real chart follows by the classical elementary integral argument: assume pi=a/b positive integers; let f(x)=x^n(a-bx)^n/n!, F=f-f''+f^(4)-... until degree exhausted. All endpoint derivatives are integers since the polynomial coefficients below degree n vanish and k!/n! is integral for k≥n; f(pi-x)=f(x). F''+F=f, so integration of (F' sin x-F cos x)' gives integral_0^pi f sin x=F(pi)+F(0), an integer. The integral is positive and at most pi times a fixed constant to the power n divided by n!, hence less than 1 for large n. Contradiction. This uses the usual sine and half-turn normalization in the completed field. Transcendence of e and pi is a stronger classical result and is not reproved here.

Rational and irrational numbers are both dense on the real line; irrationality is not a topological crossing criterion. Integers can be retained as a separate seam charge. The older H258 generalized Euler expression is

\[
Z_N=\operatorname{Exp}_\Sigma\left(\sum_{j\le N}(\sigma_j-c_j)\right)
\operatorname{Exp}_\Sigma\left(\iota_\Sigma\sum_{j\le N}(\phi_j+\pi\kappa_j/2)\right).
\]

For phase-only integer quarter-turns, the full record retains total q=sum kappa_j, winding floor(q/4) and remainder q mod 4. The terminal turn is R^(q mod 4). The histories q=0,4,-4 give the same visible identity and different winding. A half-turn q=2 gives -I. This proves a concrete seam information loss under scalar phase projection. The public H258 absolute-convergence condition and its distinction between visible convergence and a converging lift remain in force. The vault phase-seam carrier has additional discrete, nonlinear and memory coordinates, which are not erased by this integer model.

## GEL-7 · Typed replay and controls

[gel.py](gel.py) implements exact rational recovery, square curvature, cut composition, matrix series enclosures and integer winding. [test_gel.py](test_gel.py) tests the derived law and negative controls. [Plan](examples/gel/plan.json), [observations](examples/gel/readings.json), [certificate](examples/gel/certificate.json) bind twenty synthetic comparisons. The plan is separate from responses and includes the baseline, source probes, declared generator jets where relevant, and numerical order. No observational independence or preregistration date follows from a hash alone.

Run Python 3.12 from the repository root.

```sh
python3.12 -B -m covariant check-gel
python3.12 -B -m covariant gel curved-square
python3.12 -B -m covariant gel return-from-memory
python3.12 -B -m unittest covariant.test_gel -v
python3.12 -B -m covariant build covariant/examples/gel/plan.json covariant/examples/gel/readings.json new-gel
python3.12 -B -m covariant verify covariant/examples/gel/plan.json new-gel --head 00b56e110f656d0f485fd384c5475e354d294b2d68572a00f96befe92617c587
```

The plan and every full report are committed by the unchanged IEL core. Typed replay regenerates all results including negative decisions, rejecting a false mathematically positive report even when the original hash chain is valid. The certificate records stable verdicts and the head; detailed witnesses can be regenerated with the case command. All twenty events replay, with fifteen certifying their respective claims and five intentionally noncertifying (insufficiency, inconsistency, singularity, generator obstruction and nonflat square). A proved cut-composition identity is compatible with nonzero residue; a flat-square claim is falsified by nonzero curvature. A proved series enclosure is not exact equality to a finite approximation. In the original state convention I=42, E=40 and theta=20 count the synthetic journal protocol and have no physical units. Preserve the plan, evidence and anchor externally; record authenticity and experiment calibration are separate.

**Open obligations.** Universal native selection of seams without source/target evidence, a proof that every physical Lambda carrier satisfies the admitted hypotheses, selection of frequency/scale and independent experimental validation remain undetermined. The recovery theorem and curvature identity are exact finite operator results related to standard linear identification and connection covariance. Their integration with T24, TVSP, the vault Euler sector and the typed IEL history is the milestone.
