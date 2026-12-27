# Covariant IEL — what survives a change of observer?

27 December 2026 · Finite rational version 1 · [Replay and examples](README.md)

Two records may share a ledger counter or a quadratic reading while disagreeing as vectors. Conversely the same vector can have completely different coordinates in two laboratories. We give an exact decision procedure for a *declared relation* between partial observations, including certificates of ambiguity and a way to design further observations. All maps and calibrations are inputs. The proofs cover arbitrary finite dimensions satisfying the hypotheses. The Python examples use synthetic data.

## 1. The carrier and the question

Let $\Lambda$ be a finite network of named frames and typed arrows, with finite paths composed in order. We use the following finite realization of the framework's compass data. At a vertex $v$ retain

$$
(V_v,H_v,Z_v,C_v),\qquad V_v=\mathbb Q^{n_v},\quad
H_v=H_v^T>0,\quad Z_v^2=-I,\quad Z_v^T H_v Z_v=H_v.
$$

$Z_v$ is the represented quarter-turn. Its existence requires even dimension by determinants. $C_v$ is a rectangular matrix of calibrated scalar readings. A zero row encodes a silent detector. Keep both the measured subspace and its orthogonal complement, even when actual missing coordinates are unknown. The symbol $I$ in a matrix formula denotes an identity matrix. The scalar in IEL-1 will be written $I_0$.

Every comparison edge $e:s\to t$ has a specified invertible map $U_e$ and a sign $\epsilon_e=\pm1$ describing how it carries the compass. A subset of compatible edges is explicitly allowed for later measurements. For a word $p=(e_1,\ldots,e_k)$ retain all edge names, signs and intermediate frames and set

$$
P=U_{e_k}\cdots U_{e_1},\qquad \epsilon_p=\prod_i\epsilon_{e_i}.
$$

The empty word is the identity with positive sign. The two comparison words must have the same source and target. Length is a count of operations. No external clock, continuum geometry or thermodynamic interpretation is required.

An event carries partial readings $a=C_sx,\ b=C_ty$. The latent states may be any pair consistent with those readings. The question for route $p$ is whether the evidence forces $y=Px$ and whether every step satisfies the declared transport law. A second route $q$ with product $Q$ permits a joint question about the **same** pair.

## 2. The information carried by a transport

### T1. Tensor criterion and covariance

Define the real pairing $g_v(x,y)=x^TH_vy$, the oriented pairing $a_v(x,y)=-x^TH_vZ_vy$ and the complex response $g_v+i a_v$. The two defects are

$$
D_e=U_e^TH_tU_e-H_s,\qquad
J_e=Z_tU_e-\epsilon_e U_e Z_s .
$$

Both vanish exactly when the map preserves $g$ on every pair and carries $a$ to $\epsilon_e a$ on every pair. A negative sign conjugates the response and must remain visible.

**Proof.** The real identity on basis pairs gives $D_e=0$. Under it, $U_e^TH_t=H_s U_e^{-1}$. Substituting into the signed oriented identity and cancelling $H_s$ gives $U_e^{-1} Z_t U_e=\epsilon_e Z_s$, exactly $J_e=0$. Reversing the calculation gives sufficiency. Thus the preserved object is a calibrated pair of forms with the sign recorded.

For independent invertible frame changes $G_v$, take

$$
x'_v=G_vx_v,\quad H'_v=G_v^{-T}H_vG_v^{-1},\quad
Z'_v=G_v Z_v G_v^{-1},\quad C'_v=C_vG_v^{-1},\quad
U'_e=G_t U_e G_s^{-1}.
$$

Direct multiplication gives $D'_e=G_s^{-T}D_eG_s^{-1}$ and $J'_e=G_tJ_eG_s^{-1}$. Every intermediate $G_v^{-1}G_v$ cancels in a product, so $y'-P'x'=G_t(y-Px)$. All zero tests survive. The cut readings themselves are unchanged. This proves covariance also for ordinary changes of units. $\square$

