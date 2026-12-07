# Track AC: averaged (probability-weighted) curvature via stochastic localization, for the neutral purity lemma, 4D lattice SU(2) (v1.0, 11-22-2026)

One idea. trackCV and trackMS killed every POINTWISE curvature criterion (one-shot quotient Bakry-Emery, per-scale fine-given-coarse Bakry-Emery, Holley-Stroock on fine conditionals) for beta_W >= 0.5, because local defects (a link whose staples point the wrong way) exist in every fiber at every coupling and the per-scale non-convexity integrates to e^{c beta^2} against the allowed e^{5.38 beta}. The main note (Sec. 4, last bullet) says the mechanism must count how RARE the bad configurations are. Question: can a localization-scheme criterion of Chen-Eldan type, where the only quantity to bound is the covariance of TILTED measures along a localization process, give the missing uniform-in-beta estimate? State it precisely, say whether the needed bound is plausibly uniform in beta, test the local-defect part numerically, run the U(1) filter, give a verdict.

Tags: [proved] written proof here or a standard theorem applied exactly; [derived] algebra from stated inputs; [known: cite] literature read for this note (text extracted from arXiv PDFs, or the arXiv abstract page); [computed] this file's script; [reading] interpretive remark or judgement, not part of the mathematics; [conjecture]; [dead].

Read for this note: the main note (whole), trackMS (whole), trackCV (whole), trackLA Sec. 0-2, trackDR4 Sec. 0-4, BoxRecursion.lean (theorem list), trackFG heatbath, trackMS/trackCV scripts. Literature (text extracted from the arXiv PDFs): Chen-Eldan arXiv:2203.04163 v2 Sec. 2 (Def. 3, 5; Sec. 2.4.2 Fact 13-14; Sec. 2.4.3 Prop. 16), Sec. 3 (Def. 20, Prop. 21, Claim 22, eqs. (13)-(15), Sec. 3.1.1 eq. (20), Def. 26-29, Lemma 33, Prop. 39, Lemma 40, Thm 42), Sec. 4 (Thm 46-47 annealing); Anari-Koehler-Vuong arXiv:2407.16104 (Thm 5 = Thm 72: O(N) model on products of spheres, covariance bound under tilts => LSI for manifold Langevin; Sec. 2.4 Thm 32 Gaussian-channel form; Def. 34-37 entropic stability, semi-log-concavity); Bauerschmidt-Bodineau-Dagallier arXiv:2307.07619 Sec. 3.3 (3.110)-(3.111) and Sec. 4.5 (Polchinski flow = stochastic localization after reparametrisation); abstract pages of Anari-Jain-Koehler-Pham-Vuong arXiv:2106.04105 (entropic independence), Nissim arXiv:2510.22788 (U(N) 't Hooft regime: Bakry-Emery fails for U(N), cluster expansion added), Cao-Nissim-Sheffield arXiv:2509.04688 (area law via SZZ dynamics, 't Hooft regime), Shi-Tian-Zhang arXiv:2510.04460 (survey "Perspectives on stochastic localization", Oct 2025/Jan 2026, App. B.1.3: entropy conservation => MLSI, strongly log-concave target), He-Lei-Shao-Zhang arXiv:2507.11236 (non-log-concave targets: Poincare via stochastic localization under smoothness along the OU flow). Web search 11-22-2026: no localization-scheme / spectral-independence / entropic-independence result for lattice gauge theory in any dimension, and none for a non-convex potential on a compact Lie group; the closest is AKV's O(N) model (spheres, quadratic interaction, J >= 0).

---

## 0. Pre-registration (written before any number was computed)

### 0.1 The process and the quantity
Localization process: Eldan stochastic localization with driving matrix C_t = I on the EMBEDDING: each link U_e in SU(2) = S^3 subset R^4 (quaternion components), x = (U_e)_e in R^{4 nL}. Gaussian-channel form (AKV Thm 32 / Chen-Eldan Fact 14): y_t = t X + B_t with X ~ nu (the Wilson measure) and B a standard Brownian motion in R^{4 nL}; the localized measure is
  nu_t(dx) proportional to exp(-beta S(x)) exp(<y_t, x>) Haar(dx),
because |x_e|^2 = 1 makes the Gaussian factor exp(-t|x|^2/2) a constant. So nu_t is the Wilson measure in a random external LINK field y_t of strength ~t (direction ~X + noise). The gauge symmetry is broken by the tilt; the process is on the full link measure, not the quotient.

Quantity: K(t) := ||Cov(nu_t)||_op, the operator norm of the 4 nL x 4 nL covariance of the embedded link variables under the tilted measure. Baseline: K_free(t), the same quantity at beta = 0 (independent Haar links under the same channel); for one S^3, Cov of exp(<y,x>) is I/4 at y = 0 and ~1/|y| transverse for |y| >> 1, so K_free(t) ~ 1/(4 + t) up to the randomness of |y_t| ~ t + sqrt(t).

Estimators (all from heatbath samples of nu_t; the tilt enters the SU(2) heatbath exactly, as an additive term to the staple):
- trace/d: mean per-component variance (sanity; Elitzur gives exactly 1/4 at t = 0 for every beta).
- K_lb(t): split-half estimate: top eigenvector v_A of the sample covariance of half A; K_lb = Var_B(<v_A, x>) on the other half. This is an unbiased variance of a FIXED direction, so a lower bound on K(t) free of Marchenko-Pastur inflation. The MP-inflated sample top eigenvalue is also recorded for reference.
- Defect direction: at the untilted configuration X, for every link compute the staple sum w_e = beta * conj(S_e) (so the single-link weight is exp(<U_e, w_e>)) and the alignment c_e = <X_e, w_e>/|w_e|. A link with c_e < 0 is a reversed-staple defect: its single-link Hessian is negative (the pointwise Bakry-Emery killer of trackCV/trackMS). For the most anti-aligned link e* and the 4 next ones, measure Var_t(<tau_e, x_e>) with tau_e the unit tangent at X_e pointing toward w_e (the direction in which the defect wants to relax). Control: the same for the most aligned link.
- Defect density: fraction of links with c_e < 0, and the distribution of the local "cost" |w_e|(1 - c_e)... recorded from the untilted chain at each beta.
- U(1) control: same channel on the circle embedding (cos theta_e, sin theta_e), Metropolis with the tilt. Extra direction: the lowest transverse plane wave A_e = cos(2 pi x_1 / L) on mu = 2 links (a photon mode, |A| normalised); measure Var_t(<A, cos theta>) and Var_t(<A, sin theta>) and K_lb. Boxes 4^4 and 8^4 at beta = 1.2 (Coulomb phase; beta_c ~ 1.01 [known, not re-read]), plus beta = 0 baseline. beta k_min^2 = 1.2 (2 pi/L)^2 is 2.96 on 4^4 and 0.74 on 8^4; the free circle component variance is 1/2.

Boxes, couplings, times: SU(2) 2^4: beta in {0, 0.5, 1, 1.5, 2, 2.5}, t in {0, 0.25, 0.5, 1, 2, 4, 8, 16, 32}, 1200 samples every 2 sweeps after 40 warm sweeps from X. SU(2) 4^4: beta in {0, 1, 2, 2.5}, t in {0, 0.5, 1, 2, 4, 8, 16, 32}, 400 samples. U(1) 4^4 and 8^4: beta in {0, 1.2}, t in {0, 0.5, 1, 2, 4, 8}, 300 samples. One X per (beta); the channel noise B_t drawn once per t. CPU budget < 25 min total (timed first on 4^4).

### 0.2 Predictions (fixed now)
- P1 (Elitzur baseline): at t = 0, trace/d = 0.250 +- 0.005 for every beta on both boxes (U(1): 0.500), and K_lb(0) is within sampling noise of the beta = 0 value. Prediction of the criterion's starting point: the covariance criterion starts at the same value for every beta, where the pointwise curvature criterion already differs by 12 beta.
- P2 (the local defect is tamed by compactness): the defect-direction variance Var_t(<tau_e*, x_e*>) shows a bump as t crosses ~|w_e*| (the pinning strength where the tilt toward X_e* balances the staple pull), of height <= 0.5 (twice the free-sphere maximum 1/4; a single S^3 variable can never exceed variance 1 in any direction, and a unimodal von Mises-Fisher on S^3 never exceeds 1/4), and the bump's excess over the free curve integrates (over t) to <= 1.0 per defect. If instead the bump height scales with the number of links in the defect cluster (N_eff ~ 11-39 in trackMS, so height ~ 3-10) the defect is a collective bimodal reorganisation and the criterion inherits trackMS's budget problem. Kill test K1: height > 2 on any defect at any beta <= 2.5.
- P3 (overall norm on small boxes): K_lb(t) for SU(2) at beta <= 2.5 lies within a factor 2 of K_free(t) at every t >= 1 on 2^4 and 4^4. Reason: on these boxes the softest gauge-invariant mode is cut off by the box (beta k_min^2 = beta (2 pi / L)^2 >= 2.5 > 4/4... see Sec. 3 for the baseline 4), so no collective excess is expected here, and the local defects are capped by P2. This is NOT a test of the collective (glueball) part of the criterion, which needs L >~ pi sqrt(beta) ... > 4; it is stated so that a surprise is recorded as one.
- P4 (U(1) filter, the real one): on 8^4 at beta = 1.2 the photon-direction variance exceeds the beta = 0 value at intermediate t (0.5 <= t <= 4) by a factor >= 1.5 at its peak, while on 4^4 the excess is <= 1.2; i.e. the U(1) excess GROWS with the box, as the massless photon (beta k_min^2 = 0.74 on 8^4 vs 2.96 on 4^4) requires. For SU(2) the K_lb excess does not grow from 2^4 to 4^4 at any beta (P3). If P4 fails (no growth from 4^4 to 8^4 in U(1)) the test is inconclusive at these sizes, not a pass.
- F6 (filter logic, fixed now): the criterion passes the U(1) filter non-trivially iff the excess integral Int [K(t) - K_free(t)] dt diverges with the box for U(1) in the Coulomb phase. Sec. 2 derives that it must (log(1/(beta k_min^2)) ~ 2 log L); P4 is the numerical shadow of that on 8^4.

