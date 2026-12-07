# Track SC: the strong-coupling anchor of the 4D finite-volume criterion, with explicit beta* (v1.0, 11-21-2026)

Question: prove "for all beta <= beta*, Delta4_beta(n*) <= 2^-10" for 4D SU(2) Wilson lattice gauge theory by a convergent polymer expansion of log Z on the torus, with the largest honest beta*, so that Theorem 1 of trackDR4/trackLA (Lean `BoxRecursion.finite_volume_criterion_exp`) delivers the full all-sector gap >= (log 2)/n* at every beta <= beta*.

Tags: [proved] complete argument here, line by line; [derived] my algebra from stated inputs; [known: cite] literature used as a black box; [computed] exact enumeration or exact-rational check by the scripts of Sec. 9; [estimate] not proved.

Answer in one line: **beta* = 0.0087 at n* = 16, gap >= (log 2)/16 = 0.0433 [proved; numerics Lean-checked]**; with computer assistance (exact closed-polymer counts to area 11 plus Hoelder norms) **beta* = 0.0127 at n* = 16 [proved; exact-rational certificate, not Lean]**; no polymer-expansion route of this kind can pass beta ~ 0.018 (Sec. 7), while the physics of the criterion sits at beta ~ 2.0 (trackDB). The anchor is real and the number is small; the strong-coupling end is not where the problem is.

Files: Sec. 9.

---

## 0. Setting and conventions

Torus T_L = (Z/L)^4, L >= 2. Links l, plaquettes p (6 L^4 of them), link variables U_l in SU(2), Haar measure dU. Wilson action S = beta sum_p (1 - (1/2) tr U_p),

  Z(L) = int prod_p exp(-beta (1 - (1/2) tr U_p)) dU = e^{-6 beta L^4} c_0^{6 L^4} Ztilde(L),
  Ztilde(L) := int prod_p (1 + f_p) dU,  f_p := e^{(beta/2) tr U_p} / c_0 - 1,  c_0 := int e^{(beta/2) tr U} dU = (2/beta) I_1(beta).

[derived] c_0 = (2/beta) I_1(beta): with tr U = 2 cos th and class measure (2/pi) sin^2 th dth, int e^{beta cos th} (2/pi) sin^2 th dth = I_0(beta) - I_2(beta) = (2/beta) I_1(beta). Fundamental-character coefficient u := I_2(beta)/I_1(beta) (c_j/c_0 = I_{2j+1}/I_1 in general).

Delta4_beta(n) = 16 log Z(n^4) - log Z((2n)^4). The prefactor e^{-6 beta L^4} c_0^{6L^4} is exactly extensive, 16 * 6 n^4 - 6 (2n)^4 = 0, so

  **Delta4_beta(n) = 16 log Ztilde(n) - log Ztilde(2n).**   [exact]

Everything below is about Ztilde.

## 1. The polymer gas [proved]

Expand prod_p (1 + f_p) = sum_{P subset plaquettes} prod_{p in P} f_p. Call two plaquettes adjacent if they share a link. Split P into its adjacency components P_1, ..., P_m; they share no link, so the integral factorizes:

  Ztilde(L) = sum_{P} prod_i rho(P_i),  rho(X) := int prod_{p in X} f_p(U_p) dU.

So Ztilde is the partition function of a hard-core polymer gas: polymers = link-connected plaquette sets X, activity rho(X), two polymers incompatible (X !~ Y) iff they share a link. [known: this is the standard strong-coupling polymer expansion, Osterwalder-Seiler 1978, Seiler LNP 159 (1982) Ch. 3; the version here is self-contained.]

**Lemma 1.1 (closedness).** If some link l lies in exactly one plaquette p of X then rho(X) = 0.
Proof. Write U_p = V U_l W with V, W independent of U_l. By left/right invariance of Haar measure int e^{(beta/2) tr(V U W)} dU = c_0, so int f_p dU_l = 0, and no other factor depends on U_l. QED.
Hence only *closed* polymers (every link in >= 2 plaquettes of X) contribute, and for closed X, #links(X) <= 2 |X| (4|X| link incidences, each link counted >= 2 times).

