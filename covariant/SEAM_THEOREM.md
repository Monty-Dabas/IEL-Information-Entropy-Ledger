# Exact scalar exponential crossing and TVSP classification

27 December 2026 · Companion to [GEL-1–7](GEL_THEOREM.md).

## 1. Carrier and all-depth theorem

Use the directional tower of [TLM](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-tvsp-lambda-matrices/THEOREM.md) and [TET](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/native-tvsp-exponential-transport/THEOREM.md). The response fibre is flat in the source frame. For a selected scalar response f take L_1=f, L_(j+1)=nabla L_j and on an affine geodesic with parallel direction W define

\[
A_n=L_{n+2}(\dot\gamma,\ldots,\dot\gamma,W).
\]

There are n tangent slots and one W slot. The derivative slot is inserted first. Parallelism and the tensor product rule give A_(n+1)=dA_n/dt. Write Y=A_0. This operation is a specific observer contraction of the full tensor family. The source, cut, parallel slots and dual calibration must remain in the contract. A passive frame change transports all the inputs and preserves each contraction. Arbitrary independent higher tensors, nonparallel slots and nonlinear changes of affine parameter do not automatically obey this derivative recurrence.

Let Y be smooth on a connected open interval containing 0, with Y and Y' nonzero there and Y''(0)≠0. Define R_n=Y^(n)(t)/Y^(n)(0) on nonzero reference layers. The claimed normalized law is a positive common ratio rho(t) between successive R_n for every n≥0, with all R_n nonzero. Set alpha=Y'(0)/Y(0), beta=Y''(0)/Y'(0)-alpha.

**Theorem.** The three-layer identity R_2 R_0=R_1² throughout the interval is equivalent to the following solution on that interval,

\[
Y(t)=Y(0)\begin{cases}
\operatorname{Exp}_\Sigma(\alpha t),&\beta=0,\\
(1-\beta t)^{-\alpha/\beta},&\beta\ne0.
\end{cases}
\]

The factor 1-beta t is positive on the connected regular interval. The complete normalized law holds precisely if additionally alpha+j beta≠0 at every integer j≥0. The positive common multiplier is rho(t)=1/(1-beta t), including rho=1 at beta=0.