(Sections 1-6 written after the run; the pre-registration above was not edited.)

---

## 1. The localization-scheme criterion, stated exactly in our setting

### 1.1 What Chen-Eldan actually prove, and what is pointwise in it [known: cite, Chen-Eldan arXiv:2203.04163 v2]
- A localization process (Def. 3) is a measure-valued martingale (nu_t) with nu_0 = nu that a.s. localizes (nu_t(A) -> 0 or 1). Stochastic localization (Sec. 2.4.2, eq. (5)) is the linear-tilt instance: d nu_t/d nu = F_t, dF_t(x) = F_t(x) <x - b(nu_t), C_t dB_t>; by Fact 14, nu_t(dx)/nu(dx) = exp(Z_t - (1/2)<Sigma_t x, x> + <y_t, x>) with Sigma_t = Int C_s^2 ds. With C = I this is the Gaussian channel y_t = t X + B_t, X ~ nu (AKV Thm 32, [EM22]).
- Variance along the process (Claim 22, eqs. (13)-(15), continuous form Sec. 3.1.1): for any test function phi,
    d Var_{nu_t}(phi) = -|v_t|^2 dt + martingale,   v_t = Int (x - b(nu_t)) phi(x) nu_t(dx),
  and Cauchy-Schwarz gives |v_t|^2 <= ||Cov(nu_t)||_op Var_{nu_t}(phi). Hence exp(Int_0^t ||Cov(nu_s)||_op ds) Var_{nu_t}(phi) is a submartingale, and (their (20)) a bound on the covariance norm ALONG THE PROCESS gives approximate conservation of variance. The bound is needed on the realised measures nu_t only, i.e. on the Wilson measure in the random fields y_t the channel actually produces; nothing is required of other tilts. This is the only place where "probability-weighted" enters, and it enters through the path law of y_t.
- The terminal step: Var_{nu_t}(phi) <= C_P(nu_t) E_{nu_t}|grad phi|^2 (Brascamp-Lieb in their log-concave setting; any Poincare inequality for the localized measure in general). Combined: a spectral gap for nu.
- Entropy version (Def. 29 entropic stability, Lemma 33, Prop. 39, Lemma 40): the MLSI needs Cov(T_w nu_t) <= A for ALL tilts w (semi-log-concavity, AKV Def. 37), i.e. a bound POINTWISE IN THE EXTERNAL FIELD. That is the version AKV use for the O(N) model (their Thm 5/72 bounds ||cov(nu)|| for every external field h, then integrates q over the driving range to get the LSI constant C_N exp(-Int_0^{||J||} q)). Thm 46-47 (annealing) let one stop the process at a stopping time a and hand the measure nu_a to a second scheme (e.g. the Langevin dynamics) provided nu_a has gap >= delta ALMOST SURELY.
- BBD Sec. 4.5 [known: cite]: the Polchinski flow is stochastic localization after a reparametrisation; the renormalised potential's Hessian is the covariance of the fluctuation measure (their (4.27)). So trackMS's multiscale Bakry-Emery (pointwise in the field at each scale) and this track's covariance criterion are the two ends of the same object: Hess V_t pointwise vs Cov(nu_t) along typical paths.

### 1.2 The criterion for 4D lattice SU(2), as a weighted Poincare inequality [proved, from the above]
Setting: nu = Z^-1 e^{-beta S(U)} Haar on M = (S^3)^{nL}, nL = 4 (2n)^4 links of the torus; embedding x in R^{4 nL}; the channel y_t = t X + B_t, nu_t^y proportional to e^{-beta S} e^{<y, x>} Haar (Sec. 0.1). Write A_T := Int_0^T ||Cov(nu_t)||_op dt and C_P(mu) for the Poincare constant of mu w.r.t. the Riemannian (product S^3) Dirichlet form E_mu |grad phi|^2.

**Proposition AC-1.** For every T > 0 and every smooth phi on M,
    Var_nu(phi) <= E_nu[ w_T(X) |grad phi(X)|^2 ],     w_T(X) := E_B[ e^{A_T} C_P(nu_T^{T X + B_T}) ].
Proof. Submartingale: E[e^{A_T} Var_{nu_T}(phi)] >= Var_nu(phi) (Sec. 1.1; valid with no a.s. bound on A_T). Poincare for the realised terminal measure: Var_{nu_T}(phi) <= C_P(nu_T) E_{nu_T}|grad phi|^2. By the channel representation, nu_T is the conditional law of X given F_T (y_T is a sufficient statistic, Fact 14), so E_{nu_T}|grad phi|^2 = E[|grad phi(X)|^2 | F_T], and e^{A_T} C_P(nu_T) is F_T-measurable. Hence Var_nu(phi) <= E[e^{A_T} C_P(nu_T) |grad phi(X)|^2] = E_nu[|grad phi(X)|^2 E[e^{A_T} C_P(nu_T) | X]]. QED.

**Corollary AC-2 (the criterion).** If ess sup_X w_T(X) <= K then C_P(nu) <= K: a spectral gap >= 1/K for the SZZ Langevin dynamics on the (2n)^4 torus. More generally, the weight w_T is a configuration-dependent Poincare weight; the rare configurations X (defects) enter only through the path integral that localizes TOWARD them, averaged over the Brownian noise, which is the probability weighting the proposal asked for. (A weight that is large only on a nu-small set still needs an extra argument to become an unweighted Poincare inequality; I do not have one that is free of constants. In the entropy version one needs sup over all tilts instead, Sec. 1.1, which re-introduces pointwise control; so the variance/Poincare version is the one with a chance.)

**What has to be bounded, in units.** Decompose K(t) := ||Cov(nu_t)||_op = K_free(t) + X(t) with K_free the free-sphere value (beta = 0), K_free(t) ~ 1/(4 + t) [derived: Cov(Haar on S^3) = I/4; a von Mises-Fisher weight e^{<y,x>} on S^3 has transverse variance ~ 1/|y| for |y| >> 1, and |y_t| ~ t for t >> 1]. Then
    E_B[e^{A_T}] ~ (T/4) e^{Int_0^T X(t) dt}    and    C_P(nu_T) ~ c/T    (if the terminal measure is pinned Gaussian)
so   C_P(nu) <~ c' exp( Int_0^T X(t) dt ).
The required inequality, in the proposal's units (Target S of trackMS Sec. 3.2: C_P <= C e^{kappa beta} poly(n), kappa <= 5.38):

  **(AC)   Int_0^{T(beta)} [ ||Cov(nu_t)||_op - K_free(t) ] dt  <=  5.38 beta + O(log n)   along nu-typical channel paths, uniformly in the box (2n)^4,**

with T(beta) the first time the realised terminal measure is uniformly log-concave on the sphere product (pinned regime; needs t > the largest negative Hessian eigenvalue of beta S, between 4 beta (typical, trackCV) and 12 beta (SZZ worst case), in Euclidean units t > 2x those; Sec. 3.3). Target W (volume-uniform at fixed beta, any beta-dependence) is the same inequality with any right-hand side independent of n.

### 1.3 How it feeds Delta4 [derived]
A Poincare/LSI constant C on the (2n)^4 torus gives exponential decay of covariances of local functions with a rate depending on C (SZZ Cor. 1.6 / Cor. 4.11 via Guionnet-Zegarlinski Sec. 8.3; trackMS Sec. 3.2), and from there the slab argument of SHARP/trackOM bounds the transfer-matrix ratios on the n^3 torus and hence the purity p_i and Delta4(n). Constants are lost at the LSI-to-rate step (diffusive worst case rate ~ 1/C). With C ~ xi^2 (Sec. 2.3) the chain gives Delta4(n) <= 2^-10 at n ~ C' xi^2 at best, i.e. kappa up to 2 x 2.69 = 5.38, exactly the allowed edge; there is no slack in the exponent, only in constants. Alternatively the gap for the Langevin generator can be used directly in the Lean criterion only after the OS/transfer-matrix translation, which is not done here. So (AC) feeds the lemma through a known but lossy chain; it does not replace the Lean criterion, it would discharge its hypothesis.

---

## 2. Is (AC) plausibly uniform in beta, and does it fail for U(1)? [derived; tested in Sec. 4]

