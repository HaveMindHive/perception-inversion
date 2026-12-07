# Track MS: multiscale (Polchinski / two-scale) Bakry-Emery for the neutral purity lemma, 4D lattice SU(2) (v1.0, 11-22-2026)

One idea: trackCV killed the ONE-SHOT quotient Bakry-Emery bound above beta_W ~ 0.45-0.5 (a constant curvature ~1.6 against a Hessian that grows with beta; concavity in beta makes the kill permanent). Can applying curvature SCALE BY SCALE (Bauerschmidt-Bodineau's multiscale Bakry-Emery along the Polchinski flow, or a two-scale disintegration) give the uniform-in-beta estimate the neutral purity lemma needs (main note, Sec. 3)?

Tags: [proved] written proof here or a standard theorem applied exactly; [derived] algebra from stated inputs; [known: cite] literature read for this note (text extracted from arXiv PDFs, or arXiv abstracts); [computed] this file's script; [reading] interpretive remark or judgement, not part of the mathematics; [conjecture]; [dead] route closed, with the reason.

Read for this note: the main note, trackCV (.md, .py, L2/L3/L4 runs), trackLA, trackHX (filter), trackHO Sec. 0-1, trackWP2 short answer, trackDR4 Sec. 0; Bauerschmidt-Bodineau-Dagallier survey arXiv:2307.07619 Sec. 3.3 (Theorem 3.6, the multiscale criterion, read in full); Bauerschmidt-Bodineau arXiv:1712.03676 (Theorem 1 and eq. (7)); Piazza-Shen arXiv:2610.35286 (read in full: 2D SU(N) LSI at all couplings by two-scale disintegration); Shen-Zhu-Zhu arXiv:2204.12737 (Thm 1.4, Cor 1.6, Sec. 4.3); Chen-Eldan arXiv:2203.04163 (abstract); Nissim arXiv:2510.22788 (abstract, intro); Cao-Nissim-Sheffield arXiv:2505.16585 and arXiv:2509.04688 (abstracts). Web search 11-22-2026 for log-Sobolev / lattice gauge 2024-2026: nothing in 3D or 4D beyond strong coupling.

---

## 0. Pre-registration (written before any number was computed)

### 0.1 The quantity
Two-scale proxy for the per-scale condition, on the finest scale. Coarse map pi: SU(2)^{links of L^4} -> SU(2)^{links of (L/2)^4}, straight-path decimation V_mu(X) = U_mu(2X) U_mu(2X + mu) (gauge covariant for the coarse gauge group; the fibers pi^-1(v) are invariant under gauge transformations at every site that is not an endpoint of a coarse path). Facts used, all exact [proved, Sec. 3.1]: the fibers are totally geodesic in M = SU(2)^links (so the fiber Hessian of beta S is the M-Hessian restricted to ker d pi); the coarea factor det(d pi d pi^T)^{-1/2} is constant (d pi d pi^T = 2 I per coarse link), so the conditional density on the fiber is e^{-beta S} times Haar-induced volume; the fiber Ricci is Ric_M minus the sum of sectional curvatures with the normal directions (Gauss equation, II = 0).

Tensor computed, SZZ normalization (Ric_SU(2) = 1), on the subspace H_fine := (im D + im d pi^T)^perp (fine tangent directions orthogonal to all gauge directions and to all coarse-link directions):
  K_fine = [Ric_M - Sec(W) + QA + beta Hess S - (1/2) Hess log det D^T D] restricted to H_fine,
with W = im D + im d pi^T and Sec(W)(X,X) = sum over an orthonormal basis of W of K_M(X, w_j) (removes the vertical sectional curvatures AND the fiber-normal sectional curvatures in one consistent projector), QA = trackCV's O'Neill term of the FULL quotient (an upper bound for the fiber-quotient O'Neill term, since the fiber's vertical space is a subspace of V and the horizontal sum has fewer terms), HLD as in trackCV. So K_fine is an OPTIMISTIC (upper-bound) proxy for the exact Bakry-Emery tensor of the conditional measure "fine field given coarse field" modulo the orbit-volume term (which is ~ -0.01 on these boxes, trackCV). A negative lowest eigenvalue of K_fine kills the exact one; a positive one certifies nothing (sampling), as in trackCV.

Also computed: lam_BFP (trackCV's full quotient tensor on H, for reference, same configs); the lowest eigenvector x of the BFP tensor on H, its effective number of links N_eff = 1/sum_e |x_e|^4 (x unit norm) and its fine fraction |P_{H_fine} x|^2; lam_fine_noQ (K_fine without the O'Neill term).

Boxes and couplings: 2^4 (coarse lattice 1^4, 4 coarse links; 10 configs) at beta_W = 0.3, 0.5, 0.7, 1.0, 1.5, 2.0, 2.5; 4^4 (coarse 2^4, 64 coarse links; 2 configs) at beta_W = 0.5, 0.7, 1.0, 1.5, 2.0, 2.5. Heatbath from trackFG, cold start, 100 sweeps then every 10. CPU budget < 25 min.

### 0.2 Predictions (fixed now)
- P1 (my expectation, stated as a prediction): the lowest eigenvalue of K_fine is NEGATIVE on every sampled 4^4 configuration for beta_W >= 0.7, and within 0.5 (SZZ units) of lam_BFP at every beta. Reason: the negative directions of beta Hess S at these couplings are LOCAL (a link whose six staples point the wrong way), not long-wavelength; one blocking removes 6% of the directions and cannot shelter a local direction.
- P2: the killer eigenvector of the BFP tensor is localized: N_eff <= 24 links (of 1024 on 4^4) at beta_W >= 1.0, and its fine fraction >= 0.8.
- Kill test K (for the pointwise per-scale form of the multiscale idea): P1 confirmed at any beta <= 1.0 on 4^4 => the pointwise Bakry-Emery condition for the finest-scale conditional measure fails at the same couplings as the one-shot bound, and by the trackCV concavity argument (K_fine is affine in beta at fixed configuration, with lam(0) = fiber-quotient Ricci > 0) it fails for every larger beta. The multiscale argument can then proceed only through the integrated criterion (BBD Theorem 3.6 with negative lambda-dot) or through Holley-Stroock on the fine conditionals, whose budget is computed in Sec. 4.
- Alive test A: lowest eigenvalue of K_fine >= 0 on every sampled 4^4 configuration for beta_W in [0.5, 1.5] while lam_BFP < 0 there => the finest-scale pointwise condition survives one blocking; the whole question moves to the coarse marginal (Sec. 3.3) and the track stays open.
- F6 control (U(1)) needs no new run: for U(1) every curvature term is identically 0 at every scale (trackCV Sec. 3, and Piazza-Shen Remark 1.2 say the same for the 2D proof), so the per-scale condition fails for U(1) at every scale and every beta. The filter is passed, trivially, exactly as in trackCV.

(Sections 1-6 written after the run; the pre-registration above was not edited.)

---

## 1. The multiscale Bakry-Emery criterion, stated exactly [known: cite]

**Polchinski form** [known: Bauerschmidt-Bodineau-Dagallier, arXiv:2307.07619, Theorem 3.6, read in full]. Measure nu_0(dphi) proportional to e^{-V_0(phi)} P_C(dphi) with P_C a Gaussian reference of covariance C = Int_0^inf Cdot_t dt on a LINEAR space X; renormalised potentials V_t = -log(e^{-V_0} * P_{C_t}) (they solve the Polchinski equation). Criterion (3.32): there are real numbers lambdadot_t, ALLOWED NEGATIVE, with
  for all phi in X, t > 0:   Cdot_t Hess V_t(phi) Cdot_t - (1/2) Cddot_t >= lambdadot_t Cdot_t.
Then nu_0 satisfies LSI with 1/gamma = Int_0^inf e^{-2 lambda_t} dt, lambda_t = Int_0^t lambdadot_s ds (3.33)-(3.34). The ordinary Bakry-Emery criterion is the case Cdot_t = e^{-lambda t} id. Two features matter here: the condition is POINTWISE in the field at each scale (worst configuration), but INTEGRATED over scales (a stretch of negative lambdadot_t is allowed if e^{-2 lambda_t} stays integrable). The cost of a negative stretch is exactly exp(2 Int |lambdadot| dt) over that stretch.

**Two-scale disintegration form** [known: Piazza-Shen arXiv:2610.35286 Sec. 5-6, read in full; they credit Otto-Reznikoff 2007, Grunewald-Otto-Villani-Westdickenberg 2009, Bauerschmidt-Bodineau 2019 (not re-read here)]. Split the field U = (s, x) (coarse s, fine x), mu(ds dx) = mubar(ds) nu_s(dx). Chain rule (6.1): Ent_mu(F^2) = mubar(Ent_{nu_s}(F^2)) + Ent_mubar(nu_s(F^2)). Needed: (i) LSI for every conditional nu_s with a constant K uniform in s (they use Holley-Stroock on each block, K = e^{osc}); (ii) LSI for the marginal mubar (they use Bakry-Emery on the Lie group: Ric_G - Hess Hbar >= 1/2); (iii) the cross term, their Lemma 6.1: sum_{e in S} |grad_e sqrt(nu_s(F^2))|^2 <= 2 sum_e nu_s(|grad_e F|^2) + C K t^2 n sum_i nu_s(|grad_i F|^2), proved from the Poincare inequality of nu_s and the bound ||grad_e H||_inf <= 2t on the interaction. Final constant of order K t^2 n times the marginal's constant. Iterating the split scale by scale gives a product of per-scale factors; this is the discrete-scale version of (3.33).

**Other known pieces** (read: abstracts only, where marked). Chen-Eldan arXiv:2203.04163 (abstract): "localization schemes" generalise stochastic localization and the Polchinski flow to any measure on any space, as a martingale of measures; the Polchinski flow is the Gaussian instance. Shen-Zhu-Zhu arXiv:2204.12737 Thm 1.4 and Cor 1.6 / Cor 4.11 (read): one-shot Bakry-Emery with the group Ricci gives LSI and exponential decay of covariances with a rate "depending on K_S, N, d" (their Sec. 4.3 follows Guionnet-Zegarlinski Sec. 8.3), beta_W < 1/12 in our units (trackCV). Nissim arXiv:2510.22788 (abstract): U(N) has no uniformly positive Ricci, so Bakry-Emery fails even at strong coupling and he needs a cluster expansion for the U(1) part. Cao-Nissim-Sheffield arXiv:2509.04688 (abstract): the SZZ dynamics verifies the Durhuus-Frohlich mass-gap condition and gives the area law in the 't Hooft regime; arXiv:2505.16585: expanded area-law regimes via master loop equations, strong coupling only. Web search 11-22-2026: no 3D or 4D log-Sobolev result for lattice gauge theory beyond strong coupling; the 2D all-coupling result (Piazza-Shen, Oct 2026) is the state of the art and is the exact idea of this track in the dimension where it works.

---

## 2. Is there a gauge-covariant Polchinski flow for lattice YM? [derived]

Strictly: no. The Polchinski flow decomposes the covariance of a Gaussian reference measure on a linear space. The Wilson measure is Haar^{links} x e^{-beta S}; Haar on SU(2)^links has no linear structure, no Gaussian, and no spatial covariance to decompose. What exists, gauge covariantly:

(a) **Heat-kernel localization on the group**: nu_t = e^{-beta S} * p_t with the product heat kernel on SU(2)^links (the Chen-Eldan / Follmer scheme on a Riemannian manifold; its generator is the SZZ Langevin dynamics). Gauge covariant (the heat kernel is Ad-invariant, the gauge action is isometric). But the "scale" is an ANGLE on each link, not a lattice distance: no coarse lattice ever appears, nothing is renormalised. The per-time tensor is Ric + Hess V_t, V_t = -log P_t e^{-beta S}; at t = 0 it is trackCV's one-shot tensor (negative above beta_W ~ 0.45 on real configurations); whether the integrated criterion rescues it depends on a lower Hessian bound for -log P_t e^{-beta S} along the group heat flow, and I know of none that improves with t (on R^n the analogue Hess V_t >= kappa/(1 + kappa t) gets WORSE for kappa < 0). No RG content; not pursued.

(b) **Two-scale disintegration by blocks** (Piazza-Shen's construction, one Kadanoff step): coarse variables = a subset of links, or words in links; gauge covariant by construction. Iterated scale by scale it is a cellular hierarchy whose final marginal is the exact effective action of the coarse links: block-spin RG in Balaban's sense. The "renormalised potential V_t" of Polchinski is here the effective action V_k of the blocked links, and the Gaussian covariance decomposition is replaced by the chain of fibers of the blocking maps pi_k.

(c) **Gradient (Wilson) flow as the flow**: gauge covariant and smoothing, but a diffeomorphism at finite flow time: no fibers, no disintegration. It defines coarse OBSERVABLES, not a coarse MEASURE. It can only serve as a smarter pi_k ("flow, then decimate"), i.e. a variant of (b).

(d) **Stochastic quantization with scale-coloured, gauge-covariant noise** (the lattice shadow of Chandra-Chevyrev-Hairer-Shen's construction): Langevin on SU(2)^links whose noise covariance Cdot_t lives at lattice scale t. This is the closest literal analogue of a Polchinski decomposition for YM; the renormalised potential would again be a Balaban-type effective action; nothing of this kind exists in the literature for lattice YM (search 11-22-2026).

So the honest replacement is (b): iterated two-scale disintegration = block spin. Everything below is phrased in it.

---

## 3. The per-scale condition in our setting, and the 2D proof taken apart

### 3.1 Facts about the decimation fiber [proved]
Coarse map pi(U)_{(X,mu)} = U_mu(2X) U_mu(2X + mu) (straight two-link paths from even sites). For one coarse link with fine links (U_1, U_2): the M-geodesic t -> (e^{t x} U_1, e^{-t Ad(U_1^{-1}) x} U_2) satisfies e^{tx} U_1 e^{-t Ad(U_1^{-1})x} U_2 = e^{tx} e^{-tx} U_1 U_2 = U_1 U_2, so every fiber tangent vector is the velocity of an M-geodesic lying in the fiber: the fibers are totally geodesic, II = 0, and the fiber Hessian of any function equals its M-Hessian restricted to ker d pi. The Jacobian blocks are (I, Ad(U_1)), so d pi d pi^T = 2I per coarse link: the coarea factor is constant and the conditional measure on a fiber is e^{-beta S} times the induced Riemannian volume. By the Gauss equation with II = 0 the fiber Ricci is Ric_fiber(X,X) = Ric_M(X,X) - sum_j K_M(X, n_j) over an orthonormal basis of the normal space. For the product of round S^3's K_M(X,N) |X|^2 |N|^2 = sum_e (|x_e|^2 |n_e|^2 - <x_e,n_e>^2), so the correction is the per-link quadratic form tr(P_N,ee) I - P_N,ee with P_N the normal projector; same algebra as trackCV's vertical term with P_V replaced by P_N. (For a paired fine direction this removes 1/2 of the Ricci in SZZ units: a totally geodesic fiber is LESS curved than M.) The script uses the combined projector onto W = im D + im d pi^T, which handles the overlap of gauge and normal directions consistently.

### 3.2 The chain and the per-scale inequality [derived]
Let pi_k: scale k -> k+1 be gauge-covariant blockings, mu_0 the Wilson measure on the (2n)^4 torus, mu_{k+1} = (pi_k)_* mu_k with density e^{-V_{k+1}} against Haar (V_{k+1} = the exact effective action; it exists, it is not explicit). Applying the two-scale chain rule at every k with Piazza-Shen's constants gives, schematically,
  C_LSI(mu_k) <= 2 K_k + (2 + C K_k t_k^2 n_k) C_LSI(mu_{k+1}),
K_k = sup_v C_LSI(mu_k^v) over all fibers pi_k^{-1}(v), t_k a bound on ||grad_e V_k||_inf, n_k the number of fine links per block.

**Per-scale condition (MS-k), the precise statement this track asked for.** Two parts.
- (F_k) FINE: for every coarse configuration v at scale k, the conditional measure on the fiber pi_k^{-1}(v) satisfies LSI with constant K_k uniform in v. Pointwise-curvature form: Ric_{fiber/gauge} + Hess_fiber(V_k) >= rho_k > 0 at every point of every fiber (this is the tensor K_fine of Sec. 0, with V_k in place of beta S at k = 0). Oscillation form: osc_fiber(V_k) <= omega_k, K_k <= e^{omega_k} C_Haar (Holley-Stroock).
- (T_K) TERMINAL: at the last scale K, Ric_B + Hess V_K >= rho_K > 0 pointwise on the gauge quotient of SU(2)^{coarse links} (trackCV's one-shot tensor, for the effective action instead of the Wilson action).
Then C_LSI(mu_0) <= (product over k < K of (2 + C K_k t_k^2 n_k)) x (2/rho_K) + lower terms.

**What the lemma needs from C_LSI.** A volume-uniform LSI/Poincare constant gives exponential decay of covariances in lattice units with a rate that depends on the constant (SZZ Cor 4.11 via Guionnet-Zegarlinski; not re-derived here). The neutral purity lemma needs, on the (2n)^4 box with n <= C e^{kappa beta}, kappa <= 5.38, the zero-flux transfer spectrum to satisfy sum_{a>=2} (lambda_a/lambda_1)^n <= 2^-15, i.e. a rate m with m n >~ 11 + log(number of states). Converting an LSI constant into a transfer-matrix rate needs the slab argument of trackOM/SHARP and loses constants, but the direction is fixed: C_LSI(mu_0) must be at most about e^{kappa beta} x poly(n). Two targets:
- Target W (weak): C_LSI uniform in the volume at each fixed beta, ANY dependence on beta. This is Piazza-Shen's kind of statement; in 4D it would give exponential clustering at every lattice coupling (unknown above strong coupling), but not the Clay gap (a tower-size constant gives a tower-size correlation-length bound, zero in physical units).
- Target S (strong, = the lemma): C_LSI <= C e^{kappa beta} poly(n), kappa <= 5.38.

### 3.3 The 2D proof, line by line, and where each line breaks in 4D [known: Piazza-Shen; derived]
2D mechanism: the interior links of an m x m block integrate EXACTLY to a group convolution w^{*n}(W_dB) of the single-plaquette weight along the boundary word (their (3.1)); Lemma 2.2: ||Hess log w^{*n}||_inf <= 4 M r^{n-1}, r = 1 - e^{-2t}/2, t = N^2 |beta|. So for n >~ e^{2 N^2 beta} log M the block-boundary action is beta-INDEPENDENT and tiny, Ric_G = N/2 wins, (T_K) holds with rho = 1/2. The conditionals get Holley-Stroock, K = e^{4 t n}; the cross term is Lemma 6.1. Their final constant is C_{N,beta} ~ exp(c N^2 beta e^{2 N^2 beta}) [derived from their constants]: finite at every beta, a tower in beta; their Sec. 7 argues that C_LSI -> infinity as beta -> infinity is genuine (a non-minimising critical point with vanishing Hessian forces C_LSI >= c beta^{1/3}). This is a Target-W proof.

4D, each line:
1. Conditional independence of block interiors given the whole boundary 3-skeleton: TRUE in every dimension (each plaquette lies in one closed block). [proved, trivial]
2. The marginal. The boundary variables of a 4D block include the links of its 3-faces, and the plaquettes INSIDE those faces are not integrated: they keep the weight e^{beta Re tr U_p}. So Hess Hbar contains beta Hess S restricted to the face plaquettes: proportional to beta, no contraction, at every block size. In 2D this cannot happen because a 2D block has a 1-dimensional boundary carrying no plaquettes: the boundary links enter only through the holonomy word. [derived] This is the exact sentence behind Piazza-Shen's remark that in higher dimensions "conditional integrations would naturally produce nonlocal, larger Wilson loops".
3. Repair by a cellular hierarchy (4-cell interiors given the 3-skeleton, then 3-face interiors given the 2-skeleton, then 2-face interiors given the 1-skeleton): the final marginal is the exact effective action V_K of the coarse links. It is not a convolution of anything; it is Balaban's effective action. (T_K) then reads: Hess V_K <= Ric_B (about 1.6 in SZZ units, trackCV) at EVERY coarse configuration, disordered ones included. Numerically that means the blocked theory at block size m is at an effective coupling at or below the one-shot threshold: beta_eff(m) <~ 0.45 (measured, trackCV) or <= 1/12 (proved, SZZ). With the measured drop 0.198 per doubling (trackSS) the scale is m* = 2^{(beta - 0.45)/0.198}, i.e.
   kappa_MS = ln 2 / 0.198 = 3.50,   one-loop 3 pi^2/11 = 2.69,   allowed 2 x 2.69 = 5.38.   [derived, computed]
   The scale at which the terminal curvature condition can first hold sits INSIDE the allowed window. That is a consistency check of three measured numbers (one-shot threshold, flow floor, Clay slack); it is not a proof. Proving that beta_eff runs, and that Hess V_K <= 1.6 pointwise at scale m*, is WP3a with its terminal estimate replaced by a curvature inequality.
4. The 2D contraction mechanism IS the statement "block-boundary holonomies are Haar-distributed once the block exceeds the correlation length", which in 2D is the (trivial) mass gap. In 4D the same statement at block size ~ xi(beta) is the mass gap itself. So the 2D proof feeds the gap in and gets LSI out; the 4D version would have to feed in the lemma.
5. U(1): Piazza-Shen Remark 1.2: their method needs Ric_G > 0 uniformly and "does not extend to U(1) without further ideas", even in 2D where U(1) is gapped. Exactly trackCV's F6 finding: the per-scale criterion is sufficient only and fails for U(1) at every scale and every beta for the trivial reason Ric = 0. Filter passed, no evidence carried.

---

## 4. Budget: why the integrated / oscillation escape reaches Target W but not Target S [derived, computed]

The pointwise fine condition (F_k) in curvature form fails at every scale where beta_eff(k) >~ 0.45, by the same local configurations as the one-shot bound (Sec. 5 tests this at k = 0). The multiscale criterion allows negative stretches; the price is the integrated negativity. Two ways to pay:

(i) Holley-Stroock on the fine conditionals. One doubling block has 16 fine cells and 96 plaquettes; osc(beta_eff S) over a fiber <= 2 x 96 x beta_eff(k) = 192 beta_eff(k), so K_k <= e^{192 beta_eff(k)}. Over the k* = (beta - 0.45)/0.198 non-convex scales the product has exponent 192 sum_k beta_eff(k) ~ 192 beta^2 / (2 x 0.198) ~ 485 beta^2. Script output (budget()):
   beta 1.0: k* = 2.8, n* = 7, sum beta_eff = 2.4, budget e^462 vs allowed e^5.4
   beta 2.0: k* = 7.8, n* = 227, sum = 10.5, budget e^2008 vs allowed e^10.8
   beta 2.3: k* = 9.3, n* = 650, sum = 14.1, budget e^2705 vs allowed e^12.4
   beta 2.5: k* = 10.4, n* = 1308, sum = 16.6, budget e^3189 vs allowed e^13.5
(ii) The integrated criterion (3.33) with pointwise negativity: the worst point of every fiber (a link with six reversed staples) gives lambdadot_k <= -(12 beta_eff(k) - 1.6) per scale (SZZ's Hessian bound is sharp on such points), so e^{-2 lambda} is at best e^{-c beta^2} with c of order 12/0.4 = 30.

Either way the constant is e^{-c beta^2} against the e^{-5.38 beta} that Target S allows: the exponent is off by a factor of order beta x (90 to 10). Structural reason: the coupling is MARGINAL. beta_eff decreases linearly in the number of doublings, so the per-scale non-convexity (proportional to beta_eff(k)) sums to beta^2. In phi^4 and sine-Gordon the per-scale non-convexity decays as a power of the scale (BB's z_t) and the sum converges; that is why the multiscale method works there and gives polynomial critical constants (BBD). Asymptotic freedom is too slow for a pointwise-per-scale accounting.

The only escape: per-scale fine constants that are O(1) in coarse units at weak coupling. For TYPICAL coarse fields the fine fluctuation measure is Gaussian with C_LSI ~ 1/beta_eff, which is fine; the rare fibers with disordered interiors must be controlled by their PROBABILITY, which pointwise curvature (Bakry-Emery) and oscillation (Holley-Stroock) cannot see. That is the small-field / large-field split of Balaban and Sussman-Alpoge, whose explicit-constant floor is beta ~ 10^3 (trackWP2). So in a multiscale Bakry-Emery assembly the fine side inherits WP2's edge and the terminal side inherits the lemma.

For Target W the budget is irrelevant (any beta-dependence allowed): the fine side is handled by Holley-Stroock at every scale and every beta, and the whole difficulty is (T_K) alone: does the exact effective action at ONE block size m(beta) have Hess V_K <= Ric_B pointwise? A finite-dimensional statement per beta, the same shape as the neutral purity lemma but without the kappa condition. Unproven; it would be the 4D analogue of Piazza-Shen. [conjecture: true with m of order xi(beta); this is the clean statement to hand to anyone who wants to try.]

---

## 5. Computation [computed]

Script: trackMS_multiscale-bakry-emery_v1.0_11-22-2026.py (imports trackCV's exact tensors and trackFG's heatbath; the coarea identity d pi d pi^T = 2I is asserted at every configuration). Raw output: trackMS_run-L2_v1.0_11-22-2026.txt, trackMS_run-L4_v1.0_11-22-2026.txt. CPU: 2^4 7 s (10 configs x 7 betas), 4^4 248 s (2 configs x 6 betas). Columns: lowest eigenvalue, SZZ units, min over configs (mean); fine = K_fine of Sec. 0.1 (optimistic proxy for the fine-given-coarse conditional); BFP = trackCV's one-shot quotient tensor on the same configurations; ricfine = the beta-independent curvature part of K_fine; N_eff and ffrac describe the lowest eigenvector of BFP.

### 2^4 -> 1^4 (192 dims; 144 horizontal; 132 fine-horizontal), 10 configs per beta
| beta_W | BFP min (mean) | fine min (mean) | fine without O'Neill | Ric_fine | frac fine>0 | N_eff (max) | fine fraction (min) |
|---|---|---|---|---|---|---|---|
| 0.3 | +0.392 (+0.484) | +0.390 (+0.480) | -0.481 | 1.186 | 1.00 | 13.5 (26.0) | 0.98 (0.93) |
| 0.5 | -0.367 (-0.139) | -0.190 (-0.083) | -1.051 | 1.198 | 0.20 | 13.3 (21.0) | 0.90 (0.64) |
| 0.7 | -1.192 (-0.748) | -1.163 (-0.694) | -2.060 | 1.192 | 0.00 | 19.1 (32.0) | 0.93 (0.86) |
| 1.0 | -1.845 (-1.499) | -1.765 (-1.390) | -2.631 | 1.182 | 0.00 | 17.6 (31.9) | 0.94 (0.88) |
| 1.5 | -2.950 (-2.331) | -2.865 (-2.180) | -3.698 | 1.180 | 0.00 | 17.3 (28.5) | 0.93 (0.73) |
| 2.0 | -2.392 (-1.692) | -2.140 (-1.357) | -3.002 | 1.195 | 0.00 | 25.7 (35.5) | 0.91 (0.78) |
| 2.5 | -2.208 (-1.602) | -1.896 (-0.997) | -2.780 | 1.181 | 0.00 | 25.0 (42.4) | 0.88 (0.77) |

### 4^4 -> 2^4 (3072 dims; 2304 horizontal; 2112 fine-horizontal), 2 configs per beta
| beta_W | <P> | BFP min (mean) | fine min (mean) | fine without O'Neill | Ric_fine | frac fine>0 | N_eff of 1024 (max) | fine fraction (min) |
|---|---|---|---|---|---|---|---|---|
| 0.5 | 0.129 | -0.222 (-0.214) | -0.193 (-0.192) | -1.075 | 1.255 | 0.00 | 19.0 (20.7) | 0.93 (0.88) |
| 0.7 | 0.175 | -0.907 (-0.893) | -0.860 (-0.850) | -1.744 | 1.255 | 0.00 | 14.6 (19.2) | 0.96 (0.94) |
| 1.0 | 0.232 | -1.925 (-1.877) | -1.887 (-1.837) | -2.770 | 1.257 | 0.00 | 22.1 (27.8) | 0.98 (0.98) |
| 1.5 | 0.371 | -2.954 (-2.903) | -2.792 (-2.786) | -3.672 | 1.261 | 0.00 | 38.7 (56.6) | 0.92 (0.85) |
| 2.0 | 0.525 | -3.547 (-3.493) | -3.197 (-3.104) | -4.075 | 1.262 | 0.00 | 21.9 (25.9) | 0.90 (0.88) |
| 2.5 | 0.634 | -2.605 (-2.368) | -2.437 (-2.174) | -3.313 | 1.271 | 0.00 | 11.2 (12.7) | 0.96 (0.95) |

### Scorecard against Sec. 0.2
- P1: CONFIRMED. On 4^4 the fine-given-coarse proxy is negative on every sampled configuration at every beta_W >= 0.5 (0.7 was the stated threshold; it fails already at 0.5), and it sits within 0.03 to 0.35 of the one-shot value (prediction: within 0.5). Restricting to the fine directions (2112 of 2304) moves the lowest eigenvalue by 1-13 percent. On 2^4 the same, with 2 of 10 configurations marginally positive at 0.5 (fine min -0.19 vs BFP min -0.37).
- P2: CONFIRMED at beta 0.5-1.0 and 2.0-2.5 (N_eff 11-22 links of 1024; fine fraction 0.90-0.98); at beta 1.5 the killer vector spreads to N_eff = 39 (max 57) links, above the predicted 24, still 4-6 percent of the links and still 92 percent fine. Reported as a partial miss on the number, not on the content: the killer direction is local at every coupling.
- Kill test K: FIRED, at every beta_W >= 0.5 on 4^4. Combined with concavity in beta at fixed configuration (K_fine is C(U) + beta Hess S(U) on the fixed subspace H_fine(U), and lambda(0) = Ric_fine > 1.18 on every configuration), the pointwise per-scale Bakry-Emery condition for the finest-scale conditional measure fails for EVERY beta_W >= 0.5 on these boxes, exactly where the one-shot fails. [proved from computed data, same argument as trackCV Sec. 4]
- Alive test A: NOT met at any beta.
- Side result: Ric_fine (1.18-1.27) is BELOW the full quotient Ricci Ric_B (1.31-1.60): the fiber of a decimation is totally geodesic and so less curved than M (Sec. 3.1). Conditioning on coarse fields COSTS curvature; it does not add any. The O'Neill term still carries the whole bonus (fine without O'Neill is 0.9 lower).
- Sampling caveat as in trackCV: negatives kill, positives certify nothing. All kills here are single negative configurations plus concavity, which is valid.

---

## 6. Verdict

**Dead as a new mechanism for the neutral purity lemma; alive as the correct skeleton of the assembly, with the lemma relocated, not removed.**

The decisive obstruction, in three lines:
1. The per-scale condition at a weak-coupling scale is pointwise in the configuration (BBD (3.32), Piazza-Shen Sec. 5). The configurations that break it are LOCAL (a link whose staples point the wrong way; N_eff 11-39 links, fine fraction >= 0.85 at every coupling tested), present in every fiber of every blocking. Blocking cannot shelter them: the fine-given-coarse tensor fails at the same beta_W ~ 0.5 as the one-shot (Sec. 5), and concavity makes the failure permanent in beta.
2. The integrated escape (negative lambdadot allowed; or Holley-Stroock on the fine conditionals) costs exp(sum over scales of the per-scale non-convexity). Because the coupling is marginal (beta_eff drops by ~0.2 per doubling, trackSS), that sum is ~beta^2/0.4, and the LSI constant is e^{-c beta^2} with c of order 30-500, against the e^{-5.38 beta} that a gap in physical units allows (Sec. 4). The method that works for phi^4 and sine-Gordon works there because the per-scale non-convexity decays as a power of the scale; asymptotic freedom is too slow.
3. The one place where the per-scale curvature condition CAN hold uniformly is the terminal scale: Hess V_K <= Ric_B at block size m* where beta_eff(m*) <~ 0.45. The numbers are consistent (kappa_MS = 3.50 inside the allowed 5.38). But proving it is proving that the exact effective action of the blocked links is at weak-ish effective coupling at EVERY coarse configuration, i.e. the lemma in RG clothing (WP3a), and the fine side below m* needs small-field/large-field control (WP2's floor, beta >~ 10^3).

What is genuinely new in this track, and worth keeping:
- The per-scale inequality is now stated precisely (Sec. 3.2, (F_k) and (T_K)), with the 2D proof (Piazza-Shen, Oct 2026) as the worked example and the exact line where 4D breaks it (face plaquettes stay in the marginal with weight beta; after the cellular repair the marginal is Balaban's effective action, not a convolution).
- Target W (volume-uniform LSI at each fixed beta, any constant) is a clean, finite-dimensional-per-beta statement: (T_K) at one block size m(beta). It is weaker than the lemma (no kappa), it would be the 4D Piazza-Shen, and nobody has it. [conjecture: true with m ~ xi(beta)]
- A strong-coupling fact: conditioning on a decimation reduces the curvature floor (Ric_fine ~ 1.2-1.27 vs Ric_B ~ 1.6), so a two-scale argument cannot even improve on trackCV's one-shot strong-coupling extension (beta_W < 0.13 if the floor is proved); the one-shot quotient bound remains the best curvature statement at strong coupling.
- Not tested, and the honest remaining opening inside this family: a per-scale criterion that is NOT pointwise in the configuration (an averaged or entropic curvature condition, in the spirit of Chen-Eldan's entropic independence, which can weight configurations by probability). That is a different idea and needs its own track; nothing in the literature read here does it for a measure on a Lie group with a non-convex potential.

---

## 7. Reading note

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## 8. Files
- This report: trackMS_multiscale-bakry-emery_v1.0_11-22-2026.md
- Script: trackMS_multiscale-bakry-emery_v1.0_11-22-2026.py (run: python3 -W ignore ... L nconf betas)
- Raw output: trackMS_run-L2_v1.0_11-22-2026.txt, trackMS_run-L4_v1.0_11-22-2026.txt
- Literature: the arXiv papers listed in the header (public; text extracts not included)