**Proof.** Rearrange the three-layer identity as YY''/(Y')²=1+beta/alpha. Put q=Y'/Y. Then q'=beta q²/alpha, so (1/q)'=-beta/alpha and q=alpha/(1-beta t). Integration by the positive native radial logarithm gives the solution. Nonvanishing and smoothness exclude a pole on the regular connected interval. Inductively,

\[
Y^{(n)}=Y\frac{\prod_{j=0}^{n-1}(\alpha+j\beta)}{(1-\beta t)^n}.
\]

Differentiating the displayed expression proves the next step. A zero factor terminates the tower, invalidating all-depth division. Otherwise R_n=(Y/Y(0))(1-beta t)^(-n). Conversely the all-depth law implies the three-layer identity.

**Strong odd law.** The earlier square-root crossing is the special case beta=2alpha. With tau=(1/2) Log_Sigma(1-beta t), one has R_n=Exp_Sigma(-(2n+1)tau) and A_(n+1)/((2n+1)A_n)=alpha/(1-beta t), independent of n. Conversely equality rho=R_0² as a functional identity gives beta=2alpha by differentiating at zero. Constant nonzero weights assigned to individual layers cancel in R_n. No such rescaling can fix a failure of the normalized law. Y=Exp_Sigma(t) satisfies the normalized law with rho=1 and fails the odd law.

Finite point tests use the equivalent positive geometric-ratio conditions and for the strong law also test the odd-adjusted raw ratios at both endpoints. A zero slot invalidates these division tests. At finite depth their successful verdict is PREFIX_ONLY. A source formula can certify an all-depth result via the exact identity above.

## 2. Same-source counterexample and classification of six channels

Use the original source u=10s-10v+s²+sv+5v²/2+mu s²v/2, H=Hessian u, Gamma_i=H^{-1} partial_i H/2. Let S=1+s, V=1+v, p=-u_v, a=H_11, c=H_22, Delta=det H. TLM's ordered response tuple is

\[
(-S\Delta/c,-Sa,-Vc,-V\Delta/a,p/c,pa/\Delta).
\]

Along (s,v)=(0,t), |mu|≤5 and |t|<1/20, put D=9+5mu t, h=sqrt(9/D), W=h(1,-1/5)^T, e_v=(0,1)^T. Direct evaluation gives Gamma_v=mu/(2D)[[5,0],[-1,0]], so e_v and W are parallel. The source Hessian is positive along the segment. The six directional A_0 readings are h times the following rational functions (differentiate before restriction to the axis).

| Response | r(D)=A_0/h |
| --- | --- |
| lambdaP | (3mu-D)/5 |
| lambdaV | (mu-1-D)/5 |
| lambdaS | 1 |
| zT | 3+10(mu-2)/(D+1)+5(mu-2)/(D+1)² |
| zS | 0 |
| lambdaT | -2/5+(4mu+3)/D+3(10mu+9)/(5D²) |

The table follows by direct differentiation of the six source expressions; [symbolic_seam.py](symbolic_seam.py) checks all six exactly and constructs the parallel-slot tensor recurrence. At mu=2 and t=1/50, lambdaS has common multiplier 45/46 at every depth. On the same path lambdaV has first two multipliers 918/943 and 1525/1564, which are unequal. In fact for lambdaV, J=YY''/(Y')²=-1+4(mu-1)²/(D+mu-1)² where defined, and J'(0)=-2/25 at mu=2. Thus even the weak geometric crossing fails. At mu=1, lambdaV is proportional to sqrt(D) and obeys the weak law but fails the strong one.

For mu nonzero, every fixed linear mixture has the form h r(D) with rational r. If r is nonzero, its logarithmic derivative in D is r'/r-1/(2D), a rational function with unavoidable simple pole at D=0 and half-integer residue. The all-depth theorem forces this logarithmic derivative to be constant or to have just one simple pole. Equality on an open interval is a rational identity after clearing denominators. The pole must be D=0; hence r'/r=k/D for an integer k and r is a constant times D^k. Conversely a monomial gives R_n=(D/9)^(k-1/2-n), rho=9/D. Its half-integer exponent prevents termination. The odd law holds iff k=0.

For the displayed span, partial fractions show available monomials D and 1, also D^-1 when mu=-9/10 and D^-2 when mu=-3/4 (combine lambdaT with (2/5)lambdaS). Indeed the D+1 poles come solely from zT unless mu=2, and the D^-1,D^-2 coefficients come solely in a fixed ratio from lambdaT. Pure lambdaS always satisfies the odd law for nonzero mu, zT does so at mu=2, lambdaV satisfies only the normalized law at mu=1, and lambdaP and lambdaT cannot satisfy the all-depth law. zS is silent. At mu=0 the nonzero responses are constant and the derivative tower terminates. An individual zero reference layer is undefined for ratio certification.

### Mode recovery when the scalar law fails

For nonzero mu, express the whole response divided by h in the basis D,1,1/D,1/D²,1/[D²(D+1)²]. The exact coefficients are coded in resolve_tvsp and checked by polynomial reconstruction; the fifth component retains the entire residual rational response. The first four modes each obey rho=9/D even if their sum fails. The derivative table of these four components is nonsingular through depth three: after row and column scaling it is a Vandermonde-type evaluation matrix of monic falling factorial polynomials at the four distinct exponents k-1/2.

For the fifth mode the rational part has the convergent power expansion on D>1; for example the zT term 2/(D+1)+1/(D+1)² equals sum_(j≥1) (-1)^(j-1)(3-j)D^-j. The finite remainder after j=M is (-1)^M[(2-M)D+3-M]/[D^M(D+1)²], by the finite geometric expansion and its derivative. Termwise differentiation at any finite order is justified on compact subintervals of D>1 by geometric decay times a polynomial in j. Every individual nonzero mode obeys the same weak multiplier. The actual zT scalar sum need not do so. The verifier keeps the exact rational remainder rather than truncating the infinite expansion. With at least five supplied model derivatives it also recovers the five coefficients by exact matrix inversion at the selected sections. This is a checked model reconstruction at those sections, not a universal observational inversion claim.

## 3. Nonlinear source and curvature obstruction

Generalize the prior axis family to u=10s-10v+a(v)s²/2+bsv+c v²/2 with c>0 and D(t)=ca(t)-b²>0. W=h(1,-b/c), h=sqrt(D(0)/D), is parallel along the axis by Gamma_v= a'/(2D)[[c,0],[-b,0]]. For response f=(1+v)H_vv, matching the negative of lambdaS, A_0=-bh. Put g=h'/h=-D'/(2D). Then

\[
g'=2g²-D''/(2D),\qquad A_0 A_2-3A_1²=-b²h² D''/(2D).
\]

This follows by differentiating A_0 twice. If b is nonzero the strong law on the interval requires D''=0 there; an affine nonconstant D suffices by induction (hg^n)'=(2n+1)hg^(n+1). Weak all-depth crossing requires D to be an exponential or power of an affine function by the scalar theorem. If D is a nonconstant polynomial this reduces to a positive integer power of an affine factor: its logarithmic derivative has a pole at each complex root with positive integer residue, and the theorem admits only one simple pole.

Compute the two-dimensional Gaussian curvature before restricting to the axis, with TLM's orientation. H_s at the axis is [[0,a'],[a',0]] and H_v is [[a',0],[0,0]]. Differentiating the full connection cancels the mixed derivatives and gives F_sv=-[H^{-1}H_s,H^{-1}H_v]/4. Thus (H F_sv)_12/D=g²/c. For affine D the odd-adjusted ratio squared divided by c recovers this curvature. For nonlinear D the same instantaneous g still gives curvature but the higher odd-law fails in general.

