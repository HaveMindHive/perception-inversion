# Review of trackAC Proposition AC-1, the compactness cap, and the U(1) excess (v1.0, 11-22-2026)

Independent adversarial check of trackAC_averaged-curvature_v1.0_11-22-2026.md, Sec. 1.2 (Prop. AC-1, Cor. AC-2, inequality (AC)), Sec. 2.1(b), 2.2, 2.3, with Sec. 3.1 and 5 where they lean on these. The trackAC file was not edited.

Source checked: Chen-Eldan arXiv:2203.04163, text extracted from the arXiv PDF (Claim 22, eqs. (13)-(15); Sec. 3.1.1 eq. (20); Fact 14 eq. (6); Thm 46). Numerical checks: `trackAC_review-AC1-check_v1.0_11-22-2026.py` (included in this bundle; under 10 s, 1 core).

## Summary

| item | verdict |
|---|---|
| (a) variance submartingale | CORRECT (a small citation fix) |
| (b) AC-1 conditioning step and Cor. AC-2 | AC-1 and AC-2 CORRECT as stated. The gloss on them is WRONG: (AC) "along nu-typical channel paths", "rare X enter through probability". |
| (c) which Dirichlet form | CORRECT WITH FIX (metric normalization; the terminal step cannot use Bakry-Emery or Brascamp-Lieb) |
| (d) compactness cap | single-link diagonal block <= 1: CORRECT. "Contributes at most 1 to K(t)": WRONG. "<= 1/4 if unimodal": CORRECT only for the conditional variance, WRONG for the marginal. "Max not sum": CORRECT only for exactly block-diagonal covariance and only at fixed t. Even granted, the cap does not fit the 5.38 beta budget. |
| (e) U(1) excess and "sharp" | arithmetic CORRECT WITH FIX (U(1) baseline). As a computation of the actual compact process: NOT DERIVED. "Sharp for the collective mode": holds for Gaussians only. |

**AC-1 as stated stands** (the weighted Poincare inequality, and Cor. AC-2: C_P(nu) <= ess sup_X w_T(X)). What does not stand is how it is read afterward. Cor. AC-2 takes the WORST configuration X and the full exponential moment over the noise B. It is not a statement about nu-typical X or typical paths. The defect "cap" does not show that the local obstruction is gone.

---

## (a) Variance-conservation / submartingale step: CORRECT

What Chen-Eldan prove (Claim 22, (14), Sec. 3.1.1): this is for a linear-tilt localization d nu_t = nu_t <x - b(nu_t), C_t dW_t>. M_t = Int phi dnu_t is a martingale with dM_t = <v_t, C_t^{1/2} dW_t> and v_t = Int (x - b_t) phi dnu_t. So d Var_{nu_t}(phi) = -|C_t^{1/2} v_t|^2 dt + martingale. Cauchy-Schwarz gives |C^{1/2} v|^2 <= ||C^{1/2} Cov(nu_t) C^{1/2}||_op Var_{nu_t}(phi).

The hypotheses:
- The localization is a linear tilt in a coordinate embedding x in R^n. The trackAC process (C = I on R^{4 nL}) is exactly this.
- The covariance is the covariance of the EMBEDDED coordinates, in the Euclidean operator norm on R^{4 nL}. That is what trackAC uses.
- No gradient enters this step at all. Euclidean vs Riemannian is irrelevant here; it only enters at the terminal Poincare step (item c).
- On the sphere product, exp(-t|x|^2/2) is constant, so nu_t proportional to e^{-beta S + <y_t,x>} Haar is right.

The trackAC form E[e^{A_T} Var_{nu_T}(phi)] >= Var_nu(phi) is the CORRECT form. The drift of e^{A_t} Var_t is e^{A_t}(K_t Var_t - |v_t|^2) >= 0. The martingale part is a true martingale because A_T <= T * tr Cov <= T * nL (since |x_e| = 1) and phi is bounded. So "valid with no a.s. bound on A_T" is right, and the reason is compactness.

