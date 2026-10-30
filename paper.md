---
title: "A certified uniform drift for the SU(2) Migdal-Kadanoff recursion: an invariant cone, entry into the Dobrushin region, and the U(1) contrast"
author: "Turaq Rayn-McLean"
date: "Preprint, version 1.0, October 30, 2026"
abstract: |
  This paper is about the four-dimensional SU(2) Migdal-Kadanoff (MK) recursion, equivalently the hierarchical lattice gauge model in which it is exact, and not about the Wilson lattice measure. That the MK iterates of SU(N) and U(N) weights flow to strong coupling was proven by Ito and by Müller and Schiemann in 1985-1988. We add an explicit, uniform, computer-assisted version for SU(2) with block factor 2. A cone $D_t$ of plaquette weights (nonincreasing in the rotation angle and more disordered than the heat kernel $K_t$ in the likelihood-ratio order) is mapped by one MK step into $D_{t'}$ with $1/t - 1/t' \ge 0.0244$, uniformly over the cone, as long as $t$ is below an explicit threshold, after which the iterate lies in a cone on which Dobrushin's total-variation uniqueness condition for the single-plaquette link specification holds. For the Wilson weight this gives entry after at most $\lceil (\beta_W/2 + 1/6 - 0.29529)/0.02449\rceil + 1$ steps for every $\beta_W \in (0, 3.67]$ (71 steps at $\beta_W = 3.67$). Every link is proven on paper or certified with rigorous interval arithmetic (python-flint/Arb and mpmath). The drift comes from the curvature factor $\theta/\sin\theta$ (the Weyl Jacobian) of SU(2). For U(1) this factor is absent and the one-step drift on Villain kernels is $O(e^{-\pi^2/(4u)}/u^2)$, so no uniform per-step bound of this kind holds there, although the U(1) MK flow also reaches strong coupling eventually. Nothing here is a statement about the lattice or continuum Yang-Mills measure or the Clay problem, and we record a certified counterexample to a natural lemma for transferring the drift to the exact measure.
---

# 1. Introduction

**Migdal-Kadanoff and what is known.** The Migdal-Kadanoff recursion [1-3] is a real-space renormalization map for lattice gauge theory, exact on hierarchical lattices. For SU(2) in four dimensions with block factor $b = 2$ it acts on a single class function $W$ (the plaquette weight) in two moves: *bond moving*, $W \mapsto W^4/\int W^4$, and *decimation*, which replaces the character coefficients $c_n$ of $W$ by $c_n^4$ (the convolution of four copies of $W$). Ito [4] proved permanent confinement in the four-dimensional hierarchical models where the MK recursion is exact, for $G = SU(N)$ and $U(N)$: every nontrivial character coefficient tends to zero from any starting coupling. Müller and Schiemann proved convergence of MK iterations for SU(N) and U(N) in dimensions $d < 4$ [17] (their uniform bound $|g^{(n)} - 1| < \sigma\beta\, l^{n(d-4)}$ gives no decay at $d = 4$), then for a large class of functions on all compact connected Lie groups with an estimate of the rate of convergence, from which they deduced lower bounds on the string tension and mass gap of the hierarchical models [19], and they constructed the continuum limit of the four-dimensional hierarchical SU(2) model [18]. The weak-coupling part of [18] shows, for $\beta$ sufficiently large (the threshold and constants are not made explicit), that one Migdal step reproduces its small-field assumptions with a change in $\beta$ of order one and that $\beta$ eventually decreases under iteration; beyond the weak-coupling region the authors appeal to Ito [4] for convergence to the strong-coupling fixed point. Numerical MK flows for SU(2) and the shift $\Delta\beta_W \approx 1/4$ per doubling are also old [21, 22]. So the qualitative statement "the SU(2) MK flow reaches strong coupling" is not new, and neither is the fact that it also holds for U(1). Kadanoff's bond-moving inequality makes the MK partition function an upper bound on the true one [3, 5]; MK is an approximation with a one-sided relation to the Wilson lattice model, not that model.

**Tomboulis and the Ito-Seiler objection.** Tomboulis [5] proposed to transfer the MK flow to the exact SU(2) lattice measure by interpolating between MK upper and lower bounds and choosing one interpolation parameter that reproduces both the untwisted and the 't Hooft-twisted partition functions (see also his reply [20] and the discussion in [6-8]). Ito and Seiler [6-8] showed that the argument never uses non-abelian structure, so its U(1) version would contradict the Coulomb phase of four-dimensional U(1) [11, 12]. They noted that although MK "cannot distinguish non-abelian groups from abelian ones, the velocities of the convergences ... are very different" [6], and that "any similar argument that does not explicitly make use of the nonabelian nature of the gauge group has to fail" [8]. Kanazawa [23] reached the same conclusion independently, finding that the scheme is "unable to tell the abelian from the nonabelian theory at all", and also showed that a nonvanishing derivative of the interpolating equation does not by itself guarantee that the interpolation path reaches its endpoint.

**What is added here.** (i) An explicit cone $D_t$, defined by two order conditions, that one MK step maps into $D_{t'}$ with $1/t - 1/t' \ge 0.0244$, *uniformly over the cone*, not only along one trajectory. The certified drift $0.0244$ is what the 63-rung ladder of Section 4 gives; the value $0.12$ would follow if the decimation lemma were certified on the continuum of couplings, which we do not do. (ii) A complete proof on the range needed for every Wilson start $\beta_W \le 3.67$, with every non-analytic step certified by interval arithmetic and with an explicit exit into the total-variation Dobrushin region [9, Thm. 8.7]. (iii) An inequality form of the source of the speed difference: the curvature factor $\theta/\sin\theta$ of SU(2) gives a fixed one-step drift, and its absence for U(1) gives an exponentially small one (Section 6). We have read [17] and [18] in full: [17] is restricted to $d < 4$, and [18] controls the four-dimensional SU(2) flow only for $\beta$ sufficiently large, with non-explicit constants, handing over to [4] beyond that; neither gives an explicit per-step bound uniform over a cone or an explicit entry time. We have read [19] only in abstract; if its rate estimate already yields an explicit uniform per-step bound on a comparable class, then the contribution here reduces to the explicit cone, the certified constants, and the explicit Dobrushin entry.

**Caveat on sources.** We did not obtain the full texts of Ito [4] or of Müller and Schiemann [19]. What we say about them comes from their abstracts and from how [18] and Kanazawa [23] describe them, not from reading their proofs. We have therefore not checked their methods against ours, and we cannot rule out that one of them already contains, or directly implies, an explicit per-step bound of the kind given here. The comparisons with [17] and [18] above are from the full texts.

**What is not claimed.** This paper is about the MK recursion only. We do not prove anything about the four-dimensional Wilson lattice Yang-Mills measure, confinement, or a mass gap, and nothing here addresses the Clay Millennium problem [16]. Section 7 states what is missing and gives a certified counterexample to a natural transfer lemma of our own.

# 2. Setup and the cone $D_t$

**Class functions.** An element of SU(2) is conjugate to $\mathrm{diag}(e^{i\theta}, e^{-i\theta})$ with $\theta \in [0, \pi]$, and Haar measure on class functions is $\frac{2}{\pi}\sin^2\theta\, d\theta$. The characters are $\chi_{n/2}(\theta) = U_n(\cos\theta) = \sin((n+1)\theta)/\sin\theta$. A plaquette weight is a class function $W = \sum_{n \ge 0} (n+1)\, c_n\, \chi_{n/2}$, normalized by $c_0 = 1$. The Wilson weight is $W_\beta(\theta) = e^{\beta\cos\theta}$ ($\beta = \beta_W$, action $\frac{\beta}{2}\,\mathrm{tr}\,U$). The heat kernel is
$$K_t(\theta) = \sum_{n\ge 0} (n+1)\, e^{-n(n+2)t/4}\, \chi_{n/2}(\theta), \qquad t > 0,$$
and $t$ plays the role of a coupling ($1/t \approx \beta_W/2$ at weak coupling).

**The MK step.** $\mathcal{B}(W) = W^4/\int W^4$ (bond moving), $\mathcal{D}(W) = W * W * W * W$ (decimation, $c_n \mapsto c_n^4$), $\mathrm{MK} = \mathcal{D} \circ \mathcal{B}$. This is the $b = 2$, $d = 4$ recursion of [4] and of [5] with bond-moving power $\zeta = 4$ and $r = 1$.

**Likelihood-ratio order and the cone.** For positive class functions write $V \preceq W$ if $W/V$ is nondecreasing in $\theta$ on $(0, \pi)$ ($W$ puts relatively more weight at large angles: it is more disordered). Define
$$D_t = \{\, W \ge 0 \text{ class function} : \theta \mapsto W(\theta) \text{ nonincreasing on } [0,\pi],\ \ \theta \mapsto W(\theta)/K_t(\theta) \text{ nondecreasing on } (0,\pi) \,\}.$$
Both conditions are invariant under positive scaling, so normalization plays no role. Larger $t$ means a stronger statement about disorder.

**Notation used in the proof.** $\phi_t = -(\log K_t)'$, $x = \cos\theta$, $L_t(x) = \frac{d}{dx}\log K_t$. For $a > 0$ and $\theta \in (0,\pi)$ let
$$R_\theta = \{(\alpha,\beta) : |\alpha - \beta| \le \theta,\ \theta \le \alpha + \beta \le 2\pi - \theta\},$$
the set of side lengths $(\alpha, \beta) = (d(e,y), d(y,x))$ of geodesic triangles $e, y, x$ on $S^3 = SU(2)$ with $d(e,x) = \theta$, and let $E$, $X$ be the triangle angles at $e$ and $x$:
$$\cos E = \frac{\cos\beta - \cos\theta\cos\alpha}{\sin\theta\sin\alpha}, \qquad \cos X = \frac{\cos\alpha - \cos\theta\cos\beta}{\sin\theta\sin\beta}.$$
The heat-bridge density on $R_\theta$ is $f_0(\alpha,\beta) = K_a(\alpha)K_a(\beta)\sin\alpha\sin\beta$, and
$$g_{a,\theta}(\alpha,\beta) = \tfrac12\phi_a(\alpha)\cos E + \tfrac12\phi_a(\beta)\cos X - \phi_{2a}(\theta).$$

**The quadrant lemma.** For $a > 0$, $\theta \in (0,\pi)$ and $(u,v) \in [0,\pi]^2$,
$$\mathrm{S1}(a,\theta,u,v):\qquad G(u,v) := \iint_{R_\theta,\ \alpha \ge u,\ \beta \ge v} g_{a,\theta}\, f_0 \; d\alpha\, d\beta \;\le\; 0 .$$
$G(0,0) = 0$ exactly (heat-bridge identity), so S1 is tight at one corner.

**The exit region.** For a single-plaquette weight $W > 0$ the conditional law of one link, given all others, has density proportional to $\prod_{p \ni \ell} W(U_p)$ over the 6 plaquettes containing the link. Changing one of the $18$ partner links changes one factor, so the conditional density is multiplied by a function with values in $[m/M, M/m]$, $m = \inf W$, $M = \sup W$. Such a change moves the conditional law by at most $(M - m)/(M + m)$ in total variation, with $\|\mu - \nu\| = \sup_A |\mu(A) - \nu(A)|$ (the distance, not the variation norm, which is twice it): if $d\nu/d\mu$ is proportional to a function with values in $[r, 1/r]$, then $\|\mu - \nu\| \le (1 - r)/(1 + r)$, with the extremal case a two-point law. For $m = 1 - \epsilon$, $M = 1 + \epsilon$ this is the familiar condition $18\sup|W - 1| < 1$. By translation invariance the supremum over links of the row sum of the influence matrix is at most $18(M - m)/(M + m)$, so Dobrushin's uniqueness condition [9, Thm. 8.7] holds when
$$18\,\frac{M - m}{M + m} < 1. \tag{Dob}$$
No Dobrushin threshold for the Wilson coupling itself (such as the refereed $\beta_W < 1/12$ of [13]) is used anywhere: the exit criterion (Dob) is applied directly to the MK output, which is not a Wilson weight. (Dob) is a property of the MK iterate $W_N$ regarded as a single-plaquette weight on $\mathbb{Z}^4$ (18 partner links per link): an explicit strong-coupling yardstick for the flow. It is not a uniqueness statement about the hierarchical model's own measure, whose mass gap is already Müller and Schiemann's [19].

# 3. The theorem

Let $\Delta = 1/50$ and $\sigma(t) = (4/t - 1/2 + \Delta)^{-1}$. Let $T' = 5.7046198$, $\sigma^* = T'/4$, and let the *ladder* be the 63 values $a_k = \sigma^* 2^{-k/14}$, $k = -14, \dots, 48$ (so $a \in [0.132454, 2.852310]$ and $2a_k = a_{k-14}$). Let $t^* = 3.386427\ldots$ be defined by $\sigma(t^*) = \sigma^*$.

**Theorem 1 (uniform drift on the cone).** Let $t_0 \ge 0.499584$ and $W_0 \in D_{t_0}$, and let $W_{j+1} = \mathrm{MK}(W_j)$. Then there are $t_j$ with $W_j \in D_{t_j}$ and, as long as $t_j < t^*$,
$$\frac{1}{t_{j+1}} \le \frac{1}{t_j} - 0.02449 .$$
Consequently $W_j \in D_{T'}$ for all $j \ge N$, with $N \le \lceil (1/t_0 - 1/t^*)/0.02449 \rceil + 1$, and every $W \in D_{T'}$ satisfies (Dob) with
$$18\,\frac{\sup W - \inf W}{\sup W + \inf W} \le 0.99811 .$$

**Corollary 2 (Wilson starts).** For every $\beta_W \in (0, 3.67]$ the MK iterates of the Wilson weight $e^{\beta_W\cos\theta}$ satisfy Dobrushin's uniqueness condition (Dob) after at most $N(\beta_W) = \max(0, \lceil (\beta_W/2 + 1/6 - 1/t^*)/0.02449\rceil) + 1$ steps, with $1/t^* = 0.2952965\ldots$; the closed form $\max(0, \lceil (\beta_W/2 + 1/6 - 0.29529)/0.02449\rceil) + 1$ rounds $1/t^*$ down and so can only overcount (checked against the exact count on the grid $\beta_W = k\cdot10^{-5}$ in `exit_condition.py`): for example $N \le 41$ at $\beta_W = 2.2$ (the usual start of the scaling window) and $N \le 71$ at $\beta_W = 3.67$. The bound is linear in $\beta_W$, consistent with dimensional transmutation.

*Proof of the corollary.* By Lemma L1 below, $W_\beta \in D_{t_0}$ with $1/t_0 = \beta/2 + 1/6 \le 2.0017$, i.e. $t_0 \ge 0.499584$. Apply Theorem 1 (if $t_0 \ge t^*$ one step suffices). $\square$

*Remarks.* (a) The drift $0.0244$ is a lower bound produced by rounding to the ladder; before rounding, the bond-move certificate gives $1/t - 1/(4\sigma(t)) = 1/8 - \Delta/4 = 0.12$, close to the principal-part value $1/8$ (Section 4, L2b), which corresponds to $\Delta\beta_W \approx 1/4$ per doubling, near the one-loop value $8 b_0 \ln 2 = 0.2575$. Certified individual Wilson trajectories reach (Dob) much sooner (9 steps from $\beta_W = 2.5$, interval arithmetic in `mk_trajectories.py`). (b) The chain uses $\beta_W$ only through $t_0$; its two constraints are $1/t \le 2.0017$ (drift bound and smallest ladder rung) and $t \ge 0.48828125$ (lower end of the certified bond-move range). Hence the range $(0, 3.67]$; the scaling window $[2.2, 3.67]$ is where the statement is of most interest, not a limitation of the proof. (c) The decimation lemma is certified only at the 63 ladder couplings, not on the continuum of couplings; this is why the theorem's drift is $0.0244$ and not $0.12$.

# 4. The proof chain

Each MK step from $W \in D_t$ runs as follows. Replace $t$ by $\tilde t = \min(t, t^*)$ (nesting). Bond moving gives $\mathcal{B}(W) \in D_{\sigma(\tilde t)}$. Round down to the largest rung $a' \le \sigma(\tilde t)$ (nesting). Decimation is $(Y*Y)*(Y*Y)$ with $Y = \mathcal{B}(W)$; the decimation lemma at the rung $a'$ gives $Y * Y \in D_{2a'}$, and at the rung $2a'$ gives $\mathrm{MK}(W) \in D_{4a'}$. Since $a' \ge 2^{-1/14}\sigma(\tilde t)$,
$$\frac{1}{4a'} \le 2^{1/14}\Big(\frac1t - 0.12\Big), \qquad \frac1t - \frac{1}{4a'} \ge 0.12\cdot 2^{1/14} - (2^{1/14}-1)\cdot 2.0017 \ge 0.02449,$$
and if $t \ge t^*$ the step lands in $D_{4\sigma^*} = D_{T'}$. All bond-move inputs lie in $[0.499584, t^*] \subset [0.48828125, 3.4034]$.

| link | statement | status | where |
|---|---|---|---|
| L0 nesting | $K_s/K_r$ nondecreasing in $\theta$ for $s > r$; hence $D_s \subset D_r$ | PROVEN | Lemma 4.1 |
| L1 Wilson start | $e^{\beta\cos\theta} \in D_{t_0}$, $1/t_0 = \beta/2 + 1/6$, all $\beta > 0$ | PROVEN | Lemma 4.2 |
| R0 ladder | the chain needs the decimation lemma only at the 63 rungs; drift $\ge 0.02449$ | PROVEN | above; `exit_condition.py` checks the numbers |
| L2a bond move, reduction | $W \in D_t$ and $K_t^4 \succeq K_\sigma$ imply $\mathcal{B}(W) \in D_\sigma$ | PROVEN | Lemma 4.3 |
| L2b bond move, kernel | $K_t^4/K_{\sigma(t)}$ nondecreasing, $t \in [0.48828125, 3.4034]$ | CERTIFIED | C1, `bond_move_certificate.py` |
| L3a decimation, monotone half | $F, G \ge 0$ nonincreasing $\Rightarrow F*G$ nonincreasing | PROVEN | Lemma 4.4 |
| L3b-1 score bound | $-H'/H \le \mathbb{E}_m[\frac12\phi_a(\alpha)\cos E + \frac12\phi_a(\beta)\cos X]$ for $H = Y_1 * Y_2$, $Y_i \in D_a$ | PROVEN | Lemma 4.5 |
| L3b-3 quadrant reduction | S1$(a,\theta,\cdot,\cdot)$ implies the score lemma at $(a,\theta)$ | PROVEN | Lemma 4.6 |
| L3b-4 | S1 on all rungs, $\theta \in [\theta_L(a), \theta_R(a)]$ | CERTIFIED | C2, `quadrant_lemma_middle.py` |
| L3b-4 | S1 on all rungs, $\theta \in (0, \theta_L(a)]$ | CERTIFIED | C3, `quadrant_lemma_endpoints.py` |
| L3b-4 | S1 on rungs $k \le 37$ ($a \ge 0.2283$), $\theta \in [\theta_R(a), \pi)$ | CERTIFIED | C4, `quadrant_lemma_endpoints.py` |
| L3b-4 | S1 on rungs $k = 38..48$ ($a \le 0.2173$), $\theta \in [\theta_R(a), \pi)$ | CERTIFIED | C5, `quadrant_lemma_high_end.py` |
| L4 exit | every $W \in D_{T'}$ satisfies (Dob), $18(M-m)/(M+m) \le 0.99811$ | PROVEN + CERTIFIED | Lemma 4.7, `exit_condition.py` |

The certified middle range satisfies $\theta_L(a) \le 0.0727$ and $\theta_R(a) \ge 3.0925$ on every rung; the endpoint certificates overlap it by two grid cells of width $\pi/1600$ on each side.

**Lemma 4.1 (L0).** With $q = e^{-t/4}$, $a_n = q^{2n-1}$, $u_n(x) = 1 + a_n^2 + 2a_n x$ and $b_n = 2a_n/u_n$, the Jacobi triple product gives the cancellation-free factorization
$$K_t(x) = C(t)\prod_{n\ge1} u_n(x)\cdot B(x), \qquad B = \sum_n b_n, \qquad L_t = B - \frac{\sum_n b_n^2}{B}.$$
Since $\partial b_n/\partial a_n > 0$ and $B^2\,\partial_{b_j}(B - S_2/B) = (B - b_j)^2 + \sum_{i\ne j} b_i^2 \ge 0$, $L_t(x)$ is nonincreasing in $t$, so $\frac{d}{dx}\log(K_s/K_r) \le 0$ for $s > r$. Hence $W/K_r = (W/K_s)(K_s/K_r)$ is nondecreasing in $\theta$ when $W/K_s$ is. $\square$

**Lemma 4.2 (L1).** $\log K_t$ is concave in $x = \cos\theta$: with $p_n = b_n/B$, $\frac{d^2}{dx^2}\log K_t = B^2(2\sum p^3 - \sum p^2 - (\sum p^2)^2) \le 0$ by $\sum p^3 \le (\sum p^2)^{3/2}$ and AM-GM. So $e^{\beta x}/K_t$ is nonincreasing in $x$ iff $\beta \le L_t(1)$. Poisson summation gives $L_t(1) = 2/t - 1/3 + \varepsilon(t)$ with
$$\varepsilon(t) = \frac{4}{3t}\,\frac{\sum_{m\ne0} (y^2/t)(2y^2/t - 3)\,e^{-y^2/t}}{\sum_m (1 - 2y^2/t)\,e^{-y^2/t}}, \quad y = 2\pi m,$$
every term of which is $\ge 0$ for $t \le 8\pi^2/3$. At $1/t_0 = \beta/2 + 1/6$ we have $t_0 < 6$, so $L_{t_0}(1) \ge \beta$. The Wilson weight is nonincreasing in $\theta$. $\square$

**Lemma 4.3 (L2a).** If $W/K_t$ is nondecreasing then so is $W^4/K_t^4 = (W/K_t)^4$; if moreover $K_t^4/K_\sigma$ is nondecreasing, $W^4/K_\sigma$ is the product of two nondecreasing positive functions. $W^4$ is nonincreasing if $W$ is. $\square$

*Why L2b holds (principal part).* Let $P_t(\theta) = (\theta/\sin\theta)\,e^{-\theta^2/t}$, the heat kernel without its $2\pi$ images. Then $\frac{d}{d\theta}\log(P_t^k/P_s) = (k-1)(1/\theta - \cot\theta) - 2\theta(k/t - 1/s)$, and the Mittag-Leffler expansion $1/\theta - \cot\theta = \sum_{j\ge1} 2\theta/(j^2\pi^2 - \theta^2) \ge \theta/3$ shows $P_t^k \succeq P_s$ iff $1/s \le k/t - (k-1)/6$. With $k = 4$ followed by decimation (a four-factor convolution) this is the drift $1/t - 1/(4s) = (k-1)/(6k) = 1/8$: the $\theta^2/6$ term of $\log(\theta/\sin\theta)$ raised to the power $k - 1$. The full kernel loses an exponentially small amount near $\theta = 0$, which is why the certificate C1 uses a fixed loss $\Delta = 1/50$. In the variable $x$, L2b is equivalent to $4L_t - L_\sigma \le 0$ on $[-1, 1]$, i.e. $4\,e_2(t)B(\sigma) \le e_2(\sigma)B(t)$ with $e_2 = \sum_{i<j} b_ib_j$ (both sides positive sums), and the binding point is $x = 1$, where $4L_t(1) - L_\sigma(1) = -2\Delta + O(e^{-4\pi^2/t})$.

**Lemma 4.4 (L3a).** For $d(e,x) < d(e,x')$ let $\sigma$ be the reflection of $\mathbb{R}^4$ exchanging $x$ and $x'$ (an isometry of $S^3$ preserving Haar measure) and $H_x$ the open half-sphere containing $x$ (and $e$). Then
$(F*G)(x) - (F*G)(x') = \int_{H_x} [F(d(e,y)) - F(d(e,\sigma y))]\,[G(d(y,x)) - G(d(\sigma y,x))]\,dy \ge 0.$ $\square$

**Lemma 4.5 (L3b-1).** Let $Y_i = K_a\rho_i \in D_a$ ($\rho_i$ nondecreasing), $H(\theta) = \int Y_1(d(e,y))\,Y_2(d(y,x))\,dy$, and let $m$ be the heat-bridge law tilted by $\rho_1(\alpha)\rho_2(\beta)$. Differentiating once by moving $x$ away from $e$ and once by moving $e$ away from $x$, and averaging with weights $\frac12$,
$$-\frac{H'}{H} = \mathbb{E}_m\Big[\tfrac12\phi_a(\alpha)\cos E + \tfrac12\phi_a(\beta)\cos X\Big] - \tfrac12\mathbb{E}_m[(\log\rho_1)'(\alpha)\cos E] - \tfrac12\mathbb{E}_m[(\log\rho_2)'(\beta)\cos X].$$
The reflection through $e$ orthogonal to the geodesic $e \to x$ fixes $\alpha$, flips $\cos E$, and does not decrease $d(y,x)$ on $x$'s side; since $Y_2$ is nonincreasing, the second expectation is $\ge 0$, and likewise the third. Under the untilted heat bridge the remaining mean equals $\phi_{2a}(\theta)$. $\square$

So $Y_1 * Y_2 \in D_{2a}$ follows from the *score lemma* $\mathbb{E}_m[\frac12\phi_a(\alpha)\cos E + \frac12\phi_a(\beta)\cos X] \le \phi_{2a}(\theta)$ for all $\theta$, because $\frac{d}{d\theta}\log(H/K_{2a}) = H'/H + \phi_{2a}$.

**Lemma 4.6 (L3b-3).** Write $\rho_i(s) = \int \mathbf 1[u \le s]\,d\nu_i(u)$ with $\nu_i = \rho_i(0)\delta_0 + d\rho_i \ge 0$. By Fubini,
$$\iint_{R_\theta} \rho_1(\alpha)\rho_2(\beta)\,g\,f_0 = \iint G(u,v)\,d\nu_1(u)\,d\nu_2(v),$$
so S1$(a,\theta,\cdot,\cdot)$ implies the score lemma at $(a,\theta)$ for every pair of nondecreasing tilts (in particular for $Y_1 \ne Y_2$, which the four-factor convolution needs). $\square$

**Lemma 4.7 (L4).** Let $W \in D_T$. $K_T$ is nonincreasing in $\theta$ ($L_T = 2e_2/B \ge 0$, Lemma 4.1), so for $0 < \theta_1 < \theta_2 < \pi$, $W(\theta_1)/W(\theta_2) \le K_T(\theta_1)/K_T(\theta_2) \le K_T(0)/K_T(\pi)$, since $W/K_T$ is nondecreasing; hence $\inf W/\sup W \ge K_T(\pi)/K_T(0) =: \rho(T)$, with no assumption on the endpoint values. As $(M-m)/(M+m)$ is decreasing in $m/M$, (Dob) holds whenever $\rho(T) > 17/19$. At $T = T'$, interval arithmetic with an explicit tail bound gives $\rho(T') \in [0.8949259966, 0.8949259967] > 17/19 = 0.8947368\ldots$ and $18(1-\rho)/(1+\rho) \le 0.99811$. $\square$

*A correction.* An earlier version of this exit step used the bound $\sup|W - 1| \le K_T(0) - 1$ (valid for positive definite $W \in D_T$ of mean one) and the threshold $T_D$ defined by $K_{T_D}(0) - 1 = 1/18$, with $T_D$ recorded as lying in $[5.7046197, 5.7046198]$; that interval was an 8-digit display of a correct enclosure, rounded in the wrong direction. The certified value is $T_D \in [5.70461982, 5.70461983]$, so the ladder end $T' = 5.7046198$ lies $2.8\times10^{-8}$ below $T_D$ and that bound misses strict inequality by $18(K_{T'}(0) - 1) - 1 = 2.1\times10^{-8}$. The ratio form of Lemma 4.7 has margin $1.9\times10^{-3}$ at $T'$ and needs no positive definiteness, so no certificate had to be recomputed.

# 5. The certificates

The certificates follow the template of computer-assisted renormalization-group proofs [14]. All of them follow the same discipline: the statement, the pass criteria and the *kill checks* were written down before any certification code was run; any failed kill check would have discarded the claim. Development runs after that point changed engineering (quadrature order, chart choices, refinement) but never the statement, the method class, or the kill checks.

**C1: bond-move kernel inequality (L2b).** Statement: $4e_2(t)B(\sigma(t)) < e_2(\sigma(t))B(t)$ on $x \in [-1, 1]$ for $t \in [0.48828125, 3.4034]$. The $a_n$ and $1 - a_n$ are enclosed with mpmath interval arithmetic at 40 digits; $b_n$ is formed without cancellation; $B$ and $e_2$ are positive dynamic-programming sums, monotone in $t$ and $x$, so on a box their extreme values sit at corners; the tail $n > N$ ($a_{N+1} \le e^{-60}$) is bounded explicitly; all float64 rounding is covered by a relative inflation $10^{-10}$, at least 200 times the a-priori rounding bound. Dyadic $t$-slabs and $x$-cells cover the range with no gaps: 6,392 $t$-slabs, 1,496,246 boxes.

**C2: S1, middle range (L3b-4).** S1 is reduced to one-dimensional integrals by integrating the $\alpha$-derivative terms by parts:
$$G(u,v) = \frac{J(u,v) + J(v,u)}{2\sin\theta} - \phi_{2a}(\theta)\,M_c(u,v),$$
with $J$, $M_c$ integrals in $\beta$ of products of $G_p(s) = K_a(s)\sin s$ (up to a constant), $\bar P(s) = \int_s^\pi G_p$ and cosines, whose breakpoints are all grid points. Node values use 4-point Gauss-Legendre per cell with the rigorous remainder $h^9 (4!)^4/(9(8!)^3)\sup|F^{(8)}|$; all transcendental values come from Arb (python-flint, 160 bits), $G_p$ and $\bar P$ from the image (Gaussian) sum with $|k| \le 3$ and the rest bounded by $10^{-60}$; bulk arithmetic is float64 interval arithmetic with one-ulp outward rounding per operation. Between nodes, $\sup G \le \max(\text{8 corners}) + \frac{h_\theta^2}{8}\sup|G_{\theta\theta}| + \frac{h_u^2}{8}(\sup|G_{uu}| + \sup|G_{vv}|)$, with second-derivative bounds from Arb box enclosures; zones where $g$ has a certified sign close whole quadrants. Coverage: 63 rungs, 3,150 block records, 27,738 $\theta$-cells, $8.68\times10^8$ $(u,v)$-cells; largest remainder/corner ratio used $0.9997 < 1$.

**C3: S1, low end $\theta \to 0$.** Coordinates $s = (\alpha+\beta)/2$, $\tau = (\alpha - \beta)/\theta$ turn $R_\theta$ into a rectangle and $g f_0/\theta$ into a cancellation-free expression, smooth at $\theta = 0$. Corner additivity ($G(u,v) = \Gamma(u) + \Gamma(v)$ for $u + v \le \theta$), a slab bound for $|u - v| < \theta$, sign zones, and cancellation-aware interpolation bounds in $u$ and in $\theta$ cover $(0, \theta_L + 2\pi/1600]$ on all 63 rungs, including the first cell down to $\theta = 0$ by an explicit uniform remainder (no sampling of the limit). Largest error/corner ratio $0.255$.

**C4, C5: S1, high end $\theta \to \pi$.** With $\varepsilon = \pi - \theta$ and antipodal coordinates, $g f_0 = \tau Y_1 + \varepsilon Y_2$ with explicit cancellation-free $Y_1$, $Y_2$, and $G = O(\varepsilon^2)$. We prove the limit $\Gamma(u)/\varepsilon^2 \to \int_u^\pi B - E(u)/6$ with $E(s) = (\phi_a(s) + \phi_a(\pi - s))\,G_p(s)\,G_p(\pi - s) \ge 0$ and an explicit band term $B$ with $\int_0^\pi B = 0$; windows split into wide ($G = \Gamma(u) + \Gamma(v)$), empty, and narrow (a triangle formula with limit $-E(s_0)(1-\eta)^2(2+\eta)/12$). A vertex chart (including $\varepsilon = 0$), a middle chart, node values with jets, and a narrow-strip bound certify rungs $k \le 37$ (C4, $2.58\times10^6$ node cells, largest error/corner $0.975$). On the 11 smallest rungs the first-order $\varepsilon$-Lipschitz term of the node chart does not see a cancellation by a factor $\sim10^3$ in the band integrand; C5 replaces it by second-order interpolation in $\varepsilon$,
$$F \le \max(\text{corners}) + \tfrac{h^2}{8}\big(\sup|F_{uu}| + \sup|F_{\varepsilon\varepsilon}|\big), \qquad F = \Gamma/\varepsilon^2,$$
with $F_{\varepsilon\varepsilon}$ bounded by cancellation-free divided-difference remainders and the $\varepsilon = 0$ corner of the first cell given by the proven limit. C5 certifies all node cells (42,334 to 42,388 per rung, largest remainder/corner $0.546$), the vertex chart and the narrow strip on rungs 38 to 48, and re-certifies rung 37.

**Kill checks (all passed).** (a) *Independent values.* Enclosures were compared with independent high-precision values from different formulas: C1 enclosures against 50-digit character-series values; C2 to C5 node enclosures against a 30-digit two-dimensional $(\alpha,\beta)$ quadrature at 8 or more points per certificate (relative widths $10^{-7}$ to $10^{-12}$); Arb tables of $G_p$, $\bar P$, $\phi$ and their derivatives against mpmath; the limit formulas against 30-digit quadrature. (b) *False targets must fail.* Each certifier was run on a deliberately false strengthened statement and had to reject it: C1 with $\Delta = -1/50$; C2 with margin $0.01$ at the worst rung (true margin about $0.006$; 23,532 failing cells), while margin $0.003$ passes; C3 with margin $0.03$; C4 and C5 with $\Gamma/\varepsilon^2 + 1.3\,E/6 \le 0$ (rejected on 42,388 of 42,388 cells at rung 48), while $c = 0.5$ passes on all but 112 cells. (c) *Overlaps.* The middle-range code re-certifies the two cells adjacent to each endpoint certificate. (d) *Consistency.* The $\varepsilon$-second-difference of node values never exceeds the certified $F_{\varepsilon\varepsilon}$ bound (0 of 39,220 triples at rung 48), and the proven limits match node values to the expected order.

**Floating point near $\theta = \pi$.** The character series of $K_a$ cancels catastrophically near $\theta = \pi$ for small $a$: about $\theta^2/(2a\ln 10)$ decimal digits are lost, roughly 16 at $a = 0.13$, $\theta \approx 3$, i.e. all of double precision. Every certificate therefore evaluates $K_a$ and its derivatives from the image (Gaussian) sum or the Jacobi product form, never from the character series, and anyone re-implementing the checks in double precision should do the same.

**Which kill checks are re-exercised downstream.** C5 inherits the node values of C2 and the charts of C3/C4. Its own run re-exercises the overlap check with C2 (K3) and the containment of C2 node values in independent quadrature at two high-end nodes (K1d); the false-target and table-containment checks of C2 and C3/C4 are not re-run by C5 and stand on their own runs (repeated in the re-verification below).

**Disclosures.** (i) The production run of C2 used python-flint's default series length (10), which truncates the Taylor part of one table (`phi_cells`, used only in second-derivative bounds) at degree 9 while its Cauchy remainder starts at degree 12. The omitted terms are at most $1.1\times10^{-14}$ relative to the bounded quantity, far below the certificate's slack. All endpoint certificates ran the middle-range code with series length 24, and the published code sets 24; the re-verification below re-certifies randomly chosen C2 blocks with it. (ii) C1 uses mpmath interval arithmetic and float64 with a-priori rounding inflation rather than Arb. (iii) Section 4 records the exit correction.

**Re-verification for this preprint.** With the published code, a fresh empty cache and no cached result read back, on October 30, 2026: C1 was recomputed in full (479 s); the C2 log was checked for coverage and 8 randomly chosen blocks ($N = 400, 800, 1600$) were re-certified from scratch with series length 24; the C3/C4 log was checked and two low ends and one high end re-certified from scratch; the C5 log was checked and rung 48, the hardest rung, recomputed from scratch with identical cell counts and remainder ratio (201 s); all kill checks of C2 to C5 were re-run and passed; the exit computation passed. The full production runs (several hours each) were not repeated. The side claims outside the chain have their own scripts, also run for this preprint: `mk_trajectories.py` (individual SU(2) and U(1) MK trajectories from Wilson starts, Remark (a) and Section 6) and `twist_counterexample.py` (the counterexample of Section 7). Commands, outputs and times are in `README.md`.

# 6. The U(1) contrast

For U(1) the class functions are functions of one angle, Haar measure is $d\theta$, and the Villain kernel $V_u$ (coefficients $e^{-n^2 u}$) is a periodized Gaussian with no Jacobian factor.

**The curvature term is absent.** For SU(2), $K_t = C_t\,G_t/\sin\theta$ with $G_t = \sum_m (\theta + 2\pi m)e^{-(\theta+2\pi m)^2/t}$, so the core is $k_t = (\theta/\sin\theta)e^{-\theta^2/t}$. The factor $\theta/\sin\theta$ is the square root of the inverse Weyl density $\sin^2\theta/\theta^2$; it comes from the root of SU(2), and a torus has none. With $1/s = 4/t - 1/2$,
$$\frac{k_t^4}{k_s} = \Big(\frac{\theta}{\sin\theta}\Big)^3 e^{-\theta^2/2},$$
which is strictly increasing on $(0,\pi)$, because $\log(\theta/\sin\theta) = \sum_{k\ge1}\zeta(2k)\theta^{2k}/(k\pi^{2k})$ has leading coefficient exactly $1/6$. For U(1) the corresponding core ratio is identically 1 and the principal-part drift is 0.

**The U(1) drift is exponentially small.** Measure the coupling of a U(1) weight by $u(W) = -\log c_1(W)$, exact on Villain kernels. For every $u > 0$, bond moving gives $c_1(V_u^4/\!\int V_u^4) \ge e^{-u/4} - 2\lambda$ with $\lambda \le \vartheta_3(e^{-\pi^2/(4u)})^3 - 1$, so after decimation $u_{\mathrm{new}} \le -4\log(e^{-u/4} - 2\lambda)$ and, at weak coupling,
$$\frac{1}{u} - \frac{1}{u_{\mathrm{new}}} = O\!\Big(\frac{e^{-\pi^2/(4u)}}{u^2}\Big),$$
against the fixed $1/8$ (in $1/t$) for SU(2). (Proof: split $V_u^4$ into the diagonal winding sum, proportional to $V_{u/4}$, and the nonnegative off-diagonal part, whose relative mass is bounded by Cauchy-Schwarz on the winding numbers.)

**Numbers.** Start from the U(1) Wilson weight $e^{\beta\cos\theta}$ at $\beta = 2$ (deep in the Coulomb phase of the true lattice theory). An interval-arithmetic MK trajectory (`mk_trajectories.py`) gives $c_1 = 0.6978$ at the start, $0.7650$ after one step (the first step moves toward weaker coupling), $0.7678$ after two, and $c_1 \in [0.76799535, 0.76799535]$ after 13 steps: no visible motion after the second step. In floating point (same script, (Dob) tested on a 4096-point grid), starts at $\beta = 1.2$ and $2.0$ have not entered the Dobrushin region after 3,000 steps, while $\beta = 1.0$ enters after 1,397. By the theorems of Ito [4] and Müller-Schiemann [19] the U(1) MK iteration still flows to strong coupling eventually; what U(1) lacks is a uniform positive per-step drift of the kind in Theorem 1, which is Ito and Seiler's "velocities of the convergences" made quantitative. The SU(2) statement of Theorem 1 is a rate statement, and its source is a quantity that vanishes identically for abelian groups. On the MK (upper bound) side this is a non-abelian input of the kind the Ito-Seiler objection asks for; it says nothing about the exact measure, where the objection applies.

# 7. What does not follow

**MK is not the lattice theory.** MK with bond-moving power $\zeta = b^{d-2}$ gives an upper bound on the partition function, and $\zeta = 1$ a lower bound [5]. The curvature drift comes entirely from bond moving (exponent $\zeta - 1$); the lower bound has no curvature content. Two-sided bounds on $Z$ do not control the conditional laws of the blocked measure, which is what a Dobrushin argument for the lattice theory needs. Theorem 1 says nothing about the four-dimensional lattice Yang-Mills measure, its string tension, or its mass gap, and nothing about the continuum limit.

**The transfer step (open).** Carrying the drift from MK to the exact measure would require, inside Tomboulis's scheme, a common interpolation parameter for the twisted and untwisted partition functions. Reading Tomboulis's Proposition V.2 [5], that parameter exists if and only if the comparison inequality
$$\text{(C)}\qquad \frac{Z^-_\Lambda}{Z_\Lambda}(W) \;\ge\; \frac{Z^-_{\Lambda^{(n)}}}{Z_{\Lambda^{(n)}}}\big(c^U(n)\big)$$
holds between the fine lattice and the $n$-times MK-coarsened lattice; the derivative inequality $A \ge A^+$ only makes it unique. The following reductio is Ito and Seiler's [6-8]; we only make the chain explicit. If (C) held for U(1) for every $\beta$ and every box, then by the MK flow to zero coefficients [4, 19], the strong-coupling expansion [15], and the Tomboulis-Yaffe bound [10] carried to U(1) with the central element $-1$, charge-one Wilson loops would obey an area law at every $\beta$, contradicting the Coulomb phase at large $\beta$ [11, 12]. Hence (C) cannot hold for U(1) at all $\beta$, and a proof of (C) for SU(2) must use a property U(1) lacks. This is conditional on three points we have not settled: the MK flow theorem must be applied to the weight for which the Coulomb phase is proven (Villain in [11, 12]; [17] is stated for the Wilson action, for [4] we have not checked which weights are covered, and [19] is stated for a large class of functions whose coverage of the Villain kernel we have not checked); the Tomboulis-Yaffe bound was proven for SU(2) and its carry-over to U(1) was not re-derived; and the Coulomb threshold in [11, 12] is not explicit, so a group-blind proof of (C) restricted to a bounded window of $\beta$ (for example the window of Theorem 1) is refuted only if that threshold lies inside the window, which is not known.

**A certified counterexample to a natural transfer lemma of our own.** Before the analysis above we had proposed the following candidate monotonicity as a route toward a transfer. It is our lemma, not a step of [5]; by the equivalence above it could at most have given uniqueness of the interpolation parameter, not its existence.

> **Lemma Y\*.** On a periodic four-dimensional box with even sides and an 't Hooft twist, if $W_1, W_2 > 0$ are positive definite and $W_2/W_1$ is nondecreasing in $\theta$, then $Z^-(W_2)/Z(W_2) \ge Z^-(W_1)/Z(W_1)$.

It is false. On the periodic $2^4$ box, with $\epsilon = 10^{-20}$,
$$W_1 = 1 + \epsilon h_1,\ \ h_1 = 10.1\,\chi_{1/2} + \chi_1 + 80\,\chi_{3/2} + 0.5\,\chi_2 + 0.1\,\chi_{5/2} + 0.01\,\chi_3, \qquad W_2 = W_1\,(1 + \epsilon q),\ \ q = -10\,\chi_{1/2} + \chi_{3/2},$$
both weights are positive definite and positive, $1 + \epsilon q$ is nondecreasing in $\theta$ ($q'(x) = -24 + 24x^2 \le 0$ on $[-1,1]$), and exact rational arithmetic with a proven enclosure lemma (the minimal twist-sensitive sets on this box are the four flat sheets of 4 plaquettes, so with $W = b_0(1 + \epsilon h)$, $H = \sum_n |b_n(h)|(n+1)$ and $\Phi_4(h) = \sum_{j \text{ half-integer}} (b_j(h)/(2j+1))^4$ one has $Z - Z^- = 8\epsilon^4\Phi_4(h) + E$ with $|E| \le 2\sum_{k>4}\binom{96}{k}(\epsilon H)^k$ and $|Z/b_0^{96} - 1| \le \sum_{k\ge1}\binom{96}{k}(\epsilon H)^k$; the cycle structure is checked by enumeration) gives
$$\frac{Z^-}{Z}(W_1) - \frac{Z^-}{Z}(W_2) \ge 5.99\times10^{-76} > 0 .$$
The mechanism: likelihood-ratio order controls monotone observables, such as $\chi_{1/2}$, but the twist sees every half-integer spin, and $\chi_{3/2}$ is not monotone in $\theta$. The weight is unphysical (spin-$3/2$ content far above spin $1/2$, at extreme strong coupling), so special cases along the Wilson line or along the MK interpolation segment are not refuted. The same pair violates the analogue of Y\* on spheres, tori, genus-2 surfaces and "pillow" complexes (exact values, same script). An earlier random test of 658 likelihood-ratio-ordered pairs in two dimensions had found no violation; the violating set is thin, and the two-dimensional form of Y\* is false as well. The certificate is `code/twist_counterexample.py` (exact rational arithmetic, under a second; it also checks the enclosure against the exact value on the $2\times2$ torus).

**Summary of what remains open.** (G3) a non-abelian comparison inequality of type (C), or any other way to carry the MK drift to the exact measure; the passage from such an order-parameter statement to single-link conditionals of the blocked measure; and everything between the lattice and the continuum. None of this is addressed here.

# References

[1] A. A. Migdal, Recursion equations in gauge field theories, Zh. Eksp. Teor. Fiz. 69 (1975) 810 [Sov. Phys. JETP 42 (1975) 413].

[2] A. A. Migdal, Phase transitions in gauge and spin-lattice systems, Zh. Eksp. Teor. Fiz. 69 (1975) 1457 [Sov. Phys. JETP 42 (1975) 743].

[3] L. P. Kadanoff, Notes on Migdal's recursion formulas, Ann. Phys. 100 (1976) 359.

[4] K. R. Ito, Permanent quark confinement in 4D hierarchical lattice gauge theories of Migdal-Kadanoff type, Phys. Rev. Lett. 55 (1985) 558.

[5] E. T. Tomboulis, Confinement for all values of the coupling in four-dimensional SU(2) gauge theory, arXiv:0707.2179.

[6] K. R. Ito, E. Seiler, On the recent paper on quark confinement by Tomboulis, arXiv:0711.4930.

[7] K. R. Ito, E. Seiler, Further discussion of Tomboulis' approach to the confinement problem, arXiv:0803.3019.

[8] K. R. Ito, E. Seiler, Critical discussion of Tomboulis's approach to the confinement problem, PoS Confinement8 (2008) 034, arXiv:0901.4246.

[9] H.-O. Georgii, Gibbs Measures and Phase Transitions, de Gruyter, Berlin (1988), Theorem 8.7.

[10] E. T. Tomboulis, L. G. Yaffe, Finite temperature SU(2) lattice gauge theory, Commun. Math. Phys. 100 (1985) 313.

[11] A. H. Guth, Existence proof of a nonconfining phase in four-dimensional U(1) lattice gauge theory, Phys. Rev. D 21 (1980) 2291.

[12] J. Fröhlich, T. Spencer, Massless phases and symmetry restoration in abelian gauge theories and spin systems, Commun. Math. Phys. 83 (1982) 411.

[13] H. Shen, R. Zhu, X. Zhu, A stochastic analysis approach to lattice Yang-Mills at strong coupling, Commun. Math. Phys. 400 (2023) 805-851, arXiv:2204.12737.

[14] O. E. Lanford III, A computer-assisted proof of the Feigenbaum conjectures, Bull. Amer. Math. Soc. 6 (1982) 427.

[15] G. Münster, High temperature expansions for the free energy of vortices, respectively the string tension in lattice gauge theories, Nucl. Phys. B 180 (1981) 23-60.

[16] A. Jaffe, E. Witten, Quantum Yang-Mills theory, Clay Mathematics Institute problem description (2000).

[17] V. F. Müller, J. Schiemann, Convergence of Migdal-Kadanoff iterations in non-abelian lattice gauge models, Commun. Math. Phys. 97 (1985) 605-614.

[18] V. F. Müller, J. Schiemann, Continuum limit of a hierarchical SU(2) lattice gauge theory in 4 dimensions, Commun. Math. Phys. 110 (1987) 261-286.

[19] V. F. Müller, J. Schiemann, Convergence of Migdal-Kadanoff iterations: a simple and general proof, Lett. Math. Phys. 15 (1988) 289-295.

[20] E. T. Tomboulis, Reply to arXiv:0711.4930 by Ito and Seiler, arXiv:0712.2620.

[21] M. Nauenberg, D. Toussaint, Migdal-Kadanoff recursion relations in SU(2) and SU(3) gauge theories, Nucl. Phys. B 190 (1981) 217-235.

[22] K. M. Bitar, S. Gottlieb, C. K. Zachos, Phase structure and renormalization trajectories of lattice SU(2) gauge theory, Phys. Rev. D 26 (1982) 2853.

[23] T. Kanazawa, A theorem concerning twisted and untwisted partition functions in U(N) and SU(N) lattice gauge theories, arXiv:0805.2742.

Software: python-flint 0.9.0 (Arb ball arithmetic), mpmath 1.3.0, NumPy 2.2, SciPy 1.16.