Example: b=1,c=5, D_affine=9(1+t), D_nonlinear=9(1+t+t²). Both share origin curvature 1/20. At zero the nonlinear amplitudes start -1,1/2,1/4,-21/8, with odd-adjusted ratios -1/2 and 1/6. At t=3/5 its weak defect R_2 R_0-R_1²=-180000/117649. A different calibration b=1,c=10 with doubled D yields the same full directional sequence as the affine example and half its curvature. Hence retain the base response and metric calibration.

## 4. Finite blindness and a universal finite exponential

For any finite N, D_epsilon=9(1+t)+epsilon[t(t-1)]^(N+1) matches D_affine and its derivatives through order N at both 0 and 1. For sufficiently small nonzero epsilon it stays positive there and along the segment. The corresponding A_0 through A_N also agree at both points. The polynomial is not an affine power: its value and derivative at 0 and value at 1 would force (1+1/m)^m=2 for a positive integer power m, hence m=1 by the binomial expansion, impossible at its higher degree. Thus finite even two-point agreement cannot certify the all-depth law on an interval. The same construction with a product over finitely many sample locations preserves their finite jets.

A genuinely universal finite jet law is available on the polynomial carrier. On (a_0,...,a_N), the nilpotent shift T sends the tuple to (a_1,...,a_N,0). Then Exp(rT)=sum_(j=0)^N r^j T^j/j!. Binomial coefficients give Exp(sT)Exp(rT)=Exp((s+r)T) and the inverse Exp(-rT). Taylor's finite polynomial identity proves exact translation of the represented polynomial, for arbitrary rational r in the code. This does not recover a missing infinite tail of a general smooth source.

## 5. Exact certificates and usage

The implemented scalar models have Y=hP/Q with rational-coefficient polynomials in t, D>0 and Q≠0 on the certified segment. TVSP uses the common denominator D²(D+1)²; the axis uses constant Q. From (1-beta t)Y'=alpha Y the exact residual polynomial is

\[
(1-\beta t)\bigl(2D(P'Q-PQ')-D'PQ\bigr)-2\alpha DPQ.
\]

Every coefficient must vanish and derivative nontermination must hold. A nonzero coefficient disproves the identity on the whole regular interval. The code uses rational Bernstein coefficients for a sufficient positivity test on the closed reference segment, rejecting segments without that certificate. This is deliberately a sufficient test, not a complete polynomial positivity algorithm. An independent rational recurrence evaluates finite derivative readings: writing u(x)=h(t+x)/h(t), 2D u'+D'u=0 gives its series coefficients, and Q(t+x)Y(t+x)/h(t)=P(t+x)u(x) gives each derivative divided by the common positive h(t). Neither computation assumes the desired crossing law. The finite ratio and derivative-rate checks are kept separately.

[seam.py](seam.py) binds the model, weights and observer through the plan. Prediction mode reports entirely model-derived claims. Comparison mode requires all supplied rational origin and scale-removed target derivatives to match the model, otherwise MISMATCH; an externally measured prefix never establishes the infinite theorem without a source justification. The samples-only mode can refute a prefix, report PREFIX_ONLY or detect undefined ratios. The finite checked depth is 2–64, while the polynomial theorem certifies every finite order within its source hypotheses. The mathematical proof supplies the all-depth statement.

```sh
python3.12 -B -m covariant check-seams
python3.12 -B -m covariant seam lambdaV-mu2
python3.12 -B -m covariant seam zT-mu1
python3.12 -B -m unittest covariant.test_seam -v
# Optional independent symbolic replay with SymPy 1.14 installed
python3.12 -IB covariant/symbolic_seam.py
```

[Plan](examples/seams/plan.json), [readings](examples/seams/readings.json), [certificate](examples/seams/certificate.json). The 28-event synthetic journal includes 11 PROVED, 11 REFUTED, 4 UNDEFINED, 1 MISMATCH and 1 PREFIX_ONLY. A negative case is intentional; successful replay means its verdict was reproduced. See GEL-7 for the history and authenticity boundaries. No field data or source selection law is inferred from these certificates.