Note: the trackAC form is better than Chen-Eldan's printed eq. (20), E[Var_{nu_t}]/Var_nu >= (E e^{A_t})^{-1}. That one does not follow from the submartingale unless A_t is deterministic or bounded almost surely, which is how Chen-Eldan use it. trackAC's Sec. 3.2 table cites "(20) along typical channel paths". Fix: cite Claim 22 and (14) plus the submartingale. (20) is an expectation-of-exponential statement, not a typical-path one.

Citation fix: Fact 14 gives only the exponential-family form (6). It shows that nu_t depends on the path through (y_t, Sigma_t). The identification "nu_t = Law(X | F_t^y) with y_t = tX + B_t, B independent of X" is the channel theorem (El Alaoui-Montanari / AKV Thm 32), not Fact 14.

## (b) From variance conservation plus terminal Poincare to a Poincare inequality for nu

### Proof of AC-1: CORRECT
- Step 1 is (a).
- Step 2 uses the terminal Poincare inequality Var_{nu_T} <= C_P(nu_T) E_{nu_T}|grad phi|^2 for the realised nu_T. It is finite: nu_T has a smooth positive density on a compact connected manifold.
- Step 3: in the channel representation nu_T = Law(X | F_T^y), so E_{nu_T}|grad phi|^2 = E[|grad phi(X)|^2 | F_T]. The weight Z = e^{A_T} C_P(nu_T) depends on the whole path (A_T does). It is still F_T-measurable, which is all that is used. "y_T sufficient" is true but is not what makes the step work. Then E[Z E[g(X)|F_T]] = E[Z g(X)] = E[g(X) E[Z|X]], and E[Z|X] = E_B[...] with B independent of X.
- The SDE process and the channel posterior have the same law (innovation theorem), so step 1 transfers.
- Measurability of y -> C_P(nu^y): it is lower semicontinuous as a sup of continuous ratios, so it is measurable.

Relation to Chen-Eldan: Thm 46 (annealing, variance) needs gap(P(nu_a)) >= delta ALMOST SURELY. Their Brascamp-Lieb route needs a deterministic alpha_t. AC-1 replaces this with conditioning on X. That is legitimate here for one reason: the Langevin Dirichlet form E_mu|grad phi|^2 is LINEAR in mu, so E_{nu_t}|grad phi|^2 is a martingale and conditioning is exact. This is a small genuine generalization, and it is correct.

### Cor. AC-2: CORRECT, but it is a worst-case statement in X
Var <= E[w |grad phi|^2] <= (ess sup w) E|grad phi|^2 is trivial.

The adversarial point is what ess sup means here.
- Assume sup_y C_P(nu^y) < infinity (not proved in trackAC; see the end of this item). Then w_T is continuous in X. The law of the path tX + B on [0, T] depends continuously on X: the Girsanov density is exp(<X, B_T> - T nL/2), using |X|^2 = nL. The functional is bounded: e^{A_T} <= e^{nL T}.
- nu has a continuous positive density w.r.t. Haar. So **ess sup_nu w_T = sup over ALL configurations X in (S^3)^{nL}**. That includes X with a reversed staple on every link, X in rare collective states, and so on.
- So in the unweighted criterion the rarity of X under nu plays NO role. The only averaging is over the channel noise B at fixed X.
- The file says this half-way in AC-2 ("needs an extra argument"). But then (AC) in Sec. 1.2, Sec. 3.3 ("for every nu-typical X"), Sec. 5 point 1 ("rare configurations enter only through the path law ... this is the probability-weighted criterion") and Sec. 6 all read it as averaging over X. That reading is WRONG.

The exponential moment is a second gap. w_T contains E_B[e^{A_T} ...], and E e^{A} >= e^{E A} (Jensen). A bound on Int K dt "along typical paths" does not control E_B e^{A_T}. Rare noise paths with a large A_T (for example paths that delay pinning) can dominate.