**Why calibration matters.** Given any invertible $U$, fitting $H_t=U^{-T}H_sU^{-1}$ and $Z_t=\epsilon U Z_sU^{-1}$ after the fact makes both defects zero. Thus raw coordinates and a freely fitted target cannot identify a physical strain. In the example $U=\operatorname{diag}(2,1/2)$ maps $(1,1)$ to $(2,1/2)$. With independently declared $H_t=\operatorname{diag}(1/4,4)$ the squared length remains 2. With both metrics fixed at the identity it becomes $17/4$ and $D=\operatorname{diag}(3,-3/4)$. The system certifies only the selected calibration hypothesis.

### T2. Ordered evolution and calibration around loops

For composable maps $U,V$ in that order,

$$
D_{VU}=D_U+U^TD_VU,\qquad
J_{VU}=J_VU+\epsilon_V VJ_U .
$$

**Proof.** Insert and subtract the intermediate expressions $U^TH_{\rm mid}U$ and $\epsilon_V VZ_{\rm mid}U$ in the two defects. Induction propagates compatibility along each word. Cancellation is possible in the reverse direction. A stretch followed by its inverse has zero endpoint defects while both steps can violate the prescribed forms. This proves why the verifier checks every edge. $\square$

**Anchored calibration theorem.** Fix one root pair $(H_o,Z_o)$ in a connected component. For testing calibration only, allow reverse traversal by an inverse with the same sign. Choose tree transports $A_v:o\to v$ and their signs $\sigma_v$. Compatible forms exist with this root precisely when every non-tree edge has a compatible root loop

$$
W_e=A_t^{-1}U_e A_s,\qquad \eta_e=\sigma_t\epsilon_e\sigma_s.
$$

When they exist the forms at all vertices are unique.

**Proof.** Compatibility along the tree forces $H_v=A_v^{-T}H_oA_v^{-1}$ and $Z_v=\sigma_v A_v Z_o A_v^{-1}$. These obey the compass axioms by substitution. Substituting them into the remaining edge laws reduces each to $W_e^TH_oW_e=H_o$ and $Z_oW_e=\eta_e W_e Z_o$. The tree then extends if and only if all these tests pass. A compatible loop can rotate a vector. Its product need not be the identity. Formal inverse traversal here grants no experimental probe permission. $\square$

The implementation checks the supplied forms directly. The root-loop construction is an equivalent calibration test under the stated anchor hypothesis. The code does not infer which calibration a physical apparatus uses.

## 3. Curvature, information and the cut

### T3. A signed path difference and its response tensor

Write $B=P-Q$. On a triangle this is the EMK finite curvature $U_{02}-U_{12}U_{01}$ with the direct path first. In general it measures disagreement between the two named transports. Under a frame change $B'=G_t B G_s^{-1}$. It is independent of a choice of measuring metric. Define, at the target, for any matrix $Y$ with columns in $V_t$,

$$
\mathcal Q(Y)=G(Y)+iA(Y),\quad G(Y)=Y^TH_tY,\quad A(Y)=-Y^TH_t Z_tY.
$$

For $Y=B$ the forms transform by source congruence. The tensor is Hermitian positive semidefinite, and

$$
\ker G(B)=\ker B,\qquad x^TG(B)x=\|Px-Qx\|_{H_t}^2 .
$$

**Proof.** $Z^TH=-HZ$ follows from $Z^{-1}=-Z$. Hence $A$ is skew and $G$ symmetric. For a complex coefficient $u+iv$ with real $u,v$, the Hermitian quadratic form is $\|Yu+ZYv\|_H^2$, by expansion. The real identity and kernel assertion follow from strict positivity of $H$. Substitution of T1 gives the congruences. The real Gram matrix alone does not determine signed $B$, since $B$ and $-B$ give the same tensor. $\square$