**Lemma 1.2 (activity bound).** For every X, |rho(X)| <= g^{|X|} with g := sup |f_p| = e^{beta}/c_0 - 1 <= e^{beta} - 1.
Proof. tr U in [-2, 2] gives f_p in [e^{-beta}/c_0 - 1, e^{beta}/c_0 - 1]. c_0 = sum_{m>=0} (beta^2/4)^m / (m! (m+1)!) >= 1, so e^{beta}/c_0 - 1 <= e^beta - 1 and 1 - e^{-beta}/c_0 <= 1 - e^{-beta} <= e^{beta} - 1. QED.
Note g = f_p(U = 1) = sum_{j >= 1/2} d_j^2 (I_{2j+1}/I_1) = 4u + O(beta^2): the honest per-plaquette weight is **4u, not u** (g/u = 4.013 at beta = 0.0087 [computed]). The exact single-cube activity is 4 u^6 + ... (d_j^{chi} u^{area} for a closed orientable surface); the sup-norm bound gives g^6 ~ 4^6 u^6, a factor 4^5 loss on the leading polymer. A rigorous u^{area}-type bound for *all* closed polymers (links of multiplicity 3, 4, mixed representations) needs Clebsch-Gordan estimates link by link; not done here, and Sec. 7 shows it would not change the conclusion.

**Lemma 1.2' (Hoelder refinement, used in variants B/D).** |rho(X)| <= h_{|X|}, h_k := int |f_p|^k dU (generalized Hoelder with exponents |X| on the product Haar probability space; each U_p is Haar distributed). h_k <= g^k, and for small beta h_k ~ beta^k (2/pi) int cos^k th sin^2 th dth, i.e. h_6 ~ 0.078 beta^6 instead of beta^6. Rigorous upper bounds on h_k: |f| <= max(e^{beta cos th} - 1, 1 - e^{beta cos th - beta^2/8}) (using 1 <= c_0 <= e^{beta^2/8}, from (m+1)! >= 2^m), a quasi-convex function of th, integrated against (2/pi) sin^2 th by an upper Riemann sum with endpoint maxima (script, Sec. 9).

## 2. Combinatorics of closed plaquette sets [proved]

Plaquette adjacency graph: each plaquette has 4 links, each link is in 6 plaquettes (4D), so each plaquette has D = 20 neighbours (on T_L, <= 20).

**Lemma 2.1 (counting).** The number N_k(p) of link-connected plaquette sets of size k containing a given plaquette p is at most (eD)^{k-1} = (20e)^{k-1}. [known: number of connected vertex sets of size k through a fixed vertex in a graph of maximum degree D is <= (eD)^{k-1}; Borgs-Chayes-Kahn-Lovasz 2013, Lemma 2.1; also any text on cluster expansions, e.g. Friedli-Velenik Lemma 3.38-type bounds. Proof sketch: a connected set lifts along a spanning tree to a subtree of the universal cover, a tree of degree <= D, and rooted subtrees of size k in the D-regular tree number <= (eD)^{k-1}.]
Exact values for closed sets in Z^4 [computed, trackSC_enumerate-closed-polymers]: N_6 = 4 (the four cubes with face p), N_7 = N_8 = N_9 = 0, N_10 = 60 (boundaries of two face-adjacent cubes), N_11 = 66 (unions of two face-adjacent cube boundaries), no closed set of size < 6. Compare (eD)^5 = 4.75e8: the counting bound is loose by eight orders of magnitude on the leading term. (Enumeration is complete: from a partial set, branch on the five other plaquettes through the first deficient link, and when the set is closed branch on every adjacent plaquette; every closed connected set containing p is reached.)

**Lemma 2.2 (smallest closed set).** Every nonempty closed connected plaquette set in Z^4 has >= 6 plaquettes.
Proof. Let X be such a set, a = min, b = max of the x_1-coordinate over corners of X. *Slab crossing*: if X has a plaquette with all corners at x_1 <= c and one with all corners at x_1 >= c+1 then, X being connected through shared links, some plaquette of X spans [c, c+1] in direction 1 (a shared link cannot have corners on both sides). *Four per slab*: the plaquettes of X spanning [c, c+1] are of type (1 nu); map each to the edge (y, y + e_nu) of the transverse lattice Z^3 at its transverse position y. Each direction-1 link of X at x_1 = c is in >= 2 plaquettes of X, all of type (1 .) at x_1 = c, so every vertex of this transverse edge set has degree >= 2; a finite graph with all degrees >= 2 contains a cycle, and Z^3 is bipartite with girth 4, so there are >= 4 such plaquettes. Now: if b >= a + 2, slabs a and a+1 are both crossed (corners at x_1 = a lie in a plaquette with all corners <= a+1; corners at x_1 = b in one with all corners >= b-1 >= a+1), giving >= 8. If b = a + 1, slab a gives >= 4 plaquettes of type (1 nu); their direction-nu links at x_1 = a lie in only one (1 nu)-plaquette of X (the other would be at x_1 = a-1 < a), so each needs a transverse plaquette at x_1 = a; likewise at x_1 = a+1: >= 4 + 1 + 1 = 6. If b = a, X lies in a 3-dimensional hyperplane; repeat with direction 2 inside it (transverse lattice Z^2, girth 4): >= 8, or 4 + 2 = 6, or X lies in a 2-plane, where a finite nonempty set of squares always has a boundary link of multiplicity 1 (the leftmost-lowest square), contradicting closedness. QED. The cube attains 6.

