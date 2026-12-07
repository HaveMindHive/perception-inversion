# Track HO: the hidden observer as the gauge frame. Can a remnant global symmetry of a fixed gauge supply Layer A? (v1.0, 11-21-2026)

Question: 4D lattice SU(2) with the Wilson action. Layer A (trackLA Sec. 6) is the neutral purity lemma; trackLA Sec. 4 found that the O(n) Ward-identity engine (SHARP Thm 3.1, DECAY Prop 2.2) has no gauge analogue because pure YM has no continuous global internal symmetry. The idea tested here: gauge fixing leaves a REMNANT continuous symmetry (per-slice Coulomb gauge leaves g(t), one SU(2) per time slice, acting on time links as U_0(x,t) -> g(t) U_0(x,t) g(t+1)^dag), which is continuous, non-abelian and global in space. Is that the missing input?

Motivation: the route is named after an interpretive idea of the author (moved to `READING-NOTES_v1.0_11-22-2026.md`). Mathematically the question is only the one stated above; lines tagged [reading] are interpretation, not mathematics.

Tags: [proved] complete argument here, checkable line by line; [derived] algebra from stated inputs; [known: cite] literature, with the source; [reading] interpretive remark or judgement, not part of the mathematics; [conjecture]; [dead] route closed, with the reason.

Sources read: trackLA, trackOM, the main note; SHARP `preliminary.tex` Sec. 3.1 (eqs. 3.1.1-3.1.5, the stiffness form and the Ward identity with contact and bracket terms); DECAY `rotation.tex` Sec. 2 (Lemma 2.1 gradient invariance, Prop. 2.2, the noncommuting gauge identity W(dF) = W(B), B_e = (1/2)[F_x, F_y] + O(F^3)); web: Greensite-Olejnik-Zwanziger hep-lat/0401003, Caudy-Greensite arXiv:0712.0999 (abstracts and summaries, not the PDFs).

---

## 0. Verdict in plain terms

[dead] The remnant symmetry cannot supply Layer A. The decisive point is a two-line identity (Theorem HO-1): in any gauge that fixes only the spatial links (Coulomb gauge slice by slice, every maximal-tree gauge), the time links keep their Haar measure and nothing but the gauge-invariant action depends on them, so EVERY twist of the time links, the remnant g(t), its local version g(x,t), and any multiplication U_0 -> a U_0 b whatsoever, is a change of variables. The twisted partition function equals the untwisted one exactly. The "stiffness" (the second derivative of log Z under the twist, SHARP eq. 3.1.1) is identically zero in every direction, not just on gradients. The O(n) engine needs the opposite: a FREE direction (site rotations) whose Lie bracket lands in a NON-FREE direction (bond twists), so that gradient invariance plus the bracket forces the non-free stiffness down. In the gauge theory the bracket of two gauge transformations is a gauge transformation: free lands in free, and DECAY's identity W(dF) = W((1/2)[F_x,F_y]) reads 1 = 1.

So the answer to Q2 is "0 = 0", but for a sharper reason than Elitzur: it is not that the remnant acts trivially on gauge-invariant observables (it does), it is that the whole gauge-fixed partition function has no response to it at all, in any profile, because the remnant inherits the freeness of the gauge group it came from. Gauge fixing moves the hidden observer; it never gives it a cost.

What survives: (i) the remnant symmetries exist exactly as described, with positive measures (Sec. 1); (ii) mixing of a positive gauge-fixed measure would indeed imply mixing of gauge-invariant observables and hence small Delta4 (Sec. 3), but there is no engine to produce that mixing; (iii) the hidden-observer chain gauge group -> remnant -> global -> center is real and ends exactly at trackLA's charged/neutral split (Sec. 5). No missing lemma is left on this route; the route has no lemma to be missing.

---

## 1. Q1: which gauges leave a continuous remnant, with what measure