A zero response at one $x$ only tests membership in $\ker B$. For example, the identity and coordinate swap agree at $(3,3)$ and disagree at $(1,0)$. The EMK generators $R=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $K=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ give $RK=-KR$. Their individual real Gram matrices agree, while $G(RK-KR)=4I$ for $H=I$. The signed comparison retains the distinction.

### T4. Visible, hidden and mixed terms

Use an independent row basis $C$ of the target cut. Set

$$
\Pi=H^{-1}C^T(CH^{-1}C^T)^{-1}C,\qquad
Y_v=\Pi B,\qquad Y_h=(I-\Pi)B ,
$$

with $\Pi=0$ for an empty basis and $H=H_t$. Then

$$
G(B)=G(Y_v)+G(Y_h),\quad
A(B)=A(Y_v)+A(Y_h)+S,\quad
S=-Y_v^THZ Y_h-Y_h^THZ Y_v .
$$

The mixed term vanishes for every response matrix precisely when $[\Pi,Z]=0$.

**Proof.** Independent rows and positive $H$ give an invertible middle matrix. Multiplication gives $\Pi^2=\Pi,\ \Pi^TH=H\Pi,\ \ker\Pi=\ker C$. This kills the real cross terms. Expansion gives $S$. If $Z$ commutes with $\Pi$, both mixed blocks vanish. For the converse set the response to the identity. Left multiplication by $H^{-1}$ gives the sum of the two off-diagonal blocks of $Z$ up to sign. Multiplying by $\Pi$ and $I-\Pi$ on opposite sides isolates each block. Both vanish, which is commutation. Under a frame change $\Pi'=G_t\Pi G_t^{-1}$. All three response terms thus obey T3. $\square$

The rank of the hidden Gram term can exceed the number of missing observations. If all discrepancies are multiples of $(1,-1)$, the first coordinate detects every nonzero one although half of its Euclidean squared length lies on the second axis. This is the `tilted-difference` control.

## 4. Which extra measurements are necessary?

### T5. Sharp completion for the two known paths

For common inputs the possible discrepancy space is $\operatorname{im} B$. The minimum number of additional unrestricted scalar linear target readings required to detect every nonzero path discrepancy is

$$
d_B=\dim(\operatorname{im}B\cap\ker C_t)
=\operatorname{rank}B-\operatorname{rank}(C_tB).
$$

**Proof.** Apply rank-nullity to $C_t$ restricted to $\operatorname{im}B$. Each new row can increase observed rank by at most one. Extend the rows of $C_t B$ to span the rows of $B$ by greedily retaining independent rows from $B$. Measuring the corresponding target coordinates realizes the upper bound. When $d_B>0$, some basis vector $v$ of $\ker(C_tB)$ must satisfy $Bv\ne0$, otherwise the kernels would agree. The verifier returns such a witness and a set of repair rows. Ranks survive T1. The particular coordinate rows chosen need not be unique. $\square$

### T6. All finite follow-up experiments

Allowed probes are a finite catalogue of compatible arrows. Repeated readings refer to an intact state or matched fresh preparations. An observation after a path $w:v\to t$ supplies a row of $C_tU_w$. At every vertex form a sequence of subspaces of the dual carrier

$$
W_v^0=\operatorname{row}(C_v),\qquad
W_v^{k+1}=W_v^k+\sum_{e:v\to t\ \mathrm{allowed}}W_t^kU_e .
$$

By depth $D=\sum_v(n_v-\operatorname{rank}C_v)$ all spaces stabilize. Let $O_v$ be a row basis at stabilization. The remaining invisible dimension at the comparison target is

$$
d_\infty=\operatorname{rank}B-\operatorname{rank}(O_t B).
$$

If it is positive the certificate supplies a nonzero discrepancy invisible to **every** finite permitted probe sequence. Otherwise the first depth with full discrepancy rank is the smallest possible worst-case probe length for complete detection.