**Lemma 2.3 (wrapping surfaces are large).** Let S be a closed connected plaquette set in T_L, L >= 2, and let Stilde be a connected component of its preimage in Z^4. Then Stilde is closed, and either pi: Stilde -> S is a bijection on plaquettes and on links ("S is non-wrapping"), or |S| >= L * m(L) with m(L) = min(L, 4). In Z^4: a closed connected set containing two links (or two plaquettes) that differ by L v, v in Z^4 \ {0}, has >= 4L plaquettes.
Proof. Closedness of Stilde: for a link ltilde over l, the plaquettes through ltilde project bijectively onto the plaquettes through l (they are at offsets 0 or -1 in the 5 transverse directions, distinct mod L for L >= 2), so multiplicities agree. Suppose pi is not injective on links of Stilde (non-injectivity on plaquettes implies it): ltilde and ltilde + L v in Stilde, v_i >= 1 for some i. Let a be the x_i-coordinate of ltilde (range [a, a+1] if ltilde points in direction i). Every plaquette through ltilde has all corners <= a+1, every plaquette through ltilde + L v has all corners >= a + L - 1; if ltilde is transverse to i and all its plaquettes span [a, a+1], slab a is crossed anyway, otherwise some plaquette through ltilde has all corners <= a. Hence (slab crossing, Lemma 2.2) each of the L slabs c = a, ..., a+L-1 is crossed by Stilde, with >= 4 plaquettes per slab (girth 4 of Z^3). That is the Z^4 statement. For the torus statement, project: the L slabs are distinct mod L, so their plaquettes project to disjoint subsets of S; within one slab the >= 4 crossing plaquettes contain a transverse cycle whose projection is a closed walk in the transverse multigraph (Z/L)^3 that never uses the same edge twice in a row (distinct lifted plaquettes through one lifted link project to distinct plaquettes), so every vertex of its edge set has degree >= 2 and the edge set contains a cycle of (Z/L)^3, of length >= girth = m(L) (2 for L = 2, 3 for L = 3, 4 for L >= 4). So |S| >= L m(L). QED.
For L >= 4 both bounds read **area >= 4L**; the thin tube (boundary of an L x 1 x 1 column of cubes, 4L plaquettes) shows this is sharp. For L = 2 the whole (mu nu)-plane (4 plaquettes) is a closed wrapping set, so the restriction n >= 4 below is needed, not cosmetic.

## 3. Cluster expansion and the finite-size decomposition [proved, given KP]

**Kotecky-Preiss [known: Kotecky-Preiss CMP 103 (1986) Thm 1; Ueltschi 2004 Thm 1; Friedli-Velenik Thm 5.4].** Abstract hard-core polymer system, activities rho, nonnegative weights a, d on polymers. If for every polymer Y
  sum_{X !~ Y} |rho(X)| e^{a(X) + d(X)} <= a(Y),
then log Z = sum_C Phi(C) over clusters (multisets of polymers with connected incompatibility graph, Phi(C) = Ursell factor times prod rho) converges absolutely on every finite polymer set, and for every polymer Y
  sum_{C !~ Y} |Phi(C)| e^{d(C)} <= a(Y),  d(C) := sum_{X in C} d(X),  (C !~ Y: some polymer of C is incompatible with Y).
