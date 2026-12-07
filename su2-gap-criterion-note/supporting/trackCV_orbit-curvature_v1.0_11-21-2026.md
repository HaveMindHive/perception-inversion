# Track CV: curvature of the gauge-orbit space on the lattice (v1.0, 11-21-2026)

One idea: does the Bakry-Emery curvature of the QUOTIENT SU(2)^links / SU(2)^sites (group Ricci + O'Neill term + Hessian of beta S + orbit-volume term) stay positive beyond the Shen-Zhu-Zhu strong-coupling range, for 4D lattice SU(2)?

Tags: [proved] written proof here or standard theorem applied exactly; [known: cite]; [computed] this file's script; [reading] interpretation.

## 0. Pre-registration (written before any number was computed)

Quantities, all on the SZZ normalization (group Ricci of SU(2) = 1 per unit length squared), lowest eigenvalue over the tangent directions named:
- lam_full: Ric + Hess(beta S) on all 12 n^4 link directions (Shen-Zhu-Zhu style).
- lam_Hnaive: same tensor restricted to the horizontal (physical) directions, no quotient terms.
- lam_B: Ric of the quotient (O'Neill, exact on the generic stratum) + Hess(beta S), horizontal directions.
- lam_BFP: lam_B plus the orbit-volume term -(1/2) Hess log det(D^T D) (exact pushed-forward density).

Predictions / tests (fixed now):
- K1 (kill, as given): ensemble MIN of lam_BFP (and lam_B) <= 0 at beta_W = 0.1, just above the SZZ range -> dead.
- K2 (kill, sharper, added before computing): if the beta where the ensemble-min lam_B (or lam_BFP) crosses zero is not above the crossing of lam_full, the quotient adds nothing to what group curvature already gives -> dead as a mechanism beyond SZZ.
- P (promising): ensemble-min lam_BFP > 0 up to beta_W ~ 0.3-1.
- F6 control: for U(1) the O'Neill term and the orbit-volume term vanish identically, so the quotient tensor is beta Hess S on co-closed directions only, with no curvature floor.
- My prior (stated, not a result): the O'Neill term is O(1) and positive, but beta Hess S has negative directions of size ~ beta x O(10) at disordered configurations, so I expect all four crossings to sit within a factor ~2 of each other, i.e. K2 likely fires. The orbit-volume term has unknown sign.
- Sampling caveat (fixed now): Bakry-Emery needs the bound at EVERY configuration. A sampled minimum can only kill (one negative point kills a uniform bound); a positive sampled minimum certifies nothing.

(Sections 1-4 written after the run.)

## 1. Shen-Zhu-Zhu, read from the paper body (arXiv 2204.12737, pdftotext)

[known: https://arxiv.org/abs/2204.12737, eqs. (1.1)-(1.3), (2.3), (4.2), (4.7)-(4.8), Thm 1.4, Cor 1.6]
- Measure: dmu = Z^-1 exp(S(Q)) prod dHaar, S(Q) = N beta_SZZ Re sum_{p in P+} Tr Q_p, each unoriented plaquette once (same plaquette set as ours).
- Metric on su(N): <X,Y> = -Tr(XY). Then Ric_SU(N) = (N/2) g, so Ric = 1 for SU(2). They bound |Hess S(v,v)| <= 8(d-1) N |beta_SZZ| |v|^2 (4.2), and Bakry-Emery holds with K_S = N/2 - 8N|beta_SZZ|(d-1) > 0, i.e. |beta_SZZ| < 1/(16(d-1)) for SU(N), every N, every volume.
- Conversion: our weight exp(-beta_W sum(1 - (1/2) Re tr U_p)) = const x exp((beta_W/2) sum Re tr U_p), theirs exp(2 beta_SZZ sum Re tr U_p) for N = 2. So beta_W = 4 beta_SZZ and, in d = 4, **beta_W < 4/48 = 1/12 = 0.0833**. trackHX's "beta_W < ~0.08" is CONFIRMED. In our units their constant is K_S = 1 - 12 beta_W.
- What it gives: log-Sobolev and Poincare with constant K_S for the Langevin dynamics on SU(N)^links (Thm 1.4), uniqueness of the infinite-volume limit, and exponential decay of covariances of local functions (Cor 1.6 "mass gap", rate depends on K_S, N, d). It uses only the group curvature upstairs; gauge directions are not quotiented.

## 2. The quotient, stated precisely

Setup (exact). M = SU(2)^{links} with the product bi-invariant metric (SZZ normalization: Ric_M = 1 x g). Gauge group G = SU(2)^{sites} acts by U_{x,mu} -> g_x U_{x,mu} g_{x+mu}^-1, isometrically. Tangent coordinates: delta U_e = x_e U_e, x_e in su(2). Gauge tangent map D: omega -> (omega_x - Ad(U_e) omega_{x+mu})_e; vertical space V = im D; horizontal H = (im D)^perp = ker D^T. FP-like operator M_FP = D^T D (3 n^4 square).

- [proved, standard] On the principal stratum (stabilizer = the center {+-1}, i.e. ker D = 0; checked numerically: min eig of D^T D >= 0.18 on every sampled config) pi: M -> M/G is a Riemannian submersion onto an open dense set of the quotient. The pushforward of exp(-beta S) dvol_M is exp(-beta S) vol(G.U) dvol_B with vol(G.U) = const x det(D^T D)^{1/2}. So the base potential is V_B = beta S - (1/2) log det(D^T D). This is exact, not an approximation (the "Faddeev-Popov" factor is literally the orbit volume).
- [proved, standard] O'Neill: for orthonormal horizontal X, Y, K_B(X,Y) = K_M(X,Y) + 3 |A_X Y|^2, A_X Y = (1/2) V[X,Y]. Summing over a horizontal orthonormal basis gives the EXACT Ricci of the base:
  Ric_B(X,X) = Ric_M(X,X) - sum_{j in V-basis} K_M(X,U_j) + 3 sum_{i in H-basis} |A_X e_i|^2.
  Correction to the brief: "Ric_B = Ric + (3/4) sum |A_X e_i|^2" drops the middle term (vertical sectional curvatures removed from the trace). With A_X Y = (1/2)V[X,Y], 3|A_X Y|^2 = (3/4)|V[X,Y]|^2, so the brief's (3/4) is right if A means the vertical bracket itself.
- [proved, here] For a gauge (Killing) field W_omega, <A_X Y, W_omega> = -<nabla_X W_omega, Y> = -omega . E^T(x cross y), with E omega = (omega_x + Ad(U_e) omega_{x+mu})_e (note the PLUS sign: D with the sign flipped). Hence |A_X Y|^2 = b^T (D^T D)^{-1} b, b = E^T (x cross y). Checked against an independent finite-difference horizontal extension to 1e-7.
- Bakry-Emery tensor of the quotient, in horizontal coordinates (exact on the principal stratum): K_B = Ric_B + Hess_M(beta S)|_H - (1/2) Hess_M(log det D^T D)|_H (Hessians of gauge-invariant functions on B equal the upstairs Hessians restricted to H, exact).
- Hess S [proved, here]: along the geodesic exp(t x_e) U_e, per plaquette with U_p = (u0, u), d^2/dt^2 (1 - u0) = u0 |sum Y_i|^2 + 2 sum_{i<j} u.(Y_i x Y_j), Y_i the four link directions transported to the plaquette base. Exact.
- Approximations: none in the tensors. The only approximations are (i) sampling (finite ensembles), (ii) odd-L heatbath (3^4) uses the even/odd checkerboard which is slightly inexact on odd L (sampling bias only).
- [known, not re-read; via trackHX] Lott 2003: Bakry-Emery Ricci does not decrease under a Riemannian submersion with the pushforward measure. Consistency check [computed]: the correction matrix (-vertical + O'Neill - (1/2) Hess log det) restricted to H had lowest eigenvalue >= +0.47 (SZZ units) on every config tested on 2^4 (beta 0.1 to 16, 20 configs). Our numbers obey it.

## 3. Computation [computed]

Script: trackCV_orbit-curvature_v1.0_11-21-2026.py (dense, analytic Hessians; each beta re-runs finite-difference self-checks of Hess S, Hess log det, the A tensor, and the O'Neill basis sum; all agree to 1e-5 or better, log det limited by finite differences). Heatbath from trackFG, cold start, 100 sweeps, then configs every 10 sweeps. CPU: 2^4 45 s (20 configs x 19 betas), 3^4 50 s (5 x 5), 4^4 ~8 min (3 x 7). Total under 12 min.

Columns: lowest eigenvalue, SZZ normalization (SZZ's own K_S would be 1 - 12 beta_W). "min" = over sampled configs, "(mean)".
- full = Ric + Hess(beta S), all 12n^4 directions (SZZ quantity, pointwise).
- H = same, restricted to horizontal directions.
- B = quotient Ric (O'Neill) + Hess(beta S) on H.
- BFP = B + orbit-volume term (the exact quotient Bakry-Emery tensor).
- RicB = quotient Ricci alone (beta-independent geometry). Ric_M = 1 for comparison.

### 2^4 (192 dims, 144 horizontal), 20 configs per beta
| beta_W | full min (mean) | H min | B min (mean) | BFP min (mean) | frac BFP>0 | RicB min |
|---|---|---|---|---|---|---|
| 0.05 | +0.775 (+0.798) | +0.777 | +1.222 (+1.264) | +1.349 (+1.383) | 1.00 | 1.315 |
| 0.10 | +0.556 (+0.598) | +0.559 | +1.100 (+1.141) | +1.151 (+1.206) | 1.00 | 1.317 |
| 0.15 | +0.348 (+0.404) | +0.362 | +0.942 (+0.985) | +0.962 (+1.024) | 1.00 | 1.314 |
| 0.20 | +0.131 (+0.206) | +0.149 | +0.727 (+0.801) | +0.757 (+0.828) | 1.00 | 1.314 |
| 0.25 | -0.071 (+0.035) | -0.056 | +0.552 (+0.643) | +0.562 (+0.663) | 1.00 | 1.311 |
| 0.30 | -0.289 (-0.139) | -0.274 | +0.344 (+0.486) | +0.344 (+0.501) | 1.00 | 1.314 |
| 0.35 | -0.473 (-0.322) | -0.448 | +0.166 (+0.315) | +0.173 (+0.326) | 1.00 | 1.318 |
| 0.40 | -0.622 (-0.525) | -0.592 | -0.012 (+0.113) | +0.024 (+0.123) | 1.00 | 1.313 |
| 0.45 | -0.877 (-0.665) | -0.842 | -0.213 (-0.026) | -0.207 (-0.012) | 0.45 | 1.314 |
| 0.50 | -0.996 (-0.823) | -0.952 | -0.397 (-0.174) | -0.368 (-0.166) | 0.05 | 1.314 |
| 0.70 | -1.657 (-1.479) | -1.589 | -1.003 (-0.804) | -0.993 (-0.795) | 0.00 | 1.315 |
| 1.00 | -2.636 (-2.191) | -2.565 | -1.978 (-1.468) | -1.965 (-1.459) | 0.00 | 1.315 |
| 1.50 | -4.295 (-3.243) | -4.189 | -3.598 (-2.366) | -3.587 (-2.353) | 0.00 | 1.313 |
| 2.00 | -4.981 (-3.756) | -4.280 | -3.623 (-2.372) | -3.619 (-2.348) | 0.00 | 1.312 |
| 4.00 | -5.424 (-4.256) | -2.936 | -2.477 (-1.496) | -2.362 (-1.445) | 0.00 | 1.297 |
| 8.00 | -7.026 (-5.542) | -3.183 | -2.719 (-1.406) | -2.602 (-1.370) | 0.00 | 1.263 |
| 16.0 | -8.774 (-7.727) | -3.191 | -2.495 (-1.455) | -2.436 (-1.379) | 0.00 | 1.245 |
(0.6, 3.0 rows in trackCV_run-L2_v1.0_11-21-2026.txt.)

### 3^4 (972 dims), 5 configs per beta (odd-L sampling caveat)
| beta_W | full min (mean) | B min | BFP min (mean) | frac BFP>0 | RicB min |
|---|---|---|---|---|---|
| 0.10 | +0.577 (+0.588) | +1.222 | +1.217 (+1.224) | 1.00 | 1.557 |
| 0.30 | -0.333 (-0.245) | +0.322 | +0.314 (+0.402) | 1.00 | 1.556 |
| 0.40 | -0.667 (-0.565) | +0.008 | +0.004 (+0.098) | 1.00 | 1.557 |
| 0.50 | -1.015 (-0.927) | -0.364 | -0.370 (-0.265) | 0.00 | 1.557 |
| 2.00 | -5.132 (-4.786) | -4.205 | -4.207 (-3.819) | 0.00 | 1.559 |

### 4^4 (3072 dims, 2304 horizontal), 3 configs per beta
| beta_W | full min (mean) | H min | B min | BFP min (mean) | frac BFP>0 | RicB min | O'Neill min | vert. sect. max | orbit-vol min |
|---|---|---|---|---|---|---|---|---|---|
| 0.10 | +0.586 (+0.589) | +0.594 | +1.227 | +1.222 (+1.225) | 1.00 | 1.601 | 0.853 | 0.252 | -0.014 |
| 0.20 | +0.167 (+0.175) | +0.179 | +0.817 | +0.810 (+0.817) | 1.00 | 1.600 | 0.852 | 0.252 | -0.012 |
| 0.30 | -0.201 (-0.190) | -0.189 | +0.444 | +0.439 (+0.458) | 1.00 | 1.602 | 0.853 | 0.252 | -0.012 |
| 0.40 | -0.563 (-0.551) | -0.531 | +0.104 | +0.099 (+0.104) | 1.00 | 1.600 | 0.852 | 0.252 | -0.013 |
| 0.50 | -0.947 (-0.900) | -0.915 | -0.279 | -0.285 (-0.242) | 0.00 | 1.601 | 0.853 | 0.252 | -0.012 |
| 1.00 | -2.556 (-2.468) | -2.507 | -1.871 | -1.877 (-1.770) | 0.00 | 1.601 | 0.853 | 0.252 | -0.013 |
| 2.00 | -4.492 (-4.397) | -4.224 | -3.591 | -3.594 (-3.510) | 0.00 | 1.604 | 0.856 | 0.252 | -0.016 |

Zero crossings (linear interpolation of the sampled MIN):
| box | full (SZZ-type, sampled) | BFP (quotient, sampled) | ratio |
|---|---|---|---|
| 2^4 | 0.232 | 0.405 | 1.75 |
| 3^4 | 0.227 (coarse grid 0.1, 0.3) | 0.401 | 1.77 |
| 4^4 | 0.245 | 0.426 | 1.74 |
SZZ's proven all-configuration threshold for "full" is 0.0833; the sampled crossing 0.23-0.25 is higher because their Hessian bound 12 beta_W is worst-case, the typical slope is about 4.2.

Quotient Ricci floor vs box size (min over all sampled configs and betas): 1.31 (2^4), 1.56 (3^4), 1.60 (4^4), Ric_M = 1. It SATURATES; it does not grow like n^2.

### U(1) control (2^4, Metropolis, 10 configs per beta) [computed]
For U(1): Ric of the circle = 0, all brackets vanish (A = 0), the vertical sectional term is 0, and D is the constant incidence matrix so the orbit volume is constant: every quotient term is exactly 0 [proved, trivial]. The quotient Bakry-Emery tensor is just beta Hess S on co-closed directions. Lowest eigenvalue (min over configs): beta 0.05: -0.42; 0.1: -0.82; 0.2: -1.70; 0.5: -3.61; 1.0: -6.61; beta >= 1.5: 0.000 (the constant harmonic "toron" directions are exactly flat; nothing lifts them). F6 is satisfied, but trivially: U(1) has no curvature floor at all, so this criterion also fails for U(1) at strong coupling, where U(1) IS gapped [known: Osterwalder-Seiler 1978, not re-read]. The criterion is sufficient only; the F6 pass does not discriminate.

## 4. Verdict against the pre-registration

- K1 (quotient min <= 0 at beta 0.1): NOT fired. BFP min at 0.1 = +1.15 (2^4), +1.22 (4^4). (Weak test: "full" is also positive there.)
- K2 (quotient crossing not above full crossing): NOT fired. The quotient raises the crossing from ~0.24 to ~0.41 on all three boxes, a factor ~1.7. My prior ("K2 likely fires") was wrong.
- P (BFP > 0 on typical configs up to beta 0.3-1): met at the bottom of the range only. Fraction of sampled configs with BFP > 0 is 1.00 up to 0.40 on every box, then 0.45 / 0.05 (2^4 at 0.45 / 0.50) and 0.00 (3^4, 4^4 at 0.50). Nothing positive at 0.5 or above.
- What the bonus is [computed]: a beta-independent shift of the intercept. Ric_B - Ric_M ~ +0.6 (SZZ units) on 4^4 at every beta and every config (O'Neill +0.85, minus the vertical sectional term 0.25; orbit-volume term ~ -0.01). Slopes in beta are unchanged (~4.1 vs 4.2 per unit beta on 4^4). So the quotient multiplies the Bakry-Emery threshold by ~1.6, nothing more.
- Uniformity in beta: DEAD [proved from computed data]. For a fixed configuration U the quotient tensor is C(U) + beta Hess S(U), affine in beta, so its lowest eigenvalue is concave in beta. Every sampled config has lambda(0) = Ric_B + orbit term > 1.2 > 0. One config with lambda(beta0) < 0 therefore has lambda(beta) < 0 for EVERY beta >= beta0. Sampled configs with BFP < 0 exist at beta0 = 0.45 (2^4), 0.50 (3^4, 4^4). So on these boxes no uniform-in-configuration Bakry-Emery bound for the exact quotient measure exists at any beta_W >= 0.45-0.50, and this cannot be repaired at larger beta. (Floating-point margin: eigenvalue errors ~1e-12 against gaps of 0.2-0.4.)
- The trackHX conjecture that the O'Neill bonus grows like 1/lambda_FP ~ n^2 and lifts the toron valley: not supported. The Ricci floor saturates at ~1.6 between n = 3 and 4, and at weak coupling on 2^4 (beta 4-16) the horizontal minimum sits at -1.4 (mean) / -2.5 (min) with the bonus of only +0.3-0.6. (The toron-direction split check was not run.)
- Lott consistency: the full quotient correction (-vertical + O'Neill - (1/2) Hess log det) was >= +0.47 as a matrix on every tested 2^4 config, as Lott's monotonicity requires.

**Verdict: clean kill of candidate A as the uniform mechanism for the neutral purity lemma.** The orbit-space curvature is real, positive, non-abelian (zero for U(1)), and finite on lattice boxes, exactly as trackHX said. But it is a CONSTANT about +60% on the group curvature, while the negative part of Hess(beta S) grows linearly in beta. It extends the Bakry-Emery window from beta_W ~ 0.24 to ~ 0.41 on typical configurations, and the concavity argument shows that no pointwise Bakry-Emery bound on the quotient exists above ~0.5 on these boxes.

What survives [reading]: a strong-coupling improvement of Shen-Zhu-Zhu. If the floor Ric_B >= 1.6 (SZZ units) could be PROVED for every configuration (sampled, not certified), the SZZ argument would run with K = 1.6 - 12 beta_W, i.e. beta_W < 0.13 instead of 0.083. That moves the rigorous strong end up by a factor ~1.6 by a non-polymer method, still below the polymer ceiling estimate 0.2-0.35 and far below the confined window (~2). Not a route to F5.

## 5. Limits and escape hatches not tested
- Sampling cannot certify any positive bound. All kills above use single negative configurations plus concavity, which IS valid.
- Small boxes only (2^4, 3^4, 4^4); 3^4 sampling slightly biased (odd-L checkerboard).
- Only the pointwise Bakry-Emery criterion with the natural (bi-invariant) metric was tested. Untested: a different metric on the quotient (conformal or Gribov-region weighted); multiscale / renormalized Bakry-Emery (the Polchinski-flow approach of Bauerschmidt-Bodineau [known, not re-read], where curvature is checked scale by scale on effective measures); integrated (averaged) curvature criteria. Any of these is a different idea and needs its own track.

## Files
- trackCV_orbit-curvature_v1.0_11-21-2026.py (run: python3 -W ignore ... L nconf betas)
- trackCV_run-L2_v1.0_11-21-2026.txt, trackCV_run-L3_v1.0_11-21-2026.txt, trackCV_run-L4_v1.0_11-21-2026.txt (raw output, including per-beta self-checks)