**Proof.** Induct on length by splitting off the first edge. This identifies $W_v^k$ with exactly the span of observations from words of length at most $k$. A simultaneous stationary round is a fixed point of the recursion. Each earlier round increases the sum of dimensions at least once, proving the bound. Apply T5 to the stabilized space. A kernel witness is annihilated by every reachable row. Conversely, retaining independent rows in order of nondecreasing length preserves their span at every depth. Greedy selection after multiplication by $B$ then needs exactly $d_B-d_\infty$ additional scalar outcomes to reach the attainable rank. No shorter horizon can reach full rank before the first such depth. Transforming each row by $G_v^{-1}$ preserves these conclusions. $\square$

The bound counts scalar outcomes and the maximum length of individual words. It does not minimize hardware changes or the total cost of a sequence of experiments. The solver reports prospective observations separately. It never promotes an unmeasured value to evidence.

## 5. From path geometry to actual records

### T7. Three outcomes and two witnesses

Put $z=(x,y)$, $M=\operatorname{diag}(C_s,C_t)$ and $d=(a,b)$. Reject malformed observations if $Mz=d$ has no solution. For the identity question use a residual matrix

$$
L_p=[-P\ \ I],\qquad L_q=[-Q\ \ I],\qquad
L_{pq}=\begin{bmatrix}L_p\\L_q\end{bmatrix}.
$$

For any of these choices $L$, exactly one outcome holds.

| Outcome | Condition | Verifiable evidence |
|---|---|---|
| `INCOMPATIBLE` | No completion satisfies $Lz=0$ | A row combination cancelling the unknowns with a nonzero right side |
| `UNDETERMINED` | Some completions satisfy it and others violate it | One matching and one conflicting pair with the very same readings |
| `FORCED` | All completions satisfy it | A matching pair and zero row-rank increase on stacking $L$ under $M$ |

**Proof.** Solve the stacked system with right side $(d,0)$. If inconsistent, elimination yields a row combination $(w,h)$ with $w^TM+h^TL=0$ and $w^Td\ne0$. This contradicts any common solution. Otherwise fix a matching solution $z_*$. All completions of the observations are $z_*+\ker M$. They all agree exactly when $\ker M\subseteq\ker L$, equivalently $\operatorname{row}L\subseteq\operatorname{row}M$. If containment fails, take a null basis vector $v$ with $Lv\ne0$. The pair $z_*,z_*+v$ proves ambiguity. The alternatives exhaust the possibilities. $\square$

The joint test requires a single pair satisfying both routes. For $x=(1,2)$ and a target reading of 1 on the first axis, both identity and reflection in that axis individually have matching completions. Their implied second coordinates are $2$ and $-2$. They cannot both describe one target state. The joint test rejects them together without selecting either explanation.

The implementation separately evaluates T1. A route certificate requires `FORCED` and compatible steps. `joint_certified` requires both route certificates. `same_oriented_action` additionally demands $P=Q$ and equal signs. No equality of histories follows even then. For instance inserting four quarter-turns leaves the product unchanged.

### T8. A quantitative contradiction that survives a change of latent frame

For any contradiction above, set

$$
r(w)=\frac{|w^Td|}{\|w\|_1}.
$$

If the maximum absolute error in each raw reading is strictly below $r(w)$, incompatibility persists with the matrices fixed. The code chooses a reproducible bound in fixed sensor coordinates.

**Proof.** $w\ne0$ and $|w^T\delta|\le\|w\|_1\|\delta\|_\infty$. Thus $w^T(d+\delta)$ cannot vanish under the strict inequality. To remove dependence on which latent coordinate is eliminated first, form $W=M\ker L$, the attainable readings. An incompatible $d$ lies outside $W$. Compute the canonical free-column null basis of a matrix with row space $W^T$, using the sensor order and exact reduced row echelon form. For $W=0$ use the coordinate basis. At least one resulting normal $w$ pairs nontrivially with $d$. Maximize $r$ over this basis with first-index tie breaking. Since $w^TM$ vanishes on $\ker L$, it is in the row space of $L$, which supplies $h$.