The second statement is the "touches Y" form (in KP's lattice setting incompatibility is intersection, and the bound is over clusters intersecting Y). It is used below with a *ghost polymer*: the single plaquette {p} is admitted as a polymer (it is link-connected; its activity is 0 by Lemma 1.1, which KP allows), so that every cluster whose support contains p is incompatible with {p}.

**Weights.** a(Y) := alpha * #links(Y), d(X) := d |X|, with alpha, d > 0. For closed X, e^{a(X)} <= e^{2 alpha |X|}. Set A := e^{2 alpha}, xi := e^{-d}.

**KP condition.** For any polymer Y, every X !~ Y contains a link of Y, each link lies in 6 plaquettes, so
  sum_{X !~ Y} |rho(X)| e^{a(X) + d(X)} <= #links(Y) * 6 * sum_{k >= 6} N_k h_k (A/xi)^k,
using Lemmas 1.1, 1.2/1.2', 2.1, 2.2 (N_k = 0 for k < 6, N_k <= (eD)^{k-1}, h_k <= g^k). So it suffices that
  **(KP)  6 sum_{k >= 6} N_k h_k (A/xi)^k <= alpha,**  which with h_k = g^k, N_k = (eD)^{k-1} is 6 (eD)^5 x^6 / (1 - eD x) <= alpha, x := g A / xi, eD x < 1 (geometric sum; Lean `kp_sum`).
Since alpha = (log A)/2 >= (A-1)/(2A), it is enough to verify (KP) against (A-1)/(2A) (Lean `kp_numeric` does exactly this).
The same condition holds verbatim on every torus T_L and on Z^4 (max degree <= 20, same activity bound, same closedness).

**Ghost conclusion.** For every plaquette p of T_L or Z^4:  sum_{C: supp(C) contains p} |Phi(C)| xi^{-||C||} <= a({p}) = 4 alpha, ||C|| := sum |X_i| >= |supp C|.

**Decomposition of log Ztilde(L).** Clusters on T_L are non-wrapping or wrapping according to supp(C) (Lemma 2.3; the support is closed and connected, as a union of closed polymers glued along shared links). A non-wrapping cluster lifts to Z^4 with the same incompatibility graph and activities, so Phi(C) = Phi(Ctilde); conversely a Z^4-cluster whose support projects isomorphically ("L-injective") comes from exactly one non-wrapping torus cluster, and its L Z^4-translates are exactly the clusters over it. Fix one lift ptilde in [0, L)^4 for every torus plaquette p. For a non-wrapping C with s = |supp C| and each p in supp C there is exactly one translate of Ctilde whose support contains ptilde; hence
  sum_{C non-wrapping} Phi(C) = sum_{p in P(T_L)} sum_{Ctilde: ptilde in supp, L-injective} Phi(Ctilde) / |supp Ctilde| = L^4 [F_inf - R(L)],
  F_inf := sum_{o=1}^{6} sum_{Ctilde: p_o in supp} Phi(Ctilde)/|supp Ctilde|  (p_o a fixed plaquette of orientation o; translation invariance of Z^4),
  R(L) := sum_{o} sum_{Ctilde: p_o in supp, NOT L-injective} Phi(Ctilde)/|supp Ctilde|.
Both converge absolutely by the ghost conclusion. With W(L) := sum_{C wrapping} Phi(C):
  **log Ztilde(L) = L^4 (F_inf - R(L)) + W(L).**
F_inf is the bulk free energy per site (times 6, per plaquette) and cancels exactly in Delta4:
  **Delta4(n) = 16 n^4 [R(2n) - R(n)] + 16 W(n) - W(2n).**  (Lean `delta4_assembly`, identity part)

**Bounds (n >= 4, L in {n, 2n}).** Not-L-injective Z^4 clusters have |supp| >= 4L (Lemma 2.3), so with the ghost conclusion and 1/|supp| <= 1/(4L):
  |R(L)| <= 6 * (1/(4L)) * xi^{4L} * 4 alpha = 6 alpha xi^{4L} / L.
Wrapping torus clusters have |supp| >= 4L (L >= 4), and sum_{C wrapping} |Phi| = sum_p sum_{C wrapping, p in supp} |Phi|/|supp| over the 6 L^4 plaquettes:
  |W(L)| <= 6 L^4 * (1/(4L)) * xi^{4L} * 4 alpha = 6 alpha L^3 xi^{4L}.
Therefore
  **0 <= Delta4_beta(n) <= 16 n^4 [6 alpha xi^{8n}/(2n) + 6 alpha xi^{4n}/n] + 96 alpha n^3 xi^{4n} + 48 alpha n^3 xi^{8n} = 96 alpha n^3 xi^{8n} + 192 alpha n^3 xi^{4n} <= 288 alpha n^3 xi^{4n}.**  (Lean `delta4_assembly`)
(Delta4 >= 0 is trackDR4 `delta4_nonneg`; not needed here.) With alpha = (log A)/2 <= (A-1)/2:
  **(D4)  288 * (A-1)/2 * n^3 xi^{4n} <= 2^{-10}**  suffices for Delta4_beta(n) <= 2^{-10}.

## 4. Theorem and numbers

**Theorem SC [proved].** Fix n >= 4 and rationals A > 1, 0 < xi < 1, g > 0 such that (KP) and (D4) hold (with N_k <= (eD)^{k-1}, h_k <= g^k, e <= 2.7182818286). Then for every beta with e^beta - 1 <= g,
  Delta4_beta(n) <= 2^{-10},
and by trackDR4 Theorem 1 (Lean `BoxRecursion.finite_volume_criterion_exp`, under its stated transfer-matrix hypotheses, which hold for the Wilson action [known: Luscher 1977, Osterwalder-Seiler 1978]) every excited eigenvalue of the gauge-invariant transfer matrix on every spatial torus (2^k n)^3 obeys lambda_j/lambda_1 <= e^{-(log 2)/n}, all sectors included, and the OS mass gap in every local limit is >= (log 2)/n.

**Certified constants (variant A, Lean `StrongCoupling.strong_coupling_certificate`):**
  n* = 16, A = 441/400 (alpha = 0.0488), xi = 151/200 (d = 0.281), g = 11/1250 = 0.0088, **beta* = 0.0087**.
  Check: x = gA/xi = 0.01285, eD x = 0.6986, KP lhs = 0.04257 <= (A-1)/(2A) = 0.04649; D4 = 9.33e-4 <= 9.77e-4 = 2^-10; e^{0.0087} - 1 = 0.008738 <= 0.0088. [computed, and Lean]
  **Gap >= (log 2)/16 = 0.0433** (lattice units) for all beta_W <= 0.0087.

**Table [computed, exact-rational certificates PASS for every row; script Sec. 9]:**

| variant | n* = 4 | n* = 8 | n* = 16 | n* = 32 | n* = 64 | wall (n -> inf, gap -> 0) |
|---|---|---|---|---|---|---|
| A: analytic (Lean at n*=16) | 0.00501 | 0.00714 | 0.00884 | 0.01000 | 0.01073 | 0.0117 |
| B: + Hoelder h_k | 0.00702 | 0.00983 | 0.01206 | 0.01358 | 0.01452 | |
| C: + exact N_k, k <= 11 | 0.00618 | 0.00844 | 0.01032 | 0.01161 | 0.01242 | |
| D: B + C | 0.00794 | 0.01057 | **0.01273** | 0.01422 | 0.01516 | 0.0165 |
| gap >= (log 2)/n* | 0.1733 | 0.0866 | 0.0433 | 0.0217 | 0.0108 | 0 |

beta* grows with n* and the gap bound shrinks as 1/n*: at strong coupling the criterion trades gap for range. There is no single "largest beta*"; the honest headline is the (n*, beta*) pair, and I take n* = 16.

## 5. Where this sits against the physics and against Osterwalder-Seiler

- **Physics of the criterion.** trackDB (Monte Carlo, 10^3-10^4 sweeps): Delta4(4) is consistent with 0 within +-0.6 up to beta = 2.0 and jumps to 2.3 +- 0.7 at beta = 2.1 (a m_0 ~ 1.76 at beta 2.0, box deconfines above). The criterion is *expected* to hold at n = 4 up to beta ~ 2.0; MC cannot certify 2^-10. The rigorous anchor beta* = 0.0087 (0.0127) is a factor **230 (160)** below that in beta, i.e. the expansion certifies the first 0.4-0.6 % of the strong-coupling range of the criterion. In the natural variable u = I_2/I_1: u(beta*) = 0.0022 vs u(2.0) = 0.433.
- **Osterwalder-Seiler strong-coupling gap [known: Osterwalder-Seiler, Ann. Phys. 110 (1978); Seiler LNP 159].** Their cluster expansion gives, for beta below a (never optimized, very small) threshold, exponential clustering of gauge-invariant observables at a rate of order log(1/beta). The leading strong-coupling glueball mass is a m_{0++} = -4 log u + O(u) = 4 log(4/beta) + ... = **24.5 at beta = 0.0087** [derived from the character expansion; the rigorous OS rate is a constant fraction of this, not re-derived here]. Our rigorous gap at the same beta is (log 2)/16 = **0.043**, about 570 times smaller. Reason: the criterion delivers (log 2)/n* and n* must be large for xi^{4n*} to beat the polymer tail; the expansion itself "knows" the gap is ~ -4 log u but the box-doubling packaging throws that away. At strong coupling our route is strictly worse than OS as a gap bound; its only value is that it is the *same* criterion that operates at the weak-coupling end (trackLA), so the two ends of the bridge are now the same one number Delta4_beta(n) at two couplings, both rigorously controlled only at beta <= 0.0127 (here) and expected (not proved) up to beta ~ 2.0 (MC).
- **Range of the expansion vs range of the criterion.** Rigorously, the expansion converges at least for g e^{2alpha} eD < 1, i.e. beta <~ 0.018; the true radius of convergence of the SU(2) strong-coupling series is believed to be beta ~ 1.5-2 (numerical series work), not proved by anyone. The gap between the two is pure combinatorics (Sec. 7).

## 6. Dead ends (recorded so they are not retried)

1. **u^{area} as the honest weight: no.** The sup-norm (and any norm) bound per plaquette is g ~ 4u, since f_p(1) = sum d_j^2 (I_{2j+1}/I_1). The exact closed-orientable-surface weight d_j^{chi} u^{area} is only for single-representation surfaces; mixed representations and links of multiplicity >= 3 require Clebsch-Gordan bounds, and the per-plaquette gain is at most a factor 4 in beta* (Sec. 7). Hoelder (variant B) recovers 35 % of it rigorously at negligible cost.
2. **Exact enumeration alone does not move the wall.** With N_k exact for k <= 11 (variant C) beta* rises 17 % at n* = 16. The KP sum is a geometric series in q = eD g A/xi; whatever the first K terms are, the tail needs q < 1, i.e. beta < 1/(eD) = 0.018. Only a smaller *growth constant* for the tail helps.
3. **Choosing the incompatibility by plaquette instead of by link** (21 neighbours) costs a factor 2^{1/6} in g; by links (6 per link, <= 2|X| links) is the better bookkeeping and is what is used.
4. **The "contains Y" form of KP is not enough.** Bounding clusters whose support contains a plaquette through sum_{X contains p} (cluster sum containing X) <= sum_{X contains p} alpha |X| diverges; the touches-form with a zero-activity ghost polymer is required and is what KP/Ueltschi/Friedli-Velenik prove.
5. **n* = 2, 3 are excluded for a reason:** on T_2 the full coordinate plane (4 plaquettes) is a closed wrapping set, on T_3 wrapping tubes of area 3L exist (girth 3 of (Z/3)^3). The n >= 4 restriction is where area >= 4L begins.
6. **Fernandez-Procacci instead of KP** would replace e^{a(X)} by the independent-set polynomial of the neighbourhood of X; here a(X) = 2 alpha |X| with alpha ~ 0.02-0.05 already, so e^{2 alpha} = 1.04-1.10 and the gain is below 5 %. Not pursued.

## 7. Computer-assisted extension: how far can beta* go, and at what cost [estimate]

What moved and what did not, measured:
- Hoelder norms (rigorous quadrature, seconds): x1.36 at n* = 16.
- Exact N_k to k = 11 (127 s Python, 1.2e7 search nodes): x1.17; both together x1.44 (0.0088 -> 0.0127).
- The wall at this counting constant: beta < 1/(eD * A) ~ 0.0165-0.018 for *any* K, any n*.

Enumeration cost: the search branches 5-fold per plaquette, so K = 14 ~ 1.5e9 nodes (~5 h Python, ~5 min in C), K = 18 ~ 1e12 nodes (C with canonical forms and the 384-element hypercubic symmetry, days). Gain from K alone: < 1.2x. Not worth it by itself.

What would actually move beta*: a rigorous upper bound lambda_closed on the growth constant of closed connected plaquette sets in Z^4 (the number of closed sets of area k through a plaquette is <= C lambda^k). We use lambda = eD = 54.4; the exact counts N_6 = 4, N_10 = 60, N_11 = 66 and the near-absence of small closed sets say the truth is far smaller (for comparison, closed surfaces in Z^3 relevant to 3D Ising have growth constant ~ 1.7-2 per plaquette; in Z^4 with 6 plaquettes per link, I would guess 10-20 [estimate, no proof]). beta* scales as 1/lambda (times the activity factor): lambda = 20 gives beta* ~ 0.04, lambda = 10 gives ~ 0.09. A rigorous lambda needs a Klarner/Rivest-type concatenation or transfer-matrix argument for closed 4D surfaces; this is a research problem in enumerative combinatorics with no literature I know of, cost months, outcome uncertain. Stacking the maximal activity gain (u instead of g, factor 4, itself a Clebsch-Gordan paper) on top gives the absolute ceiling of this method, **beta* <~ 0.2-0.35 [estimate]**, still 6-10x below beta ~ 2.0 where the criterion is expected to hold and ~ 10x below where the physics of the window starts.

Recommendation for the solve proposal: do not budget for raising beta* by polymer methods. State the strong-coupling anchor as beta* = 0.0087 [proved, Lean numerics] / 0.0127 [proved, exact-rational certificate], gap >= (log 2)/16, and spend on the actual problem, the neutral purity lemma of trackLA Sec. 6 (the crossover 0.013 < beta < 2 in box-size variables). A cheap intermediate deliverable with real value: a *non-rigorous but exact* evaluation of Delta4_beta(4) by the strong-coupling series to high order (closed polymers to area ~ 30 by transfer matrix) to see where the series itself says Delta4(4) crosses 2^-10; that is a number for the proposal's narrative, not a proof.

## 8. Lean inventory (`lean-gap-target/StrongCoupling.lean`, new `lean_lib StrongCoupling` in `lakefile.toml`; `lake build StrongCoupling` clean; `#print axioms` for every theorem = `[propext, Classical.choice, Quot.sound]`; no `sorry`; `Challenge.lean` untouched)

| Theorem | Statement |
|---|---|
| `kp_sum` | sum_{k>=0} c^{k+5} x^{k+6} = c^5 x^6/(1 - c x) for 0 <= c, 0 <= x, c x < 1 (the KP series with counts (eD)^{k-1}, k >= 6) |
| `g_le` | e^{0.0087} - 1 <= 11/1250 |
| `kp_numeric` | 6 (20 e)^5 x^6 / (1 - 20 e x) <= (A-1)/(2A) with x = gA/xi, A = 441/400, xi = 151/200, g = 11/1250, using only e < 2.7182818286 (`Real.exp_one_lt_d9`) and monotonicity in e |
| `d4_numeric` | 288 (A-1)/2 * 16^3 * xi^{64} <= 1/1024 |
| `delta4_assembly` | for n >= 4, lZ(L) = L^4 (F - R_L) + W_L, |R_L| L <= 6 alpha xi^{4L}, |W_L| <= 6 alpha L^3 xi^{4L} (L = n, 2n) ==> |16 lZ(n) - lZ(2n)| <= 288 alpha n^3 xi^{4n} |
| `strong_coupling_certificate` | kp_numeric ∧ d4_numeric ∧ g_le |
| `delta4_le_eta` | the two wrapping bounds at n = 16 with alpha <= (A-1)/2 ==> 16 lZ(16) - lZ(32) <= 1/1024 |

Not in Lean (on paper, Secs. 1-3): the polymer expansion identity, Lemma 1.1-1.2, Lemmas 2.2-2.3 (area bounds), the counting lemma, the Kotecky-Preiss theorem and the ghost-polymer step, the lift/orbit decomposition of log Ztilde. These are standard or elementary and written out; formalizing the geometry of plaquette sets in Z^4 would be a separate project.

## 9. Files

- `trackSC_strong-coupling-anchor_v1.0_11-21-2026.md` (this)
- `trackSC_bound-evaluator_v1.0_11-21-2026.py`, output `trackSC_bound-evaluator-output_v1.0_11-21-2026.txt`: float search over (A, xi) per n*, then exact-rational certificate for every reported row (Fraction arithmetic, e <= 2.7182818286, quadrature with 1e-6 relative margin); checks the Lean constants. Runtime 11 s.
- `trackSC_enumerate-closed-polymers_v1.0_11-21-2026.py`, output `trackSC_enumerate-closed-polymers-output_v1.0_11-21-2026.txt`: complete enumeration of closed connected plaquette sets in Z^4 through a fixed plaquette, area <= 11.
- `lean-gap-target/StrongCoupling.lean`; `lakefile.toml` gained the `StrongCoupling` lib and default target.
- Inputs read: trackDR4, trackLA Secs. 0-6, trackDB analyze output, BoxRecursion.lean header.