Fix for (AC):
    sup_X E_B[ exp(Int_0^T ||Cov(nu_t)||_op dt) C_P(nu_T) ] <= C e^{5.38 beta} poly(n),
an exponential moment at the worst X. Alternatively, keep the weighted inequality of AC-1 and supply the missing weighted-to-unweighted argument (for example Lyapunov or capacity). The probability weighting over X survives only in the weighted form.

Related to (b), in Sec. 3.1: "C_P(nu_T) <= c/(T - 24 beta) for every path" is FALSE for every path. Paths with B_T close to -TX give y_T close to 0, so nu_T is close to nu and C_P(nu_T) is close to C_P(nu). These paths have probability of order e^{-T nL/2}, but they sit inside w_T multiplied by e^{A_T}. Fix: write w_T <= K + eps_T * sup_y C_P(nu^y) and show that eps_T is small. This needs sup_y C_P(nu^y) < infinity, which is plausible (compact manifold, smooth density, Holley-Stroock on bounded |y|, vMF decay at large |y|) but not proved in the file.

## (c) Which Dirichlet form: CORRECT WITH FIX
- The gradient in AC-1 is whatever gradient the terminal C_P(nu_T) is defined with. Step (a) is gradient-free. With the round product metric on unit S^3 (the metric induced by the embedding), |grad_M phi| is the tangential projection of the Euclidean gradient of any extension. It equals the Euclidean gradient of the 0-homogeneous extension.
- The Dirichlet form E_nu|grad_M phi|^2 is that of the reversible Langevin dynamics dU = -beta grad_M S dt + sqrt(2) dB_M on M. So AC-1/AC-2 give a gap for that generator on all of L^2(nu), and a fortiori on the gauge-invariant sector.
- A Euclidean-gradient form of an arbitrary extension is >= the Riemannian one. So it is not the right object and is not needed.
- Fix 1 (normalization): SZZ put the metric <X,Y> = tr(XY*) on su(N). For SU(2) that is 2x the unit-quaternion round metric (|i sigma_k|^2_tr = 2), and their SDE has its own time normalization. So C_P(SZZ) = c C_P(round) with a fixed c (a factor 2, possibly 4). This is harmless for the exponent but must be carried into Target S and into the "12 beta SZZ = 24 beta Euclidean" conversions. Sec. 3.1 does carry the factor 2. State it once in AC-2.
- Fix 2 (terminal step): Chen-Eldan's terminal step is Brascamp-Lieb with nu_t being Sigma_t-strongly log-concave. That is NOT available here: on the sphere the Gaussian factor is constant, so the tilt adds no uniform convexity. The Bakry-Emery curvature of e^{<y,x>} on unit S^3 at x is Ric + <y,x> = 2 + <y,x>, which is NEGATIVE on the cap antipodal to y once |y| > 2. So "T(beta) := the first time the realised terminal measure is uniformly log-concave on the sphere product" (Sec. 1.2) never happens. Replace it with "the first time C_P(nu_T) <= c/T". That needs a single-sphere, uniform-in-field Poincare/LSI for vMF plus a perturbation argument, as Sec. 3.1 half-says. It is not Bakry-Emery.