Under the latent change $G=\operatorname{diag}(G_s,G_t)$ the observation map becomes $MG^{-1}$, and the residual becomes $DLG^{-1}$ for invertible $D$ on the residual outputs. Hence $W$ is unchanged. The same row space has a unique reduced row echelon form and the same sensor basis, giving the same chosen radius. $\square$

The bound is sufficient and need not be sharp over all separating normals. Rescaling detector outputs changes the error model. The radius gives no positive-noise equivalence guarantee for a `FORCED` result. It covers neither wrong calibrations nor errors in the operators.

### T9. Joint measurements, separate sensors and the cost of a second path

Define a universal design cost, the fewest extra scalar linear readings sufficient to reconstruct $Lz$ for every pair. For joint measurements on $z$ the answer is

$$
d_L=\operatorname{rank}\begin{bmatrix} M\\ L\end{bmatrix}
-\operatorname{rank} M=\dim L(\ker M).
$$

The minimum is the same if the only goal is to decide $Lz=0$ for every pair. For invertible $P,Q$ and sensors constrained to act on one laboratory at a time, either route and their joint test instead have cost

$$
d_{\rm local}=\dim\ker C_s+\dim\ker C_t .
$$

The extra joint cost of checking $q$ after $p$ admits a direct curvature formula. With $N_s=\ker C_s,\ N_t=\ker C_t$,

$$
d_{pq}-d_p=\dim B(N_s\cap P^{-1}N_t),\qquad
d_p=\dim(PN_s+N_t).
$$

**Proof.** Equality of the two expressions for $d_L$ follows from rank-nullity applied to $L$ on $\ker M$. Add independent rows of $L$ modulo $\operatorname{row}M$ until $L$ factors through the enriched readings. Fewer rows leave a null vector with nonzero residual, indistinguishable from zero even for the binary question. For separate sensors, if some nonzero $u$ at the source remains invisible then $(u,0)$ has residual $-Pu\ne0$. Likewise $(0,v)$ witnesses every remaining invisible target direction. Completing both sets of rows separately suffices.

Finally apply the rank increment identity once more, now adding $L_q$ after $M,L_p$. Their shared null vectors are exactly $(u,Pu)$ with $u\in N_s\cap P^{-1}N_t$. On them $L_q$ acts by $B$. The formula for $d_p$ follows by taking the image of $N_s\oplus N_t$ under $L_p$. All ranks and incidence dimensions survive T1. $\square$

**Example.** Two laboratories see only the first coordinate and compare by the identity. A single joint reading $y_2-x_2$ suffices. If laboratories cannot measure a joint quantity, two local readings are necessary. These design costs apply before arbitrary data arrive. A particular incompatible observation can already rule out the claim. The path-only cost in T5 can even be zero here, since comparing the identity with itself has $B=0$.

## 6. Lifting the original information invariant

### T10. A covariant information record with an exact IEL-1 projection

For a fully represented state with response columns $X$, define the relational reading

$$
\mathfrak I_v(X)=\big(X^TH_vX,\ -X^TH_vZ_vX\big).
$$

On a compatible edge $X'=U_e X$, T1 gives $\mathfrak I_t(X')=(G,\epsilon_e A)$ when $\mathfrak I_s(X)=(G,A)$. If the stored sign starts at $s=1$ and evolves as $s'=\epsilon_e s$, then $(G,sA)$ stays exactly invariant. This is a transported information invariant with a separately retained orientation. A single vector has vanishing skew self-pairing. To distinguish more states we therefore keep the signed transport, the cuts and the full linear relation from T7. Even the full pair of forms does not replace the ordered path record.