### 2.1 Three facts that make the covariance criterion different from every curvature criterion
(a) **Elitzur start** [proved]: Cov(nu_0) = I/4 exactly at every beta. For e != f, <x_e^i x_f^j> = 0 because a gauge rotation at a site of e not in f (or a center/quaternion rotation acting on one link only) flips the sign of x_e^i while fixing x_f; for e = f, Haar on S^3 gives delta_ij/4. The pointwise curvature tensor at t = 0 is Ric + beta Hess S, already -12 beta at a defect; the covariance criterion starts at 1/4 for every beta. (Checked numerically, Sec. 4.)
(b) **Compactness cap** [proved]: for any direction v supported on one link, Var_{nu_t}(<v, x>) <= 1 (a unit vector's component), and for a unimodal von Mises-Fisher conditional <= 1/4. So a single reversed-staple link, whose Hessian is -|w_e| ~ -12 beta, contributes at most 1 to K(t), at any beta. The operator norm of a covariance that is block diagonal over independent defects is the MAX over blocks, not the sum: N independent local defects cost the same as one. This is the precise sense in which the criterion counts configurations rather than curvature: a defect's covariance cost is bounded by its diameter, its curvature cost is not.
(c) **The soft collective mode is the only thing that can make X(t) large** [derived]: for a direction v spread over m links with coherent displacements of O(1) (a two-state mixture of macroscopically different configurations), Var(<v,x>) can reach m/4. So X(t) is large iff the tilted measure has a collective soft/bimodal mode, and the integral Int X dt measures how long (in channel time) such modes persist before the pinning kills them.

### 2.2 The U(1) filter is passed non-trivially [derived]
Gaussian photon in a pinned gauge: a transverse link mode A_k has stiffness beta k^2 (Hess of beta S at a smooth configuration is beta d^dagger d); under the channel the covariance of nu_t in that direction is 1/(beta k^2 + t). The excess over K_free ~ 1/(4 + t) integrates to
    Int_0^T [1/(beta k^2 + t) - 1/(4 + t)] dt = log( (beta k^2 + T)/(beta k^2) ) - log( (4+T)/4 ) -> log( 4/(beta k_min^2) ) = log( L^2/(pi^2 beta) )   (beta k_min^2 << 4),
which grows like 2 log L: (AC) FAILS for 4D U(1) in the Coulomb phase, as it must (C_P >= 1/(beta k_min^2) = L^2/(4 pi^2 beta) from the test function phi = sum_p f_p sin theta_p, f the lowest transverse plaquette mode: Var ~ 1/beta, Dirichlet ~ k^2 [derived]). Consistency: the sharp Gaussian computation gives C_P = 1/lambda_min exactly from Int dt/(lambda_min + t) and the terminal 1/(lambda_min + T), so for a Gaussian the covariance criterion is an identity, not an estimate. In the compact unfixed theory the excess cannot appear at t = 0 (fact (a)); it appears once the tilt fixes the gauge (t >~ 0.3-1, where a single-site gauge flip costs 16 t), and the continuity of Var_t(phi) for the photon test function forces Int K >= log(t_fix/(beta k^2)) over [0, t_fix]. So in U(1) the massless photon shows up as a covariance excess ~ 2 log L concentrated at channel times t <~ 1, and only on boxes with L > pi sqrt(beta) (beta k_min^2 < 4). On 4^4 at beta = 1.2 (beta k^2 = 2.96) it is invisible; on 8^4 (0.74) and 12^4 (0.33) it is predicted visible (P4).
What replaces the photon in SU(2): the softest gauge-invariant link-fluctuation mode in the pinned gauge has stiffness beta (k^2 + m^2) with m the mass of the lightest excitation in lattice units (the "gluon" of the pinned gauge; gauge-invariantly, the glueball). The same computation gives excess log(4/(beta m^2)) once beta m^2 < 4, i.e. C_P(nu) ~ 4/(beta m^2) ~ xi^2/beta: the Langevin relaxation time of the lightest mode. With xi ~ e^{2.69 beta} (one loop) this is e^{5.38 beta}/beta: the allowed exponent exactly (Sec. 1.3). So (AC) is NOT a free lunch: for the collective part it is equivalent to the statement C_P ~ xi^2, i.e. to the mass gap in Langevin form. What it changes is where the difficulty sits (Sec. 2.3).

### 2.3 Why probability weighting tames the defects but not the collective mode [derived]
Local defects: at a configuration X with a reversed link e* (c_e* < 0), the channel pins x_e* toward X_e* with strength t while the staples pull with strength |w_e*| ~ 6 beta <P>. The single-link conditional is von Mises-Fisher with resultant t X_e* + w_e* whose length passes through |t - |w_e*|| ~ 0 at t ~ |w_e*|: the link is momentarily Haar-distributed (variance 1/4 in every direction), then re-pinned. The covariance excess from one defect is a bump of height <= 1/4 - 1/(4 + t) over a window of width ~ |w_e*|: integral <= ~ 1 per defect, and the max over defects (fact (b)) means the total excess from local defects is <= ~ 1 + O(1) x (number of DISTINCT crossing times), i.e. bounded by the width of the distribution of |w_e| ~ 6 beta: Int X_local <= c beta with c ~ 1/4 x (relative spread) << 5.38. This is what P2 tests: the defect's covariance signature must be a single-link bump (height <= 1/4), not a cluster-wide reorganisation (height ~ N_eff/4 with N_eff ~ 11-39 from trackMS). Compare the pointwise accounting of trackMS Sec. 4: the same defect costs e^{12 beta_eff} per scale, summing to e^{c beta^2}. The covariance accounting replaces the Hessian (-12 beta, unbounded) by the diameter (1, bounded): rarity enters because the integrand is an expectation under nu_t, and a Haar-distributed link contributes 1/4 whatever its Hessian is.
Collective mode: the glueball/photon is a single soft direction spread over the box; its covariance 1/(beta m^2 + t) is not capped by compactness (m links coherently) and its excess log(1/(beta m^2)) is the gap itself. No averaging helps here: the mode is typical, not rare. So the criterion separates the two obstacles of trackCV/trackMS: it removes the local one (where every curvature method died) and leaves the collective one, which is the content of the lemma.

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## 0b. Amendment to the pre-registration (written after the first run, before the second; the first run is reported in full in Sec. 4.1)
The first run showed K_lb(t=0) = 9.4 (U(1) 8^4, beta 1.2) and 164 (U(1) 12^4) where Elitzur forces Cov = I/2 exactly, together with trace/d < 1/2 at t = 0. Diagnosis [derived]: the link-update chain explores the gauge orbit only diffusively (the orbit is flat for the heatbath/Metropolis at t = 0), so over the sampling window the gauge frame is nearly frozen and the embedding sees the gauge-FIXED theory, in which the exact torus zero modes (torons: a common phase on all links of one direction leaves every plaquette invariant for U(1); nearly flat for SU(2) at beta 2.5 on small boxes) have a variance of order L^4 x (drift of the toron angle over the window). That is a non-equilibration artifact of the sampler at small t, not a property of nu_t. Fix: add explicit gauge-orbit moves (random gauge transformation at a site, Metropolis-accepted against the tilt term only, since e^{-beta S} is exactly invariant). At t = 0 they always accept and restore Elitzur; at t > 0 they are suppressed exactly as the tilted measure demands. Second change: the "photon direction" of P4 was the smooth plane wave in the EMBEDDING, which the rough pinned gauge frame scrambles (Sec. 2.2); the right direction is the plane wave in the tangent space at the pinned configuration X: v_e = A_e (-sin X_e, cos X_e) for U(1), v_e = A_e (i X_e) for SU(2) (left generator). Amended predictions, fixed before the second run:
- P1': with orbit moves, trace/d at t = 0 equals 1/4 (SU(2)) and 1/2 (U(1)) within 0.3 percent at every beta, and K_lb(0) <= 1.3 x the beta = 0 value on the same box.
- P4': U(1) 8^4, beta = 1.2: the tangent-photon variance at t in [0.5, 2] is >= 1.5 x the beta = 0 value at the same t; on 4^4 (beta k^2 = 2.96) it is <= 1.2 x. SU(2) 4^4 at beta 2.5: the tangent plane-wave variance is <= 1.3 x free (beta k^2 = 6.2 > 4).
- P3': with orbit moves, K_lb for SU(2) at beta <= 2.5 on 4^4 stays within a factor 2 of free at every t; on 8^4 at beta 2.5 within a factor 3 (torons are soft there: the box is at the deconfinement coupling).

## 3. The terminal condition, the free baseline, and the exact relation to trackMS [derived]

### 3.1 Terminal measure
nu_T proportional to exp(-beta S + <T X + B_T, x>), |B_T| ~ sqrt(T) per link, so each link is pinned toward X_e (up to angle ~ T^{-1/2}) with strength ~T. In the link-displacement coordinates around X the potential is beta S + (T/2)|delta x|^2 + O(T^{-1/2}) and Hess = beta Hess S(X) + T. The pinned measure is uniformly log-concave on the sphere product (Bakry-Emery with Ric_{S^3} = 2 in Euclidean units) once T exceeds the most negative eigenvalue of beta Hess S(X) over the box: SZZ's worst case gives 24 beta in Euclidean units (12 beta in SZZ units, trackCV Sec. 1), the typical slope on real configurations ~ 8 beta (trackCV: 4.2 per unit beta in SZZ units). Antipodal caps (x_e near -X_e) carry weight e^{-2T} and are handled as in the single-sphere uniform-in-field LSI that AKV inherit from [ZQM11] (not re-read). So the realised terminal measure has C_P(nu_T) <= c/(T - 24 beta) for every path, and the natural choice is T = 25 beta + O(1): the terminal factor is ~1/beta, cancelled by the free part of e^{A_T} ~ T/4 ~ 6 beta. The whole beta-dependence of C_P then sits in the excess integral (AC), as stated in Sec. 1.2.
Conversion of time: the channel strength t is the pinning field in Euclidean units on the unit S^3; the Hessian of the Wilson action per link is <= 24 beta in the same units (SZZ bound), so the non-convex window the process has to cross is t in [0, ~25 beta], of length proportional to beta. A bounded-height excess over that whole window costs at most (height) x 25 beta in the exponent: so even a crude height bound of 0.2 on X(t) gives kappa = 5, inside the allowed 5.38. That is the arithmetic that makes (AC) a possible home for a uniform-in-beta argument, where the pointwise per-scale accounting of trackMS could not be (its exponent was beta^2 because each of ~beta/0.198 scales paid e^{12 beta_eff}).

### 3.2 Side-by-side with trackMS (same object, two accountings)
| | trackMS (multiscale Bakry-Emery / Polchinski) | this track (stochastic localization / covariance) |
|---|---|---|
| scale variable | block size (RG), beta_eff runs ~0.2 per doubling | channel time t = pinning strength in the embedding, no RG |
| what is bounded | Hess V_t pointwise in the field at each scale (BBD (3.32)) | Cov(nu_t) along typical channel paths (Chen-Eldan (20)); = Hess of the renormalised potential of the fluctuation measure (BBD (4.27)) |
| local defect (reversed staples, Hess -12 beta) | costs e^{12 beta_eff} per non-convex scale; sum ~ beta^2 | costs <= 1/4 in K(t) over a window ~|w_e| (compactness cap), max over defects: O(beta) at most, O(1) per defect |
| collective soft mode | terminal condition (T_K) Hess V_K <= Ric_B at block size m*: the lemma in RG clothing | excess log(4/(beta m^2)) ~ 5.38 beta: the lemma in Langevin clothing |
| U(1) filter | passes trivially (Ric = 0, criterion never applies) | passes non-trivially: excess ~ 2 log L from the photon (Sec. 2.2) |
| 2D check | Piazza-Shen prove 2D LSI this way (Oct 2026) | AKV prove the O(N) model (spheres, quadratic J) this way (2024); nothing for gauge theory |

### 3.3 Where the lemma sits now
Proposition AC-1 is exact and puts the lemma into one inequality, (AC). Its two halves have different status:
- Local half [conjecture, tested in Sec. 4]: for every nu-typical X and every t, the contribution of reversed-staple links to ||Cov(nu_t)|| is <= 1/4 above free. This is where every pointwise curvature method died, and here it is a statement about a single sphere.
- Collective half [open, = the lemma]: the softest coherent mode of the Wilson measure in a random link field of strength t has covariance <= 1/(c beta e^{-5.38 beta} + t) along typical paths, uniformly in the box. For U(1) this is false (photon). For SU(2) it is the statement that the Langevin relaxation time of the box is <= xi^2/beta.
Nothing in the localization-scheme literature proves the collective half for a non-convex compact-group model: AKV need J >= 0 and a quadratic interaction (then the covariance bound is a Gaussian-channel/Hubbard-Stratonovich computation); the Wilson action is quartic in the embedding (cf. the "non-Gaussian tilt" extension arXiv:2412.12720 for quartic potentials on the hypercube, abstract only). The route that would make progress: prove a covariance bound for the tilted Wilson measure at strong coupling (beta_W small) by cluster expansion in the random field, then try to push the bound in beta by using that the tilt is itself a mass term (the "t" in 1/(beta m^2 + t)): that is a real program, with the rare configurations entering through the path law, and it is the first formulation in this family where the known obstruction (defects) is provably not the issue.

---

## 0c. Second amendment (written after the second run, before the third)
The second run (orbit moves on) restored Elitzur at t = 0 but kept a large K_lb excess at t in [0.5, 2] for BOTH groups, with the top direction ~50 percent along the gauge-orbit tangent (trackAC_topdir2-L4). Reading [derived]: with a linear tilt in the embedding, the channel has to localize the gauge orbit itself, and the orbit under the tilt is a 4D O(2)/O(4) spin model at coupling t with random phases, which passes through its ordering transition near t ~ 0.3-0.5; its susceptibility there is a box-size-dependent overhead that has nothing to do with the mass gap and is paid by every gauge group. Fix: run the process on the maximal-tree gauge-fixed measure (temporal gauge plus a tree on the x_0 = 0 slice): the fixed links are set to 1 and never updated, the remaining links keep exact Haar x e^{-beta S} (trackHO), no orbit is left but the global group, and the embedding tilt acts on physical links only. The tangent plane wave at X is then a physical mode (temporal gauge keeps the transverse spatial plane wave with k along x_1, polarisation 2). Predictions fixed now:
- P5 (orbit overhead removed): SU(2) 4^4, beta 2.5, tree gauge: K_lb at t in {0.5, 1, 2} is at most half of the run-2 value at the same t (run 2: 0.26, 0.43, 0.86).
- P4'' (photon, clean): U(1) 8^4, beta 1.2, tree gauge: tangent-plane-wave variance / free value >= 1.5 at t in {0.5, 1}; on 4^4 <= 1.2. (Gaussian prediction 1/(beta k^2 + t) vs ~1/(2 + t): 8^4 gives 0.81 vs 0.40 at t = 0.5 and 0.57 vs 0.33 at t = 1; 4^4 gives 0.29 vs 0.40 and 0.25 vs 0.33.)
- t = 0 is skipped for the tree runs: without Elitzur the exactly flat U(1) torons make Cov(nu_0) of order L^4 in one direction and no chain samples a flat compact direction in the budget.

## 4. Computation [computed]

Script: trackAC_averaged-curvature_v1.0_11-22-2026.py (modes su2 / u1 / su2tree / u1tree; imports trackFG's heatbath; the tilt enters the Kennedy-Pendleton heatbath exactly as an additive staple, checked against the von Mises-Fisher mean I_2(k)/I_1(k) on S^3 to 3 digits at k = 0.5, 2, 8; gauge-orbit Metropolis moves leave the plaquette average invariant to machine precision). Diagnostics: trackAC_topdir-diagnostic_v1.0_11-22-2026.py (what the top covariance direction is). Analysis: trackAC_analyze_v1.0_11-22-2026.py -> trackAC_analyze-output_v1.0_11-22-2026.txt. Raw outputs: trackAC_run-*.txt (run 1, link updates only), trackAC_run2-*.txt (run 2, + orbit moves), trackAC_run3-*.txt (run 3, maximal-tree gauge), trackAC_topdir-L4 / topdir2-L4 (diagnostics). CPU: run 1 ~21 min across six parallel processes, run 2 ~6.5 min, run 3 ~2 min, diagnostics ~3 min: ~33 min CPU in total, over the 25-min budget by about 8 min (wall clock ~15 min, parallel). One configuration X and one Brownian path per (beta, t); K_lb is a split-half lower bound (Sec. 0.1); the top mode has an integrated autocorrelation time of 20-60 samples at t ~ 0.5-2 (diagnostics), so K_lb there is a lower bound in that sense too.

### 4.1 Run 1 (link updates only): the sampler artifact, reported in full
U(1) beta = 1.2 at t = 0: trace/d = 0.487 (4^4), 0.474 (8^4), 0.461 (12^4) against the exact 1/2, and K_lb(0) = 0.38, 9.4, 164. SU(2) 8^4 beta 2.5: trace/d 0.246, K_lb(0) = 0.42. Exact Cov(nu_0) = I/4 (I/2) forbids all of this; the chain's orbit coordinate was frozen over the window and the embedding saw the gauge-fixed torus zero modes (Sec. 0b). Everything else in run 1 (defects, t >= 4, 2^4 and 4^4 SU(2) at beta <= 2) agrees with run 2 within scatter, and the defect columns of run 1 are included in the scorecard.

### 4.2 Run 2 (orbit moves): main table, K_lb(beta, t) / K_lb(0, t) on the same box, and the excess integral Int [K_lb(beta) - K_lb(0)] dt (trapezoid on the t grid)
| group, box, beta | t = 0 | 0.25 | 0.5 | 1 | 2 | 4 | 8 | excess Int | top direction at the peak (diagnostic) |
|---|---|---|---|---|---|---|---|---|---|
| SU(2) 4^4, 2.0 | 0.96 | 1.01 | 1.00 | 1.58 | 2.54 | 3.66 | 1.43 | 1.72 | |
| SU(2) 4^4, 2.5 | 0.91 | 1.01 | 1.13 | 2.20 | 4.95 | 3.47 | 1.25 | 2.33 | t=2: K_lb 1.30, N_eff 434 links, gauge fraction 0.51, tau_int 20 |
| SU(2) 8^4, 2.5 | 0.98 | - | 2.94 | 15.6 | 11.7 | 1.73 | - | 4.75 (t <= 4) | |
| U(1) 4^4, 1.2 | 0.96 | 1.41 | 2.97 | 7.84 | 3.58 | 1.74 | 0.66 | 4.07 | t=1: K_lb 3.9, N_eff 199, gauge fraction 0.55, tau_int 22 |
| U(1) 8^4, 1.2 | 1.02 | 2.34 | 14.3 | 3.29 | 2.17 | 1.09 | 0.73 | 3.64 | |
Free baselines K_lb(0, t) on 4^4: 0.27, 0.25, 0.23, 0.20, 0.17, 0.14, 0.10 (SU(2)); 0.51, 0.41, 0.41, 0.40, 0.31, 0.28, 0.21 (U(1)). Run 1 on the same grid, for comparison: SU(2) 2^4 excess 0.07 / 0.58 / 1.97 / 3.02 / 3.20 at beta 0.5 / 1 / 1.5 / 2 / 2.5; SU(2) 4^4 0.18 / 0.41 / 0.55 / 1.55 / 2.71; SU(2) 8^4 beta 2.2: 1.63 (confined box) vs beta 2.5: 4.34 (box at its deconfinement coupling).
Run 3 (maximal-tree gauge, t >= 0.25): SU(2) 4^4 beta 2.5 ratios 3.1 / 8.5 / 9.4 / 2.4 / 2.3 at t = 0.25 ... 4, excess 2.49; U(1) 4^4 7.4 / 5.7 / 2.7 / 1.7 / 1.1, excess 1.84; U(1) 8^4 11.7 / 25.6 / 1.9 / 2.2 / 0.8, excess 4.73. Tangent-plane-wave / free: SU(2) 4^4 0.6-0.7 at every t; U(1) 4^4 0.5-0.8; U(1) 8^4 0.86 / 1.12 / 1.07 / 1.29 / 1.16.

### 4.3 Defects (all runs, SU(2))
- Density of reversed-staple links (c_e < 0, negative single-link Hessian), 4^4 and 8^4: beta 0.5: 0.27; 1.0: 0.09-0.11; 1.5: 0.03; 2.0: 0.004-0.005; 2.2: 0.0012; 2.5: 0.0001-0.0002. Fit: density ~ e^{-3.6 beta} over beta in [0.5, 2.5] [computed]. Their pointwise curvature cost grows as |w_e|(1 - c_e), measured up to 6-11 (Euclidean units) at beta 1.5-2.5, i.e. the Hessian deficit that killed trackCV/trackMS grows linearly in beta while the probability of the defect falls exponentially in beta.
- Defect-direction variance Var_t(<tau_e*, x_e*>) for the five most anti-aligned links, every beta, every t, every box (2^4, 4^4, 8^4), 45 (beta, box) blocks: maximum 0.270 on 2^4 and 4^4, 0.309 once on 8^4 at t = 0 with 300 samples (noise 0.02), otherwise <= 0.27; at every t > 0 it tracks the free pinned-sphere value (trace/d or the aligned-link control) within scatter. There is NO bump at t ~ |w_e*|: the anti-aligned link under the channel behaves like a free pinned link. Kill test K1 (height > 2): not fired, by a factor > 7.

### 4.4 Scorecard against Sec. 0, 0b, 0c
- P1 / P1' (Elitzur start): CONFIRMED in run 2: trace/d = 0.2500 / 0.5000 at t = 0 for every beta and box; K_lb(0)/K_lb(0; beta=0) = 0.91-1.02 (prediction <= 1.3). Run 1 violated it for the sampler reason given in 0b/4.1.
- P2 (defect tamed by compactness): CONFIRMED, more strongly than predicted: height <= 0.31 (predicted <= 0.5), no detectable excess over the free pinned link (predicted integrated excess <= 1.0 per defect; measured ~0 within noise). The defect's covariance signature is a single-link one, not a cluster reorganisation.
- P3 / P3' (SU(2) K_lb within 2x free on 4^4 at t >= 1): FAILED at beta >= 2 (ratios up to 3.7 at beta 2.0 and 5.0 at beta 2.5 on 4^4; 15.6 on 8^4 at beta 2.5). At beta <= 1.5 on 4^4 it holds (ratios <= 1.4). The excess is a COLLECTIVE mode (N_eff 430-660 links of 1024, half of it along the gauge orbit, slow-mixing), not a defect. The pre-registration's reasoning (box cutoff beta k_min^2 > 4) was wrong for the gauge-orbit-coupled modes and for torons; recorded as a surprise.
- P4 (embedding plane wave): FAILED as designed: the smooth embedding plane wave is scrambled by the rough pinned frame (0b). P4' (tangent plane wave at X, orbit moves): FAILED (ratios 0.8-1.3 at both sizes). P4'' (tangent plane wave, tree gauge): direction right, magnitude short: 8^4 ratios 1.07-1.29 vs predicted >= 1.5, 4^4 ratios 0.5-0.8 vs predicted <= 1.2 (met). The Gaussian 1/(beta k^2 + t) overestimates the photon direction's variance in the tree gauge by ~1.6x; the plane wave is not an exact eigenmode there.
- P5 (tree gauge halves the SU(2) excess): FAILED, the opposite happened at t <= 1 (0.26 -> 1.97 at t = 0.5; 0.43 -> 1.73 at t = 1), while the integral stayed the same (2.33 -> 2.49). Reading [derived]: the free orbit at small t HIDES the collective soft modes (Elitzur scrambling); fixing the gauge exposes them from t = 0.25 on. The orbit is not an extra overhead on top of the physics; it is where the same excess is parked at small t in the unfixed scheme. The excess integral is the scheme-independent quantity: 2.3-2.5 (SU(2) 4^4 beta 2.5), 1.8-4.1 (U(1) 4^4), 3.6-4.7 (U(1) 8^4), 4.3-4.8 (SU(2) 8^4 beta 2.5), 1.6 (SU(2) 8^4 beta 2.2, run 1 only).
- F6 (filter): the U(1) excess GROWS with the box in the tree gauge (1.84 -> 4.73 from 4^4 to 8^4) and in run 1 (contaminated: 5.3 -> 24 -> 195), but not in run 2 (4.07 -> 3.64, single path each). SU(2) at beta 2.5 grows too (2.33 -> 4.75), but that box is at its deconfinement coupling, where it is expected to; the one confined 8^4 point (beta 2.2) has an excess 2.7x smaller than the deconfined one on the same box. So: the filter is passed in the derivation (Sec. 2.2) and consistent with the numbers, but the numbers on 4^4-8^4 cannot separate "massless photon" from "box smaller than xi"; that would need L >> xi(beta) for SU(2) at beta ~ 2.3-2.5, i.e. 16^4-32^4, out of this budget.
- Budget check: at the strongest couplings tested the measured excess integral is 2.3-4.8 (lower bound), i.e. a factor e^{2.3}-e^{4.8} = 10-120 on C_P, against the Target S allowance e^{5.38 beta} = e^{13} at beta 2.5. In budget on these boxes. Meaningless for the lemma until the box exceeds the correlation length.

---

## 5. Verdict

**Alive, as the correct REFORMULATION of the lemma; not a new mechanism that proves it. The precise missing inequality is (AC) in Sec. 1.2.** Three things are settled by this track:

1. [proved] Proposition AC-1: for every T, Var_nu(phi) <= E_nu[w_T(X) |grad phi(X)|^2] with w_T(X) = E_B[exp(Int_0^T ||Cov(nu_t)||_op dt) C_P(nu_T)] along the Gaussian channel y_t = tX + B_t, nu_t proportional to e^{-beta S + <y_t, x>} Haar. The Poincare constant of the SZZ Langevin dynamics on the (2n)^4 torus is <= ess sup w_T. The rare configurations enter only through the path law of the tilt that localizes toward them: this is the probability-weighted criterion the proposal asked for, and it is exact.

2. [proved + computed] The local obstruction that killed every pointwise curvature criterion (trackCV, trackMS) is absent here. Compactness caps a defect's covariance at 1 (1/4 for a unimodal link), independent of beta, and independent defects enter the operator norm through a max, not a sum; measured: the anti-aligned link's variance never rises above 0.31 at any t on any box at any beta <= 2.5, while its Hessian deficit is 6-11 and its density falls like e^{-3.6 beta}. Compare trackMS Sec. 4: the same defect cost e^{12 beta_eff} per scale there.

3. [derived + computed] What remains is one coherent soft mode of the whole box, and for it the covariance criterion is sharp, not lossy: the excess integral equals log(C_P(nu)/C_P(free)) for a Gaussian, so (AC) for the collective mode IS the statement C_P <= xi^2/beta (Langevin relaxation time of the lightest state) with the exponent 2 x 2.69 = 5.38 matched exactly, no slack. U(1) fails it by 2 log L (photon), as the filter demands, and the derivation of that failure (Sec. 2.2) is the first non-trivial pass of the filter in this family (trackCV/trackMS passed it only because Ric = 0 made their criterion inapplicable). Numerically the excess on 4^4-8^4 is a spread, half-orbit, slow-mixing collective mode of size 2-5 in the exponent, scheme-independent (unfixed with orbit moves vs maximal-tree gauge give the same integral), growing with the box at the deconfined/Coulomb points tested, smaller (1.6) at the one confined point.

Decisive obstruction? None found; but no proof route for the collective half either. The honest statement: (AC) relocates the lemma from "Hess of the effective action at the terminal scale is pointwise >= -Ric_B" (trackMS, (T_K)) to "the Wilson measure in a random link field of strength t has link-covariance norm <= 1/(4 + t) + X(t) with Int X <= 5.38 beta, uniformly in the box, along typical fields". The second statement is weaker in exactly the right way (it ignores the local defects, which are the only thing the first statement choked on) and is of the type for which a literature exists (AKV 2024 for spheres with quadratic J >= 0; EKZ21/Chen-Eldan for the hypercube; nothing for a quartic interaction on a compact group). The program it defines: (i) strong coupling: covariance bound for the tilted Wilson measure by cluster expansion in the random field (beta_W small; should recover and probably extend the SZZ range because the tilt is a mass term); (ii) the collective bound at general beta, which is the lemma. [conjecture] (ii) is true with X(t) <= c/(beta e^{-5.38 beta} + t) for SU(2) and false for U(1) with X(t) ~ 1/(beta k_min^2 + t).

What would kill it: a demonstration that along nu-typical paths the tilted SU(2) measure on a box L >> xi(beta) has a collective covariance excess that grows with L (as U(1) does) at a confined coupling. The one confined point measured (8^4, beta 2.2, excess 1.6 vs 4.3 deconfined) points the other way but is a single path on one box. The clean test is the box-growth of the excess integral at fixed confined beta (e.g. beta 2.2-2.3 on 8^4, 12^4, 16^4), in the maximal-tree gauge, with many paths; estimated 2-4 h CPU with this code. Pre-registered expectation for that test: saturation for SU(2), growth ~2 log L for U(1) at beta 1.2.

---

## 6. Reading note

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## 7. Files
- Report: trackAC_averaged-curvature_v1.0_11-22-2026.md
- Script: trackAC_averaged-curvature_v1.0_11-22-2026.py (modes su2, u1, su2tree, u1tree); diagnostics trackAC_topdir-diagnostic_v1.0_11-22-2026.py; analysis trackAC_analyze_v1.0_11-22-2026.py
- Raw: trackAC_run-su2-L2/L4/L8, trackAC_run-u1-L4/L8/L12 (run 1); trackAC_run2-su2-L4/L8, trackAC_run2-u1-L4/L8 (run 2); trackAC_run3-su2tree-L4, trackAC_run3-u1tree-L4/L8 (run 3); trackAC_topdir-L4, trackAC_topdir2-L4; trackAC_analyze-output (all _v1.0_11-22-2026.txt). Runs 1-3, the top-direction diagnostic and the run 1-3 analysis are not in this bundle (superseded for the verdict by runs 4-5); available on request
- Literature: the arXiv papers listed in the header (public; text extracts not included)

---

## 0d. Run 4 pre-registration: box growth of the excess at fixed confined coupling (written 11-22-2026, before any run-4 number; Sec. 5 expectation unchanged)

Expectation (Sec. 5, fixed earlier, not edited): SU(2) excess saturates with L at confined beta; U(1) at beta 1.2 grows ~2 log L.

Script: trackAC_run4_box-growth_v1.0_11-22-2026.py (imports the run-3 tree mask, tilted heatbath, U(1) Metropolis). Maximal-tree gauge (run-3 setting). Per path: X = untilted sample (one chain per process, 200 thermalisation sweeps from cold, consecutive paths 20 sweeps apart), ONE Brownian path on the t grid (B_{t_k} = B_{t_{k-1}} + sqrt(dt) G, so each path is a real channel path, unlike runs 1-3 which drew fresh noise per t), y_t = tX + B_t on free links. X is an exact sample of nu_t (it generated y_t), so the tilted chain starts stationary; 10 decorrelation sweeps, then nsamp = 120 samples every 2 sweeps.

Grid: t in {0.25, 0.5, 1, 2, 4, 8}. L in {8, 12, 16}. SU(2) beta 2.2 and 2.3; U(1) beta 1.2; free baselines beta = 0 (both groups). Paths per (group, beta, L): 16 / 12 / 6 at L = 8 / 12 / 16; free baselines 4 / 4 / 2. Paths in independent processes with different seeds. Planned CPU ~3 h (timed on one 8^4 path: ~13 ms per SU(2) sweep, scaled by volume).

Estimators (both lower bounds on ||Cov(nu_t)||_op):
- PRIMARY K_sub(t): split-half top variance inside the low-momentum tangent subspace at X: directions f(x) (generator_a X_e) on links of direction mu, f in {1, cos(2 pi x_j/L), sin(2 pi x_j/L), j = 0..3}, all mu, all generators (SU(2): 108 directions, U(1): 36, whitened on free links; degenerate tree-masked combinations dropped). Top direction from half A, unbiased variance of that fixed unit direction on half B. Its statistics do not degrade with L (subspace dimension fixed), and it contains the U(1) photon (lowest transverse k) and the global-rotation and k = 0 modes.
- SECONDARY K_lb(t): the run 1-3 full-embedding split-half estimator. Reported for continuity, NOT used for the verdict: with nsamp = 120 in 65k-1M dimensions its top direction is limited by the sample-size (BBP) threshold, which rises with L and would bias the box comparison toward saturation.

Statistic: per path, Ex_p = trapezoid over the t grid of [K(beta, t) - K_free(L, t)], with K_free(L, t) the mean over the free paths on the same box, same estimator. Per (beta, L): mean of Ex_p, spread = SD over paths, SE = SD/sqrt(n), with the free-baseline SE (trapezoid of its per-t SE) added in quadrature. Slope s = weighted least-squares slope of mean Ex vs log L over the three boxes (weights 1/SE^2), error sigma_s from the fit.

Gaussian reference for the U(1) photon on THIS grid (variance 1/(beta k_min^2 + t) vs free ~1/(2 + t), Sec. 2.2 / 0c): excess 0.69 / 1.18 / 1.44 at L = 8 / 12 / 16 (continuum integral; trapezoid on the grid 0.74 / 1.28 / 1.58), slope ~1.1-1.2 per unit log L (the 2 log L of Sec. 2.2 is the t0 -> 0 limit; the grid starts at t = 0.25). Run 3 found the tree-gauge plane wave ~1.6x below Gaussian, so a measured U(1) slope of ~0.5-1.1 is the expected range.

Fixed numeric rule (primary estimator):
1. Control validity: U(1) slope s_U > 0 with s_U / sigma_U >= 2. If not, the run is INCONCLUSIVE for SU(2) whatever SU(2) does (the method cannot see box growth where it must).
2. Resolution guard: if sigma_SU2 > 0.5 s_U at a beta, that beta is INCONCLUSIVE (errors too wide to distinguish saturation from U(1)-like growth).
3. SU(2) PASS (saturation) at a beta: |s_SU2| <= 2 sigma_SU2 AND s_SU2 < 0.5 s_U.
4. SU(2) KILL at a beta: s_SU2 > 0 with s_SU2 >= 2 sigma_SU2 AND s_SU2 >= 0.5 s_U (grows like the massless control at a confined coupling). This is the Sec. 5 kill condition.
5. Anything else (significant growth below half the U(1) slope, or significant decrease): PARTIAL, reported as measured, no pass.
Overall: track AC passes run 4 iff both SU(2) couplings PASS with a valid control; killed iff either is KILL with a valid control and no artifact flag on the cells driving the slope.

Artifact guards (applied before reading the slopes):
- Confinement / thermalisation: mean plaquette of the X's within 0.005 of trackDB/trackDB8 (beta 2.2: 0.5693; beta 2.3: 0.6022; 8^4 and 16^4 agree to 1e-4 there), and mean over paths of max-direction |volume-averaged Polyakov loop| below 5 x 0.5/sqrt(L^3) (0.11 / 0.060 / 0.039 on 8 / 12 / 16). A cell that fails is flagged deconfined/unthermalised and excluded from the SU(2) slope (reported).
- Autocorrelation: tau_int (Sokal window, in samples of 2 sweeps) of the projection on the chosen top direction, median over paths, reported per (cell, t). A cell with median tau_sub > 6 (nsamp/20) at any t is flagged: its K there is a lower bound only; the flag is reported next to the slope.
- Frozen orbit (run 1): no gauge orbit is left in the tree gauge except the global rotation, which is pinned by the tilt and lies inside the K_sub subspace (k = 0 functions); it is L-independent in the Gaussian estimate (excess ~ log(8/0.25) per direction, same every L) and therefore cannot fake a slope.

---

## 8. Run 4 results: box growth at fixed confined coupling (11-22-2026; rule of Sec. 0d applied unchanged)

Ran as pre-registered: 29 processes (11 in parallel), 25.9 min wall, 4.5 h CPU (14.5k s user + 1.8k s system; over the ~3 h plan). All paths complete. Raw: trackAC_run4-{su2,u1}-L{8,12,16}-b{beta}_v1.0_11-22-2026.txt (15 files). Analysis: trackAC_run4_analyze_v1.0_11-22-2026.py -> trackAC_run4_analyze-output_v1.0_11-22-2026.txt; plot trackAC_run4_excess-vs-logL_v1.0_11-22-2026.png.

### 8.1 Guards
- Plaquette of the untilted X's vs trackDB/trackDB8: beta 2.2: 0.5695 / 0.5688 / 0.5692 (L = 8 / 12 / 16; ref 0.5693); beta 2.3: 0.6025 / 0.6018 / 0.6036 (ref 0.6022). All within 0.005. Thermalised, confined-phase values.
- Polyakov loop (path mean of max-direction |volume average|): beta 2.2: 0.035 / 0.016 / 0.010; beta 2.3: 0.044 / 0.018 / 0.010, against limits 0.110 / 0.060 / 0.039. Falls like L^{-3/2}, i.e. noise: no deconfined box, 8^4 at beta 2.3 included. No cell excluded.
- Autocorrelation: median tau_int of the K_sub projection 5-6.6 samples (10-13 sweeps) at t <= 1, 3-4.5 at t = 2, 0.6-1.6 at t >= 4. The 6-sample flag fires (6.1-6.6) at t = 0.25-0.5 in SU(2) beta 2.3 (all L) and U(1) (L = 8, 16): those K_sub values are lower bounds with ~10 effective samples per half. The flag is borderline and fires at every L alike, so it does not create a slope.
- Frozen orbit: not present (tree gauge, global rotation inside the K_sub subspace and L-independent).

### 8.2 Table (PRIMARY estimator K_sub; excess = trapezoid over t in {0.25, ..., 8} of K_sub(beta) - K_sub(free, same L); spread = SD over paths; SE includes the free-baseline error)
| group | beta | L | n paths | excess mean | spread (SD) | SE |
|---|---|---|---|---|---|---|
| SU(2) | 2.2 | 8 | 16 | 0.136 | 0.117 | 0.093 |
| SU(2) | 2.2 | 12 | 12 | 0.059 | 0.121 | 0.083 |
| SU(2) | 2.2 | 16 | 6 | 0.035 | 0.044 | 0.114 |
| SU(2) | 2.3 | 8 | 16 | 0.039 | 0.134 | 0.094 |
| SU(2) | 2.3 | 12 | 12 | 0.124 | 0.076 | 0.078 |
| SU(2) | 2.3 | 16 | 6 | 0.110 | 0.162 | 0.130 |
| U(1) | 1.2 | 8 | 16 | 0.519 | 0.339 | 0.166 |
| U(1) | 1.2 | 12 | 12 | 0.756 | 0.327 | 0.139 |
| U(1) | 1.2 | 16 | 6 | 0.926 | 0.436 | 0.228 |
Free baselines: 4 / 4 / 2 paths per group at L = 8 / 12 / 16 (SU(2) L = 12: 4).

Slopes vs log L (weighted):
- U(1) beta 1.2: s_U = 0.59 +- 0.38 (1.5 sigma). Means rise monotonically, at ~0.6-0.7 of the Gaussian photon reference (0.74 / 1.28 / 1.58), the same shortfall run 3 saw for the tree-gauge plane wave.
- SU(2) beta 2.2: s = -0.15 +- 0.21. SU(2) beta 2.3: s = +0.13 +- 0.22. Both consistent with zero; excess 0.04-0.14 at every L, 4-25x below U(1) on the same box.

### 8.3 Rule applied (Sec. 0d)
1. Control validity: s_U / sigma_U = 1.53 < 2. NOT met.
=> Verdict for both SU(2) couplings: INCONCLUSIVE (control), by the fixed rule. For the record, the other clauses evaluated anyway: resolution guard met (sigma_SU2 0.21-0.22 < 0.5 s_U = 0.29); the saturation clauses |s| <= 2 sigma and s < 0.5 s_U are both met at beta 2.2 and 2.3; the kill clause is not met at either. So the data have the shape of the pre-registered expectation (SU(2) flat, U(1) rising) but the control's rise is 1.5 sigma, short of the 2 sigma the rule demands. Not a pass; not a kill.
What would close it: U(1) has the largest per-path spread (SD 0.33-0.44); about 2.5x the U(1) paths (40 / 30 / 15) would bring sigma_U to ~0.24 and make a slope of 0.59 a 2.4 sigma control at ~1.3 h more CPU. That is a new run with its own pre-registration, not a re-reading of this one.

### 8.4 SECONDARY estimator K_lb (full embedding, runs 1-3 estimator): an estimator artifact, demonstrated
Excess integrals: SU(2) beta 2.2: 10.6 / 53.8 / 175.0; beta 2.3: 13.0 / 62.8 / 204.7; U(1): 5.7 / 26.0 / 76.9 (L = 8 / 12 / 16). Fed mechanically into the rule these give "KILL" at both couplings (slopes 119 and 201 vs U(1) 76). The pre-registration excluded K_lb from the verdict because of its sample-size limit; what it actually does is worse and in the opposite direction from the one feared:
- Excess / L^4 is constant to a few percent: SU(2) 2.2: 2.59e-3, 2.59e-3, 2.67e-3; 2.3: 3.18e-3, 3.03e-3, 3.12e-3; U(1): 1.38e-3, 1.25e-3, 1.17e-3. The statistic scales with the number of embedding coordinates d, in both groups. No physical mode of a measure whose single links are pinned von Mises-Fisher variables gives a unit-direction variance proportional to the volume; a photon gives log L.
- Null test [computed, trackAC_run4_null-check_v1.0_11-22-2026.py -> trackAC_run4-nullcheck_v1.0_11-22-2026.txt]: iid coordinates with variance 0.15 (true ||Cov||_op = 0.15 exactly), n = 120, split half 60/60. Independent samples: K_lb = 0.13-0.15 at d = 65k, 332k, 1.05M (correct). AR(1) in the sample index with rho = 0.85 (tau_int = 6.2 samples, the measured tau_lb): K_lb = 22.8 / 127 / 394, proportional to d. The split half removes the Marchenko-Pastur inflation only when the halves are independent; with autocorrelated samples half A's top direction is the chain's current diffusive displacement, and half B keeps moving along it, so the inflation ~ sigma^2 d / n leaks through. The beta = 0 baselines are exact independent heatbath draws (tau ~ 0), so they do not show it, and the "excess" is this leak. Magnitudes match the measured K_lb (SU(2) t = 0.25: 41 at L = 8 in the timing run, 279 at L = 16).
- Consequence for runs 1-3 [derived, estimate only]: the same leak scales as d / n_half; with the run-3 settings it is ~0.2 on SU(2) 4^4 (n = 800) against a measured K_lb ~2, but ~4-5 on U(1) 8^4 (n = 300) against a measured ~9.6 at t = 0.5, assuming the same tau. So the run 1-3 "collective excess" numbers (Sec. 4.2, 4.4: 2-5 in the exponent, growth 4^4 -> 8^4) are partly or largely this artifact, especially on 8^4. The defect results (Sec. 4.3, single-link variances, no high-dimensional estimator) are not affected. Any K_lb statement in Sec. 4-6 about box growth should be read with this caveat; K_sub (fixed 108/36-dimensional subspace, leak ~0.04 and the same at every L) is the usable estimator.

### 8.5 Verdict of run 4
INCONCLUSIVE by the fixed rule: the U(1) control rises (0.52 -> 0.76 -> 0.93) but only at 1.5 sigma, short of the required 2 sigma, so the method has not yet been shown to see box growth where it must. Under that caveat: at confined beta 2.2 and 2.3 on 8^4-16^4 the SU(2) low-momentum excess is flat in L (slopes -0.15 +- 0.21, +0.13 +- 0.22) and 4-25x below U(1), no box deconfined, no kill signal. Separately, the full-embedding estimator used in runs 1-3 is shown to produce a volume-proportional artifact from sample autocorrelation; the run 1-3 collective-excess numbers need that discount.

Files added: trackAC_run4_box-growth_v1.0_11-22-2026.py, trackAC_run4_analyze_v1.0_11-22-2026.py, trackAC_run4_null-check_v1.0_11-22-2026.py, trackAC_run4-*_v1.0_11-22-2026.txt (15 raw + nullcheck), trackAC_run4_analyze-output_v1.0_11-22-2026.txt, trackAC_run4_excess-vs-logL_v1.0_11-22-2026.png. Not committed, not pushed.

---

## 0e. Run 5 pre-registration: closing run, pooled with run 4 (written 11-22-2026, after run 4, before any run-5 number)

Purpose: run 4 was INCONCLUSIVE only because the U(1) control slope was 1.5 sigma (0.59 +- 0.38). Run 5 adds paths so the control can reach the 2-sigma bar or fail to; the rule is NOT changed. Knowing run 4's result, this is a pre-declared extension (fixed sample, fixed rule), stated as such; it is not stopped early or extended again on its outcome.

Same script (trackAC_run4_box-growth_v1.0_11-22-2026.py), same settings (tree gauge, t grid {0.25, 0.5, 1, 2, 4, 8}, nsamp 120, 10 decorrelation sweeps, 200 thermalisation sweeps per process, paths 20 sweeps apart, one Brownian path per X), new seeds (201+). New paths:
| cell | L = 8 | L = 12 | L = 16 |
|---|---|---|---|
| U(1) beta 1.2 | 32 | 12 | 24 |
| U(1) free | 16 | 4 | 14 |
| SU(2) beta 2.2 | 8 | 4 | 8 |
| SU(2) beta 2.3 | 8 | 4 | 8 |
| SU(2) free | 12 | 4 | 8 |
Pooled totals (run 4 + run 5): U(1) 48 / 24 / 30, U(1) free 20 / 8 / 16; SU(2) each beta 24 / 16 / 14, SU(2) free 16 / 8 / 10. Weight on L = 8 and 16 because the endpoints set the slope. Planned CPU ~6.5 h on 10 parallel processes (16 cores, a few left free).

Pooling rule (fixed now): every complete path of run 4 and run 5 in a cell is pooled with equal weight. The free baseline K_free(L, t) is the mean over ALL pooled free paths of that group and L; the excess of every beta path (run 4 paths included) is recomputed against this pooled baseline. Mean, SD, n per cell over the pooled paths. Nothing is dropped except incomplete paths.

Error and rule: exactly Sec. 0d. The binding cell SE is the 0d form, SE = sqrt(SD^2/n + (trapezoid of the per-t SE of the free mean)^2). Note found after run 4: the free term in that form is the trapezoid of per-t SEs, an upper bound on the SE of the free paths' trapezoid (it ignores that per-t errors partly cancel); it is conservative. The direct form, SE_free = SD over free paths of their trapezoid / sqrt(n_free), is computed and reported next to it, but the verdict uses the 0d form. Projected U(1) slope SE: ~0.17 (0d form), ~0.14 (direct form); SU(2) ~0.10-0.12 (0d form), ~0.06 (direct form).
Rule clauses unchanged: control valid iff s_U / sigma_U >= 2; resolution guard sigma_SU2 <= 0.5 s_U; PASS iff |s| <= 2 sigma and s < 0.5 s_U; KILL iff s >= 2 sigma, s > 0 and s >= 0.5 s_U; else PARTIAL. Guards as in 0d (plaquette within 0.005 of 0.5693 / 0.6022, Polyakov below 5 x 0.5/sqrt(L^3), tau_int flag at 6). If the control is still below 2 sigma after pooling, the verdict is INCONCLUSIVE and the track records that this estimator at these sizes cannot resolve the U(1) control at the budget; no run 6 on this question without a changed estimator.
Addendum to 0e (written at launch, before any run-5 number): run 5 computes K_sub only (script argument full = 0); the full-embedding K_lb is not recomputed, since Sec. 8.4 showed it is an autocorrelation artifact and it never entered the rule. Pooled analysis: trackAC_run5_analyze_v1.0_11-22-2026.py (same parsing, statistic and rule as the run-4 analyzer, K_sub only, pooled baseline, both SE forms) over the run-4 and run-5 raw files.

---

## 9. Run 5 results, pooled with run 4 (11-22-2026; Sec. 0e pooling, Sec. 0d rule, applied unchanged)

Ran as pre-registered in 0e: 48 processes, 10 in parallel. All 156 new paths complete. CPU: 27.3k s user + 2.8k s system = 8.4 h, over the 6.5 h plan. Wall: 11 h 55 min (02:34-14:29); the 10 processes averaged 70 percent of one core each. Raw: trackAC_run5-{su2,u1}-L{8,12,16}-b{beta}_v1.0_11-22-2026.txt (15 files, K_sub only). Pooled analysis: trackAC_run5_analyze_v1.0_11-22-2026.py -> trackAC_run5_analyze-output_v1.0_11-22-2026.txt; plot trackAC_run5_excess-vs-logL_v1.0_11-22-2026.png (supersedes the run-4 plot for the verdict). Check: run on the run-4 files alone, the pooled analyzer reproduces Sec. 8 exactly (U(1) 0.586 +- 0.384, SU(2) -0.153 +- 0.206, +0.132 +- 0.219).

### 9.1 Guards (pooled)
- Plaquette: beta 2.2: 0.5697 / 0.5692 / 0.5692 (ref 0.5693); beta 2.3: 0.6028 / 0.6018 / 0.6032 (ref 0.6022). All within 0.005.
- Polyakov: beta 2.2: 0.040 / 0.017 / 0.012; beta 2.3: 0.046 / 0.018 / 0.010, limits 0.110 / 0.060 / 0.039. All boxes confined, no cell excluded.
- tau_int (median, samples): 5.2-6.6 at t <= 0.5, <= 4.3 at t >= 2. The 6-sample flag fires at t = 0.25 in SU(2) beta 2.3 L = 8 (6.1) and in U(1) at all L (6.2-6.6). It fires alike across L, so it cannot create a slope. Those K_sub values are lower bounds.
- Run-4 and run-5 subsets agree within errors in every cell (e.g. U(1) L = 16: 1.01 (6 paths) vs 0.84 (24 paths), SD 0.30).

### 9.2 Pooled table (K_sub; excess = trapezoid of K_sub(beta) - pooled free K_sub, t in {0.25, ..., 8}; spread = SD over paths)
| group | beta | L | excess mean | spread (SD) | SE_0d (binding) | SE direct | n paths (r4 + r5) | n free |
|---|---|---|---|---|---|---|---|---|
| SU(2) | 2.2 | 8 | 0.123 | 0.109 | 0.056 | 0.035 | 24 (16 + 8) | 16 |
| SU(2) | 2.2 | 12 | 0.061 | 0.149 | 0.075 | 0.047 | 16 (12 + 4) | 8 |
| SU(2) | 2.2 | 16 | 0.024 | 0.098 | 0.061 | 0.038 | 14 (6 + 8) | 10 |
| SU(2) | 2.3 | 8 | 0.055 | 0.122 | 0.057 | 0.037 | 24 (16 + 8) | 16 |
| SU(2) | 2.3 | 12 | 0.078 | 0.076 | 0.068 | 0.035 | 16 (12 + 4) | 8 |
| SU(2) | 2.3 | 16 | 0.090 | 0.150 | 0.068 | 0.048 | 14 (6 + 8) | 10 |
| U(1) | 1.2 | 8 | 0.482 | 0.293 | 0.081 | 0.055 | 48 (16 + 32) | 20 |
| U(1) | 1.2 | 12 | 0.706 | 0.359 | 0.120 | 0.086 | 24 (12 + 12) | 8 |
| U(1) | 1.2 | 16 | 0.878 | 0.301 | 0.091 | 0.062 | 30 (6 + 24) | 16 |

### 9.3 Slopes vs log L and the fixed rule
Binding (0d-form SE):
- U(1) beta 1.2: s_U = 0.570 +- 0.174 (3.3 sigma). Control VALID.
- SU(2) beta 2.2: s = -0.144 +- 0.118. Resolution guard met (0.118 <= 0.285). |s| <= 2 sigma, and s < 0.5 s_U = 0.285. PASS (saturation).
- SU(2) beta 2.3: s = +0.051 +- 0.126. Resolution guard met (0.126 <= 0.285). |s| <= 2 sigma, and s < 0.285. PASS (saturation).
Reported, not binding (direct SE): U(1) 0.570 +- 0.118 (4.8 sigma); SU(2) -0.143 +- 0.074 and +0.052 +- 0.085. Same verdicts. Disclosure: under the direct SE, run 4 alone would already have read 2.1 sigma for the control and PASS for both couplings. That form was noticed only after run 4, which is why 0e kept the 0d form binding.

### 9.4 Verdict (runs 4 + 5, by the fixed rule)
**PASS at both confined couplings, with a valid control.** At beta 2.2 and 2.3 the SU(2) low-momentum covariance excess along typical channel paths is flat in the box from 8^4 to 16^4. It stays at 0.02-0.12, which is roughly the size of the estimator's own leak floor (~0.04, Sec. 8.4). It sits 4-35x below U(1) on the same box. U(1) in the Coulomb phase grows with the box at 3.3 sigma, so the method does see box growth where it must. This is the Sec. 5 pre-registered expectation, and the Sec. 5 kill condition did not fire.

What it is and is not:
- It is a box-growth test on 8^4-16^4 at two couplings, in one estimator: a fixed 108-direction low-momentum tangent subspace. It is a lower bound on ||Cov||_op restricted to that subspace. A soft mode outside it (higher momentum, non-plane-wave) is not tested.
- At beta 2.2-2.3 the SU(2) correlation length is a few lattice units, so 16^4 is a few xi. The test says the excess does not grow over 2-4x xi. It says nothing about the beta-dependence needed for (AC) (the 5.38 beta budget). That would need the same test at several beta with L >> xi(beta), so larger boxes as beta grows.
- The measured U(1) slope (0.57) is about half the Gaussian photon reference on this grid (1.1-1.2). The estimator sees the photon's growth but not its full size, the same shortfall as run 3 (Sec. 4.4, P4''). SU(2) flatness is therefore relative to a control that is itself under-read by ~2x. The 2-sigma upper edge of the SU(2) beta 2.3 slope (0.30) is just above 0.5 s_U. The point estimate decides, per the rule, but the margin is not large.
- The earlier runs 1-3 collective-excess numbers remain discounted per Sec. 8.4.
Status of track AC after run 5: alive. The local-defect half is confirmed (Sec. 4.3). The collective half shows box saturation at confined coupling in the one estimator that is free of the volume artifact. The beta-uniform inequality (AC) is still open.

Files added in run 5: trackAC_run5-*_v1.0_11-22-2026.txt (15 raw), trackAC_run5_analyze_v1.0_11-22-2026.py, trackAC_run5_analyze-output_v1.0_11-22-2026.txt, trackAC_run5_excess-vs-logL_v1.0_11-22-2026.png. Not committed, not pushed.

## 10. Note after the independent review (11-22-2026)
trackAC_review-AC1_v1.0_11-22-2026.md found AC-1 and AC-2 correct, but AC-2 bounds C_P by the SUP over configurations X of the noise-averaged weight, so the lemma's target is worst-case in X, not "typical paths". The run 4+5 PASS above therefore measures typical-path behaviour: box saturation of the low-momentum excess at confined beta (a real diagnostic, control valid at 3.3 sigma), not the sup-form inequality the lemma needs. The "[proved]" tag on the defect cap in Sec. 5 point 2 should read [computed] (cap proved per diagonal link block only).