## (d) Compactness-cap claims
1. "For any direction v supported on one link, Var_{nu_t}(<v, x>) <= 1": CORRECT. <v, x_e> is in [-1, 1]. The 4x4 diagonal block has trace 1 - |E x_e|^2 <= 1, so its norm is <= 1.
2. "<= 1/4 for a unimodal von Mises-Fisher": CORRECT for the CONDITIONAL law of x_e given the other links. For SU(2) that conditional is exactly vMF(y_e + w_e). Checked numerically: max over kappa of the variance along the mean is 0.25000, attained only at kappa = 0, and transverse = A_4(kappa)/kappa <= 1/4. It is WRONG for the MARGINAL under nu_t, which is what enters Cov(nu_t): Var = E[Var_cond] + Var(E_cond). A mixture of vMF(+50 mu) and vMF(-50 mu) has Var<mu,x> = 0.94. So the marginal cap is 1, not 1/4. The Sec. 2.3 bump height "<= 1/4 - 1/(4+t)" uses the wrong one.
3. "A single reversed link contributes at most 1 to K(t)": WRONG as a statement about ||Cov||_op. The operator norm is not additive over links, and the off-diagonal blocks Cov(x_e, x_f) count.
   Counterexample (exact): two links on S^3 x S^3 with weight exp(J<x_e,x_f>), which is the SU(2) form Re tr(U_e U_f^dagger)/2. The covariance is [[I/4, A_4(J) I/4],[A_4(J) I/4, I/4]], with norm (1 + A_4(J))/4 = 0.31, 0.41, 0.48, 0.49 at J = 1, 4, 16, 64. Each diagonal block is <= 1/4, but the pair gives about 1/2. m coherently coupled links give up to m/4.
   At t = 0 gauge symmetry kills these cross terms. For t > 0 the tilt fixes the gauge and they are generic. A reversed link's relaxation moves its staples (18 neighbouring links). The honest bound is the block Schur test, ||Cov|| <= max_e Sum_f ||Cov(x_e, x_f)||. That is a decay-of-correlation statement under nu_t, which is the hard part again.
   Sec. 4.3 measures only the diagonal entry Var_t(<tau_e*, x_e*>). It cannot detect the cross terms, so P2 "confirmed" does not test the cap on the norm.
4. "Independent defects enter by max, not sum": CORRECT as linear algebra only for an exactly block-diagonal covariance (zero cross-covariance), which nu_t does not have. Even then it holds only AT EACH t. The criterion integrates the max over t. If defects cross at different times (|w_e| spread over [0, ~24 beta]), the integral of the max envelope approaches the sum of the bumps, not the largest one. Under Cor. AC-2 the sup over X lets the adversary pick X whose defects tile the whole window. So "N defects cost the same as one" is WRONG for the integrated quantity.
5. Budget arithmetic, granting everything: Sec. 3.1 puts the non-convex window at [0, ~25 beta] (Euclidean units).
   - With the honest marginal cap 1: the envelope excess is up to Int_0^{25 beta} (1 - 1/(4+t)) dt, about 25 beta.
   - With the conditional cap 1/4: about 6.25 beta - log(1 + 6.25 beta).
   Both exceed 5.38 beta for large beta. So the cap ALONE does not remove the local obstruction within Target S.
   What removes it in the data is the empirical absence of any bump (Sec. 4.3). Real defects have c_e > -1, so the minimal resultant |w_e| sqrt(1 - c_e^2) stays large. That is a measurement on 2^4-8^4 with diagonal entries only, not a theorem.
   The Sec. 5 point 2 tag "[proved + computed]" should be "[computed; the cap shown is per diagonal block only]".

Minor: the per-defect integral is not "<= ~1". A Haar-crossing bump 1/(4 + |t - w|) against 1/(4 + t) integrates to about log(w/8), which grows like log beta. This is harmless next to beta, but the stated O(1) is not right.

## (e) U(1) excess and the "sharp" claim
Arithmetic: CORRECT. A Gaussian mode with precision lambda under the channel has variance 1/(lambda + t), and Int_0^infinity [1/(lambda+t) - 1/(4+t)] dt = log(4/lambda). With lambda = beta k_min^2 and k_min = 2 pi/L, this is log(L^2/(pi^2 beta)). The photon test function check is also right in the spin-wave approximation. For f = dA with d^T d A = k^2 A: Var(Sum f_p theta_p) = |f|^2/beta and E|grad|^2 = k^2 |f|^2, so C_P >= 1/(beta k^2) = L^2/(4 pi^2 beta). At beta = 1.2, close to beta_c, beta should be read as a renormalized beta_R. The rigorous massless photon is Froehlich-Spencer.