Setting: finite torus, links U_mu(x) in SU(2), gauge group G = SU(2)^{sites} acting by U_mu(x) -> g(x) U_mu(x) g(x+mu)^dag, Wilson action S gauge invariant, Haar measure dU on each link. A gauge fixing is a set F of "fixed" links carrying a weight w(U_F) >= 0 (delta function times Faddeev-Popov factor, indicator of the fundamental modular region, |Delta_FP| in the first Gribov region, a stochastic weight: anything that integrates to a constant over each orbit), with all links outside F keeping plain Haar measure. Gauge-fixed measure mu_F = prod_{l not in F} dU_l prod_{l in F} dU_l w(U_F) e^{-S(U)}.

| Gauge | Fixed set F | Remnant (continuous part) | Measure positive? | RP in time |
|---|---|---|---|---|
| Maximal tree (spanning tree T of the site graph; Creutz 1977, Balaban's axial gauges, the gauge used in rigorous finite-temperature work) | T, with U_l = 1 on T | global SU(2): constant g, acting by conjugation on every non-tree link | yes, exactly, no FP factor: setting the tree links to 1 is a bijection of each orbit onto one point [known: Creutz, PRD 15 (1977) 1128] | for the gauge-invariant algebra, inherited from the unfixed theory [known: Osterwalder-Seiler 1978]; for gauge-variant functions only if T is reflection covariant |
| Temporal (U_0(x,t) = 1 for t = 0..N_t-2; the Polyakov link stays) | those time links | time-INDEPENDENT spatial gauge group SU(2)^{L^3}: still local, not global; this is the Gauss law of the transfer matrix [known: Luscher, CMP 54 (1977) 283] | yes | yes: this is the positive transfer-matrix gauge |
| Temporal + spatial tree on one slice | as above plus a spatial tree at t = 0 | global SU(2) | yes (it is a maximal tree) | GI algebra yes |
| Coulomb, slice by slice (minimal: absolute minimum of sum_{x,i} (1 - (1/2) tr U_i(x,t)) on each slice, or any copy-selection rule that is a function of the slice) | all spatial links | SU(2)^{N_t}: g(t), U_0(x,t) -> g(t) U_0(x,t) g(t+1)^dag | yes, with the fundamental-modular-region rule (absolute minimum, unique on an orbit of full measure) or any per-orbit-normalized weight [known: Zwanziger, Nucl. Phys. B 412 (1994) 657; Dell'Antonio-Zwanziger 1991]; the BRST-signed sum over copies is NOT positive and in fact vanishes [known: Neuberger, PLB 183 (1987) 337] | the per-slice condition is covariant under site and link reflections in time, so mu_F is reflection symmetric; RP of the GI algebra inherited; positivity of the Coulomb-gauge transfer matrix is the Christ-Lee Hamiltonian, formal modulo Gribov |
| Landau (4D minimal) | all links | global SU(2), constant g, conjugating every link | yes with the FMR rule | GI algebra yes |

[derived] Remnant group in general: the stabilizer of the gauge-fixing weight inside G. For the tree gauges it is the global SU(2); for per-slice Coulomb it is one SU(2) per slice because the slice functional sum_i Re tr U_i is invariant under a space-constant rotation; for Landau it is one SU(2). In every case the remnant is a SUBGROUP OF THE GAUGE GROUP. That is the whole story, Sec. 2.

Note on the Coulomb remnant: g(t) depends on t, so on the 1D chain of time slices the remnant is itself a 1D GAUGE symmetry (one group element per slice), not a global one. A "twist in t" of the remnant is in the remnant: free by definition. The spatially constant, time-constant g is the global part.

---

## 2. Q2: the Ward identity of the remnant, twisted locally

### 2a. Every twist of the unfixed links is free

**Theorem HO-1 [proved].** Let F be any set of links and w(U_F) >= 0 any weight depending on the links in F only. For any assignment of group elements (a_l, b_l) to the links l not in F, define the twisted configuration (TU)_l = a_l U_l b_l for l not in F and (TU)_l = U_l for l in F, and the twisted partition function
  Z_F[T] := Int prod_l dU_l w(U_F) exp(-S(TU)).
Then Z_F[T] = Z_F := Z_F[identity].

Proof. Substitute V_l = a_l U_l b_l for l not in F. Haar measure on SU(2) is invariant under left and right multiplication, so dU_l = dV_l; the links in F and the weight w are untouched; the integrand becomes w(V_F) e^{-S(V)}. QED.

Corollaries [derived].
1. Coulomb gauge: F = spatial links, the complement = ALL time links. The remnant g(t) is the case a_l = g(t), b_l = g(t+1)^dag. Its local twist g(x,t) (a_l = g(x,t), b_l = g(x,t+1)^dag), the "combined space-time profile" of the question, and any arbitrary time-link multiplication are all covered. Z is unchanged by every one of them.
2. Hence every derivative of eps -> log Z_F[T(eps)] vanishes. First order: <delta S> = 0 (the Schwinger-Dyson equation for the time links). Second order: <delta^2 S> = Var(delta S). In SHARP's notation (eq. 3.1.1) the stiffness form is H(A,A) = E[direct quadratic cost] - Var(current X(A)); here H(A,A) = 0 for EVERY direction A tangent to the time links. In O(4) this vanishing holds only on gradients df (DECAY Lemma 2.1); non-gradient bond twists h have H(h,h) = R(h,h) not identically zero, and that R is the stiffness the engine drives down. Here there is no non-gradient direction left: the time links at fixed x form a 1D chain whose "bond twists modulo gradients" are the Polyakov-loop changes P(x) -> P(x) e^{a(x)}, and even those are free by HO-1 (they are time-link multiplications).
3. Maximal tree gauge: F = T, complement = all non-tree links, each with Haar measure. The global remnant g and any local profile g(x) acting on non-tree links (a_l = g(x), b_l = g(y)^dag) are free. Same for the Landau-type question "twist the global remnant locally": in a tree gauge the answer is W = 1 identically.

**Theorem HO-2 [proved].** In any gauge fixing, a twist by a full gauge transformation g (all links, including the fixed ones) is free pointwise: S(U^g) = S(U), so Z_F[g on all links] = Z_F trivially. Consequently, in a gauge with a Haar-free complement, twisting the FIXED links alone by a gauge transformation is also free: S(U_{F^c}, U_F^g) = S((U_{F^c})^{g^{-1}}, U_F) by gauge invariance, and the right side is a twist of the unfixed links, free by HO-1.

So in Coulomb and tree gauges, the restriction of a gauge transformation to ANY subset of links costs nothing. The only twists with a cost are non-gauge deformations of the fixed links (U_i -> U_i e^{A_i} with A not of the form g(x) (.) g(x+i)^dag). Those are not twists of any symmetry; they are displacements of the gauge-fixing weight w, and their cost is a property of w (of the gauge chosen), not of the theory: gauge-invariant expectations are the same for every admissible w. No Ward identity relates them to anything.

### 2b. Why the non-abelian bracket gives no gain

DECAY, Prop. 2.2: spins are SITE variables; a site rotation with profile F (a Lie-algebra-valued function on sites) is a change of variables (free); it induces the BOND twist dF; for non-commuting F = f a, G = g b the composition gives W(dF) = W(B) with B_e = (1/2)[F_x, F_y] + O(F^3) (eq. rotation-nonabelian-gauge), and B is a bond twist that is NOT a gradient. Its response R(B,B) is the stiffness; summing Fourier modes with weights |p|^{-3/2}, the commutator coefficients add to lambda_N >= (1/2) sum_{r<=N} 1/r while the gradient cost of the family is C(1 + log N), so R(h,h) <= C/log N (DECAY Lemma 3.2). SHARP eq. 3.1.5 is the same structure as an identity: E[X(d eta)^* X(F)] = contact(d eta, F) + E X(F x (eta_y + eta_x)); the bracket term is what lower-bounds the current variance (Var J(A) >= (log L)/pi - ..., SHARP 3.7.9) and so upper-bounds the stiffness.

The engine therefore needs three things: (i) a free direction (site rotations); (ii) a non-free direction (bond twists) in which stiffness lives; (iii) a bracket mapping two free directions into a non-free one.

Gauge theory in a fixed gauge [derived]:
- (i) free directions: gauge transformations g(x) (HO-2) and link multiplications on unfixed links (HO-1).
- (ii) non-free directions: non-gauge deformations of the FIXED links only. Their "stiffness" is the response of w, not of e^{-S}; gauge-invariant physics does not see it.
- (iii) the bracket of two gauge transformations is a gauge transformation: [F, G](x) = [F(x), G(x)]. Free lands in free. The DECAY identity W(dF) = W(B) becomes 1 = 1.

In the un-fixed theory the same holds with F empty (Elitzur: every local gauge rotation is free, the Ward identity is 0 = 0, trackLA Sec. 4). Gauge fixing changes nothing in this count: it converts some free Haar directions (the fixed links) into a weight w whose displacement cost is unphysical, and leaves the remnant and all unfixed links exactly as free as before. **The remnant is not a new symmetry; it is the part of the old one that the gauge condition did not reach, and it carries the old one's freeness with it.**

### 2c. Does "mixing of the gauge-fixed measure" imply small Delta4? (second half of Q2)

[derived] Yes, if the gauge-fixed measure is a positive probability measure with the correct gauge-invariant marginals (FMR Coulomb gauge, any tree gauge): gauge-invariant local observables (plaquettes) are local functions of the links, so exponential decay of all local covariances of mu_F gives decay of plaquette covariances, and the energy identity Delta4(n) = 6 (2n)^4 Int_0^beta [<P>_{n^4} - <P>_{(2n)^4}] dbeta' (trackOM 5a) then bounds Delta4 the way SHARP 3.12.3 does. Two caveats, both moot since there is no engine: (a) in Coulomb gauge a "local" function of the gauge-fixed links is a NONLOCAL function of the gauge-invariant data (the slice minimization is global on the slice), so mixing of mu_F is strictly stronger than mixing of the theory and is gauge dependent; (b) the Coulomb-gauge time-link correlator G(R) = <(1/2) tr U_0(x,t) U_0^dag(x+R,t)> ~ e^{-V_coul(R)} does decay (Coulomb confinement, V_coul >= V_phys [known: Zwanziger, PRL 90 (2003) 102001]) but that decay is a dynamical fact about the Coulomb dressing, not a consequence of the remnant Ward identity, which is empty (2a).

---

## 3. Q3: where it breaks, in order of decisiveness

1. **Decisive [proved, HO-1/HO-2]:** the remnant, locally twisted or not, in any profile, on time links or on any subset of links as a gauge transformation, has zero cost; the stiffness form vanishes identically; there is no non-free direction for the bracket to reach. This holds for every gauge-fixing weight w (delta-function with FP determinant, FMR indicator, |Delta_FP|, stochastic), so Gribov copies, the FP sign and the horizon play no role in the verdict.

2. **Gauss law / physical emptiness [known: cite].** Physical states are P_G-invariant, and the remnant is a subgroup of G, so it acts trivially on the physical Hilbert space; its order parameter Q = <(1/2) tr U~_0 U~_0^dag> lives on gauge-variant time links. Greensite-Olejnik-Zwanziger [hep-lat/0401003] found the Coulomb remnant UNBROKEN in both the confined and the deconfined phase of pure SU(2) (Coulomb potential confining above T_c), so the remnant order parameter does not even track deconfinement, let alone the neutral purity pi_0. Caudy-Greensite [arXiv:0712.0999] showed in SU(2)-Higgs that where the remnant breaks depends on which global subgroup (Coulomb vs Landau) is chosen, and parts of both lines lie away from any thermodynamic transition: remnant breaking is a statement about the gauge, not the theory.

3. **1D nature of g(t) [derived].** A twist of the remnant in t is in the remnant (it is a 1D gauge symmetry on the chain of slices): free by definition, no harmonic sum. A 1D reciprocal-square sum sum_k k^{-2} converges anyway; no log N.

4. **The engine's output is two-dimensional even for a true global symmetry [derived].** SHARP Thm 3.1 proves stiffness collapse and mixing at EVERY beta; this is only possible because 2D O(n) never orders (Mermin-Wagner), and the (log L)/pi gain is exactly the 2D reciprocal-square frequency sum sum_{|k|<=N} |k|^{-2} ~ log N. In 4D that sum is ~ N^2, UV dominated, and a 4D O(n) model orders at large beta, so no all-beta stiffness-collapse theorem can exist for a continuous global symmetry in 4D. The all-beta gap of 4D YM, if it comes from a symmetry-like mechanism, must come from the coupling growing in the infrared (asymptotic freedom, the RG), not from a Ward identity of a global symmetry. trackLA's "the dimension count matches" (one loop ~ Int d^4k/k^4) is about the beta function, not about this sum; the sum that drives the engine does not match.

5. **Non-locality, Gribov copies, RP [known/derived].** Coulomb gauge is nonlocal within a slice (Sec. 2c); the FMR makes the measure positive at the price of a global minimization per slice; Singer's obstruction and Gribov copies mean no smooth global section exists but a measurable one does on the lattice. Per-slice Coulomb is covariant under time reflections, so RP of the gauge-invariant algebra survives. None of this matters: it would matter only if 1 were not already decisive.

**Missing lemma if alive:** none. Nothing on this route is alive. For the record, what an engine would need [derived]: a continuous one-parameter family of transformations of the link variables that (a) preserves the total mass of the Wilson measure (so its first-order Ward identity is exact), (b) is NOT a Haar change of variables on any subset of links and NOT a gauge transformation (so its second-order response is a genuine stiffness), and (c) has non-commuting generators whose bracket stays inside the family. In pure lattice YM the transformations known to satisfy (a) are gauge transformations and link multiplications, both excluded by (b), and lattice isometries, which are discrete. Adding matter (a Higgs field) would supply (a)-(c) and also change the theory.

---

## 4. The literature, honestly placed

- Remnant symmetry in Coulomb gauge, order parameter Q, Coulomb energy: Greensite, Olejnik, Zwanziger, PRD 69 (2004) 074506, hep-lat/0401003 [checked: abstract, 11-21-2026]. Result: unbroken remnant implies a confining Coulomb potential, which is necessary but not sufficient for confinement; the Coulomb potential is confining even in the deconfined phase of pure YM; a remnant-breaking line in SU(2)-Higgs where Fradkin-Shenker have no thermodynamic transition.
- Ambiguity of remnant breaking: Caudy, Greensite, PRD 78 (2008) 025018, arXiv:0712.0999 [checked: abstract]. Zero-temperature remnant breaking in Coulomb vs Landau: hep-lat/0607013 (Greensite, Olejnik, Zwanziger).
- Zwanziger's inequality V_coul >= V: PRL 90 (2003) 102001. Horizon condition / FMR: Zwanziger NPB 412 (1994) 657; Dell'Antonio-Zwanziger CMP 138 (1991) 291.
- Gribov copies: Gribov NPB 139 (1978) 1; Singer CMP 60 (1978) 7 (no continuous global gauge fixing on S^3, S^4). Lattice BRST sum vanishes: Neuberger PLB 183 (1987) 337. Kugo-Ojima criterion (Landau gauge, u(0) = -1): Prog. Theor. Phys. Suppl. 66 (1979) 1; it is a statement about the Landau-gauge ghost dressing, i.e., about w, not about a Ward engine for Delta4.
- Lattice tree gauges need no FP factor and leave gauge-invariant expectations unchanged: Creutz PRD 15 (1977) 1128. Transfer matrix in temporal gauge: Luscher CMP 54 (1977) 283. RP in every axis: Osterwalder-Seiler Ann. Phys. 110 (1978) 440. Elitzur PRD 12 (1975) 3978. Balaban's axial gauges within blocks (CMP 109, 1987, and the series): per-block tree gauges, remnant one SU(2) per block, re-fixed at the next scale [known: cite, from memory of the series, not re-read today].
- Fröhlich-Morchio-Strocchi, NPB 190 (1981) 553: the Higgs phenomenon without a symmetry-breaking order parameter; the same lesson (gauge-fixed breaking is not physical) in the Higgs context.

Everything above is consistent with Theorem HO-1: the literature treats remnant breaking as gauge dependent and never as a Ward engine for gauge-invariant mixing, and nobody has used it that way.

---

## 5. The hidden-observer chain [reading]

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## 6. What this changes in the proposal

Nothing in the reduction (main note, Sec. 2) and nothing in the one open lemma (Sec. 3). It closes one more candidate mechanism for WP3 and sharpens the statement of what a mechanism must be: it cannot be a symmetry of the Wilson measure, remnant or otherwise, because every continuous symmetry of that measure is free (Sec. 3, item "missing lemma"). The Sec. 7 line "a new non-perturbative mechanism acting on center-neutral observables, uniform in beta" stands, with "not a symmetry" added.

---

## 7. Numerical test: pre-registration (written before the run)

Script: `trackHO_remnant-order-parameter_v1.0_11-21-2026.py`. 4^4 Wilson heatbath (trackFG code, unchanged), beta in {1.6, 1.8, 2.0, 2.2, 2.3, 2.4, 2.5, 2.6}, 300 thermalization sweeps, 150 measurements 10 sweeps apart (naive errors). Each measured configuration is copied and fixed to lattice Coulomb gauge slice by slice (Los Alamos checkerboard sweeps to residual < 1e-9, first local minimum reached from the Monte Carlo configuration, no copy search). Measured on the fixed copy: Q = mean_t |L^-3 sum_x U_0(x,t)|^2 (the GOZ remnant order parameter; 1/L^3 = 0.0156 is its disordered floor on 4^4), the equal-time time-link correlator G(1), G(2), and the gauge-invariant Polyakov loop <(1/2) tr P>.

Why this test and not a twist-response test: the twist response is zero by Theorem HO-1 for every configuration (a Haar change of variables), so measuring it would check the random number generator, not physics. The order parameter test asks the one question left: does the remnant order parameter, which lives on the time links the remnant acts on, see the box's Delta4 switch-on at all? trackDB measured Delta4(4) consistent with 0 up to beta 2.0 and switching on at 2.2-2.3 (peak of the integrand at 2.3 = beta_c(N_t = 4)).

Checks fixed now:
- C1 (code): the plaquette is unchanged by gauge fixing to 1e-10 on every configuration, and the Coulomb residual is < 1e-6 on every configuration. Failure = code error.
- C2 (prediction, from HO-1 and GOZ): Q(beta) on 4^4 is a smooth rising function of beta driven by short-distance Coulomb correlations (G(1), G(2) at the two lattice distances available), with NO switch-on in the Delta4(4) band: the largest finite-difference slope dQ/dbeta over the grid is NOT at the midpoints 2.25 or 2.35. PASS = not there. FAIL = there, meaning the remnant order parameter switches on with the box's deconfinement on this tiny lattice (GOZ found the remnant unbroken above T_c in large volumes; a 4^4 box has every direction short, so a FAIL would be a finite-volume alignment of time links with the ordered Polyakov loops, not a contradiction of GOZ).
- C3 (reported, no pass/fail): the gauge-invariant Polyakov loop on 4^4 switches on across 2.2-2.4 (known box deconfinement). Contrast with Q.
- Either outcome of C2 leaves the verdict unchanged: Theorem HO-1 is a proof. A FAIL would only say that the remnant order parameter is correlated with box deconfinement on 4^4, which is correlation of a gauge-variant quantity with a known gauge-invariant transition, not an engine. Stated here so it cannot be re-read as a revival afterwards.

### 7.1 Results (run 11-21-2026 22:27 CST, 35 s wall on 8 workers; log `trackHO_run-log_v1.0_11-21-2026.txt`)

Smoke test before the run (one configuration at beta 2.3): Coulomb fixing converged in 164 sweeps to residual 1e-9; plaquette unchanged to 8e-16; the slice functional sum Re U_i rose from -9.1 to 657.0; a random per-slice rotation g(t) applied afterwards left the Coulomb residual at 9e-10 and the plaquette unchanged. So the remnant exists on the lattice exactly as stated in Sec. 1 [observed].

| beta | Q | Q - 1/L^3 | G(1) | G(2) | Polyakov (signed) | gf sweeps |
|---|---|---|---|---|---|---|
| 1.6 | 0.0887 ± 0.0022 | +0.073 | 0.259 ± 0.002 | 0.086 ± 0.003 | -0.007 ± 0.005 | 513 |
| 1.8 | 0.1360 ± 0.0033 | +0.120 | 0.325 ± 0.002 | 0.141 ± 0.004 | -0.001 ± 0.006 | 455 |
| 2.0 | 0.2014 ± 0.0046 | +0.186 | 0.401 ± 0.003 | 0.217 ± 0.005 | -0.007 ± 0.007 | 362 |
| 2.2 | 0.3086 ± 0.0077 | +0.293 | 0.500 ± 0.004 | 0.330 ± 0.007 | -0.017 ± 0.012 | 374 |
| 2.3 | 0.3931 ± 0.0107 | +0.378 | 0.564 ± 0.006 | 0.418 ± 0.010 | -0.094 ± 0.016 | 310 |
| 2.4 | 0.4136 ± 0.0120 | +0.398 | 0.584 ± 0.007 | 0.437 ± 0.012 | +0.029 ± 0.022 | 368 |
| 2.5 | 0.4744 ± 0.0121 | +0.459 | 0.622 ± 0.006 | 0.491 ± 0.011 | +0.083 ± 0.024 | 320 |
| 2.6 | 0.5001 ± 0.0110 | +0.485 | 0.652 ± 0.005 | 0.532 ± 0.009 | -0.050 ± 0.026 | 321 |

Finite-difference slopes dQ/dbeta at the midpoints 1.7, 1.9, 2.1, 2.25, 2.35, 2.45, 2.55: 0.24 ± 0.02, 0.33 ± 0.03, 0.54 ± 0.04, 0.85 ± 0.13, 0.21 ± 0.16, 0.61 ± 0.17, 0.26 ± 0.16 (errors from the Q errors, naive).

Scorecard against Sec. 7:
- C1: PASS (the two asserts, plaquette invariance to 1e-10 and residual < 1e-6, held on all 1200 configurations).
- C2: **FAIL by its letter**: the largest slope is at 2.25, inside the Delta4(4) band. What the numbers say beyond the letter [observed]: Q is 0.09 at beta 1.6 and 0.20 at beta 2.0, i.e. 6 to 12 times its disordered floor 1/L^3 = 0.016, at couplings where trackDB has Delta4(4) = 0.0 ± 0.5. Q then rises at every coupling; the 2.25 slope exceeds the 2.45 slope by about one sigma and the 2.1 slope by two. So the remnant order parameter is NOT zero where Delta4(4) is zero and does NOT switch on from zero where Delta4(4) does; it has a mild steepening near the box deconfinement, the same steepening as G(1) (slopes 0.50, 0.65, 0.20, 0.38 at 2.1, 2.25, 2.35, 2.45): Q on 4^4 is the lattice-distance Coulomb correlator (G(1), G(2) are the only two distances a 4-torus has), and that correlator tightens smoothly with beta. The pre-registered criterion was too coarse for a monotone quantity with one-sigma slope differences; recorded as FAIL anyway, as written.
- C3: inconclusive as measured. The signed Polyakov loop flips sign between couplings (Z_2 tunnelling on a 4^4 box), so its magnitude should have been recorded (|<P>| per configuration); not rerun, since C3 was reported-only and the box deconfinement at 2.3 is already established by trackDB/trackDB8.
- As stated before the run: neither outcome touches the verdict. Theorem HO-1 is a proof; the test measured a gauge-variant correlator's smooth tightening with beta on a tiny box.

(An interpretive reading that stood here was moved to `READING-NOTES_v1.0_11-22-2026.md`; nothing in the mathematics depends on it.)

---

## Status line

DEAD, by proof (Theorems HO-1, HO-2). Numerical side test run (35 s): code checks PASS, prediction C2 FAIL by letter (one-sigma kink in a monotone gauge-variant quantity); no bearing on the verdict, as pre-stated.

---

## 8. Files

- This report: `trackHO_hidden-observer-gauge-frame_v1.0_11-21-2026.md`
- Script and output: `trackHO_remnant-order-parameter_v1.0_11-21-2026.py`, `trackHO_remnant-runs_v1.0_11-21-2026.csv`, `trackHO_run-log_v1.0_11-21-2026.txt`
- Inputs: trackLA, trackOM, the main note, trackDB_RESULT (Delta4(4) switch-on), SHARP `preliminary.tex`, DECAY `rotation.tex` under `entry215/src/preprints/` in github.com/openai/math.