For partial observations the finite carrier retains the source and target spaces, both cuts with their complements, the affine set $Mz=d$, the two ordered paths, the calibration plan, T3–T9 diagnostics and the accumulated history. An affine set is represented by its defining equations rather than by invented measurements. The mathematical state is enriched with the IEL-1 counter state and previous commitment. One event is one comparison. Its deterministic payload $p$ contains the plan digest, observation, type and recomputed report. The two route words are bound by the plan and retained as ordered step sequences. The program never assumes continuity between independent comparison cases.

Let $\pi_0$ on states keep the IEL-1 counters and previous commitment and on events keep the **whole serialized payload** as an opaque IEL-1 transition with effect 1. For the extension's append map $F_\Lambda$ and ordinary IEL-1 append $F_0$,

$$
\pi_0 F_\Lambda(S,e)=F_0(\pi_0 S,\pi_0 e).
$$

**Proof.** Start from $(I_0,E,\theta)=(42,0,0)$ and the zero previous commitment. The extension calls the existing append operation with exactly this payload. Both sides therefore use $I_0'=I_0$, $E'=E+1+\lfloor\sqrt{|1|}\rfloor=E+2$ and $\theta'=\theta+1$. The index, previous commitment, next-state encoding and entire transition encoding agree. The deterministic commitment is identical. Induction proves the statement for any length accepted by the declared plan. The separate replay recomputes every report, transition, state and entry from the plan and stored observations. $\square$

A negative mathematical decision remains an auditable event. Replay success means the recorded decision follows from the declared model. $I_0$ continues to be a base counter. It is not a numerical estimator of $\mathfrak I$. A fresh choice of coordinates can change serialized records and their commitments while preserving mathematical verdicts. No claim about timestamp, origin, physical input truth or uniqueness of a locally supplied history follows. A separately authenticated plan and retained head are external obligations.

## 7. Sources and scope

These arguments use finite linear algebra, Gram forms, rank-nullity, orthogonal projection, observability by row-space iteration and exact elimination. The contribution here is their use together for a typed IEL comparison with explicit certificates, recovery costs, permitted probes and a projection to the existing implementation. The following are the public source versions used.

- [IEL-1 core](https://github.com/Parveen117/IEL-Information-Entropy-Ledger/blob/a58fb09bb07cd12552864bb65b62baac616a16c5/iel1_core.py) and [storage](https://github.com/Parveen117/IEL-Information-Entropy-Ledger/blob/a58fb09bb07cd12552864bb65b62baac616a16c5/iel1_storage_v2.py) supply the base state and replay.
- [EMK V1–V4](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/emk-typed-vector-factor-calculus/THEOREM.md) gives the typed transformations, parity blindness, ordered history and finite triangle difference.
- [U30–U32](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/uncut-cut-measurement/NATIVE_RESPONSE_TENSOR_AND_CUT_LEDGER.md) supplies the response tensor, seam term and target recovery criterion. Here the response columns are those of the two-path difference and the target metric is calibrated.
- [CID-1 corrected](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/curvature-information-duality-corrected/README.md) motivates the separation of an obstruction from its metric-dependent decomposition. The matrix $B$ is a path difference on a graph, with no identification to the paper's exterior derivative.
- [Information invariance](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/information-invariance-corrected/LEDGER.md) and [CC2](https://github.com/Parveen117/Publications/blob/0a462cc3fb64910e3ffffdbee50d237378517faf/papers/information-invariance-corrected/CROSS_CUT_COST.md) motivate observer-sensitive tests and the distinction between an unobserved and an erased channel.
- [Ordered sector factorization](https://github.com/Parveen117/Recognition-Kernel-Framework/blob/6356c78819c21e824d4885788a2dc3fca4084c80/theorum/thermodynamics/lambda_geometry/12_admissible_factorization_and_primitivity.md) motivates retention of ordered memory. No general hierarchy, winding dynamics or physical time is inferred from this finite realization.

The graph, cuts and metrics require a domain-specific adapter. The results do not establish semantic equivalence of arbitrary documents, correctness of an AI answer, or a physical theory of entropy or spacetime.