Fix (baseline): for U(1) the free baseline is the circle (Haar variance 1/2), K_free(t) approximately 1/(2 + t). Checked: E_B[transverse var] = 0.39 at t = 1 and 0.123 at t = 8, against 1/(2+t) = 0.33 and 0.10. So the U(1) excess is log(2/(beta k^2)) = log(L^2/(2 pi^2 beta)). This changes the constant, not the 2 log L. For S^3, 1/(4+t) is a fair proxy (0.21 vs 0.20 at t = 1; 0.095 vs 0.083 at t = 8). The max over nL links adds a sub-polynomial factor e^{O(sqrt(log n))}.

NOT DERIVED for the actual compact process: the formula assumes the photon direction has covariance 1/(beta k^2 + t) for all t in [beta k^2, ~4]. In the unfixed compact theory Cov(nu_0) = I/2 (Elitzur), and the run-2 tangent-plane-wave ratios are 0.8-1.3, so it does not. The fallback "continuity of Var_t(phi) forces Int K >= log(t_fix/(beta k^2))" is only an in-expectation statement, E[e^{A_{t_fix}} Var_{t_fix}(phi)] >= Var_0(phi), not a pathwise one.

What IS rigorous, given AC-1: sup_X w_T >= C_P(nu) >= ~L^2/(4 pi^2 beta). So the criterion's right-hand side must grow like L^2 for U(1), and U(1) correctly fails (AC). But the growth may sit in the exponential moment over rare B, or in the terminal factor C_P(nu_T), rather than in a typical-path excess integral. So "U(1) fails (AC) by 2 log L" is CORRECT for the sup-exponential-moment form of (AC) from item (b). The claim that the typical-path excess integral grows like 2 log L is not shown.

"Sharp for the collective mode", "excess = log(C_P(nu)/C_P(free))":
- For a Gaussian it is EXACT: e^{A_T} C_P(nu_T) = ((lambda+T)/lambda) * 1/(lambda+T) = 1/lambda = C_P(nu), deterministically, for every T and every path. Verified.
- For the compact non-Gaussian theory it is NOT established. AC-1 loses at Cauchy-Schwarz (tight only if Cov(x, phi) stays along the top covariance direction for all t), at Jensen over B, and at the sup over X.
- The measured top covariance direction is about half along the gauge orbit (Sec. 4.2: gauge fraction 0.5). Such directions inflate A_T with no matching slow gauge-invariant Langevin mode. That is exactly where the bound is lossy.
- Also, C_P(free) for the compact models is 1/3 (S^3) or 1 (circle), not 1/4 or 1/2. That only changes a constant.
- So "(AC) for the collective mode IS the statement C_P <= xi^2/beta, no slack" is an equivalence in the Gaussian model only. In the real model (AC) is a sufficient condition with unquantified loss. A failure of (AC) for SU(2) would not refute the gap.
- The Langevin heuristic itself (C_P ~ 1/(beta m^2) = xi^2/beta, xi ~ e^{2.69 beta} one loop; 6 pi^2/22 = 2.692 checked) is a Gaussian/model-A heuristic. The perturbative pinned-gauge gluon is massless for L << xi, so there SU(2) should look like U(1) (~2 log L). The file does say this.

## Verdict
AC-1 stands as stated: it is a correct weighted Poincare inequality, and Cor. AC-2 is correct. Three readings must change:
1. The criterion is worst-case in X with an exponential moment over the noise. It is not "nu-typical paths".
2. The compactness cap bounds the diagonal block only. It is not a bound on a defect's contribution to the operator norm, it does not make defects cost "max not sum" in the integrated quantity, and even granted it does not fit 5.38 beta. The absence of defect cost is empirical.
3. "Sharp / exact for the collective mode" holds for Gaussians only. The U(1) failure is rigorous only through C_P(nu) >= L^2/beta and AC-1, not through the typical-path excess computation.

Also replace the "uniformly log-concave" terminal time and the "for every path" terminal bound (item c, Sec. 3.1).
