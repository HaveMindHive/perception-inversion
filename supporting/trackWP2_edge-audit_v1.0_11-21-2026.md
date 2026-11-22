# Track WP2: audit of the weak-coupling edge in the Sussman-Alpoge YM4 Lean (11-21-2026)

Question: which inequalities force beta_W >= 2^1600, how far could each come down with sharper (rigorous)
constants, and can this architecture reach beta_W ~ 4-6 (the WP3 target)?

Source: the YM4 Lean repository (github.com/ethanwsussman/Yang--Mills-LLM-experiment), `YM4 Lean/YangMills/Construction/` (paths below are relative to it unless
marked), plus the prose sketch `YM4/YM4_sketch_500.tex` in the same repository. Read-only, grep/read only, no build.
Tags: [read: file:line] = read off a definition or statement; [derived] = arithmetic from read statements;
[estimate] = my judgement. x = beta_W throughout (established in trackYM4_rg-edge, Q1).

## Short answer

1. **2^1600 is not the real edge of their proof. It is only the one floor written as a number.** Inside the proofs
   the floor is a `max` of many existential thresholds. Two of them can be bounded from what is written:
   - the hull-range floor `clusterRange y >= 2^40*L + 4*n0 + 2^16` gives x >= 2^8000, and the floor-condition
     instance with C = 2^40*L + ... gives x >= ~2^9100 [derived];
   - the floor condition `C*(1+E)+1 <= sqrt(x*lam/4)` plus the degree-16000 polynomial weight forces
     x >= 4E^2/lam with E >= 8*2^712000 (at L = 2^40), so x >= ~2^1,450,000; minimised over all L, still
     x >= ~2^972,000, about 10^292,700 [derived, assumes lam is not itself astronomically large].
   All of these are convenience constants (round, generous, picked to make Lean bookkeeping easy).
2. **Sharpening every convenience constant removes the astronomical part, not the edge.** What is left is forced by
   the small-field / large-field architecture: a plaquette threshold sigma <~ 1/L (or 1/L^2) that must still sit
   several standard deviations above the typical plaquette angle sqrt(6/x). With L >= 3 and honest entropy
   constants this puts the edge at **x ~ 10^3 to 10^4 at the very best, realistically 10^4 to 10^6 for an
   explicit-constant proof** [estimate, reasoning in section 3].
3. **beta_W ~ 4-6 is out of reach for this architecture.** At beta_W = 5 the typical SU(2) plaquette is rotated by
   about 1.1 rad [derived, leading order; measured value at 2.5 is ~1.7 rad]. A "cold" (small-field) configuration
   is not the typical one there, large fields are not rare, and there is no small parameter left. The single hardest
   obstruction is the **small-field / large-field split itself**, not any constant.
4. Consequence for WP3: the window the certified crossing has to span is not [0.3, 5] but [0.3, ~10^3-10^4] at
   best. With a one-loop drop of 0.3715*ln(2) = 0.258 per doubling, that is ~3,900 (x = 10^3) to ~39,000
   (x = 10^4) certified doublings, not ~25 [derived]. The steps above x ~ 10 are perturbative and probably cheap
   per step, but this is a different-sized program than the proposal assumes.

---

## 1. Dependency chain: everything that feeds the floor

### 1a. The written floor and its stated reason
| # | Item | Where | What it is for |
|---|---|---|---|
| F1 | `floorMin := max T.yC (2^1600)` | [read: ClusterExpansionOfAStep/ParametersOfARenormalizationStep.lean:88] | the advertised floor on y (all flow couplings stay >= y) |
| F2 | `fits : forall y, floorMin <= y -> (stepParameters y).Admissible` | [read: same file:126] | makes every y above the floor a valid one-step parameter set |
| F3 | `range_ge : 2^16 <= clusterRange p.y1` | [read: ClusterExpansionOfAStep/EffectiveDensityOfAStep.lean:229] | hull (polymer) range must be at least 65536 lattice units |
| F4 | `clusterRange x := ceil(x^(1/100))` | [read: EffectiveDensityOfAStep.lean:14] | hull range grows as a power of the inverse coupling |
| F5 | F3 + F4 => y >= (2^16)^100 = 2^1600; checked as `le_clusterRange_two_pow`, and the model plugs in `y1 := 2^1600` | [read: QuaternionicWilsonModel/TheSeamsOfTheModelProof.lean:16-27] | this is the whole origin of 2^1600 |

### 1b. Floors hidden inside the proofs (larger than 2^1600)
| # | Item | Where | What it is for |
|---|---|---|---|
| H1 | well-posed step needs `range_ge_side : 2^40 * L <= R.range` and `range_ge_base : 4*n0 + 2^16 <= R.range`, with `R.range = clusterRange R.coupling` | [read: ClusterExpansionOfAStep/FactorsOfAStep.lean:115-123; SettingsOfAStep.lean:25,29] | hull of the fine level must be wider than a block, so that after blocking (`range_le : 10*range/L + 1 <= clusterRange nextCoupling`, [read: EnergyNearAClassProof.lean:691]; `side_le_six_mul_range`, [read: AdmissionIsAProductProof.lean:38]) it still covers the coarse hull |
| H2 | witness floor `max ... (max 3 ((2^40*L + 4*n0 + 2^16)^100))` | [read: HullsInEveryVolume/ExponentialMomentOfTheSizesProof.lean:253-266] | H1 made explicit: since L >= 2^40, x >= (2^80)^100 = **2^8000** (~10^2408) [derived] |
| H3 | `FloorConditions` instantiated with C = 2^40*L + 4*n0 + 2^17, c = 1 | [read: LawByMomentsOfTheFlow/GoodStateForgetsProof.lean:321; also CellOfTheFlow/TheStepGivenItsStateIsTheGasProof.lean:299, FormsOnATorus/DensityOfTheStateAlongTheFlowProof.lean:641] | `radius_ge : C <= boxRadius x = clusterRange x / 2^11` then needs x^(1/100) >= 2^91, x >= **~2^9100** [derived]; `stretched_tail` (C x^C e^{-range} <= e^{-x^(1/200)}) needs about the same |
| H4 | `FloorConditions` (15 inequalities, existential y via `EventuallyFloorConditions`) | [read: ParametersOfARenormalizationStep.lean:127-154; ClusterExpansionOfAStep/FloorsOfTheParameters.lean:7-9, proof at FloorsOfTheParametersProof.lean:582 via `atTop`] | all "x large enough" bookkeeping for one step: drift, tails, error sums, gas powers |
| H5 | `sqrt_bounds : C*(1+E)+1 <= sqrt(x*lam/4)` | [read: ParametersOfARenormalizationStep.lean:130] | the step's error constants E (derivative bounds of the local density) must be small against sqrt(x): perturbative remainder control. Forces x >= 4E^2/lam |
| H6 | `E = 4B`, `B = expansionConstant Cs Na rt n1 = weightGrowthSup rt n1 * (2Cs + ...) + ...` | [read: ParametersOfARenormalizationStep.lean:68-69; NumbersOfTheStep.lean:29-30] | size of the derivative bounds of the effective density |
| H7 | `weightGrowthSup rt n1 = sup_m max 1 ((m/n1)^16000) * exp(-rt*m/2^10)`; weight `max 1 (m/n1)^16000 * exp(rt*m/2^10)`, `n1 = L^(1/640)` | [read: NumbersOfTheStep.lean:17-26; EffectiveDensityOfAStep.lean:10-13; ParametersOfARenormalizationStep.lean:65] | decay weight for derivatives of the local density vs. diameter of support |
| H8 | `rt <= dc/2^14`, `dc <= d1/2^6`, `d1 <= 1/8` | [read: ParametersOfARenormalizationStep.lean:104-106; ConstantsOfTheColdChain.lean:10] | exponential decay rate of the weights, chained below the cold-chain decay rate d1. So rt <= 2^-23 [derived] |
| H5-H8 combined | sup at m* = 16000*2^10/rt gives weightGrowthSup >= (16000*2^33/(e*n1))^16000 ~ 2^712,000 at L = 2^40 | [derived] | x >= 4E^2/lam >= ~2^1,450,000. Raising L lowers n1-power slightly but raises H2 as (2^40 L)^100; the best trade (L ~ 2^9700) still gives x >= **~2^972,000 ~ 10^292,700** [derived; holds unless lam > 2^(10^5), which a coercivity constant cannot be] |
| H9 | `stable_nearby : 200*B <= x`, and x within 1% under moves of 2B | [read: ParametersOfARenormalizationStep.lean:143-144] | coupling moves per step are small relative to x (cluster range nearly constant across one step) |
| H10 | `slopeThreshold X Ce c0 = max X ((4 Ce / c0)^4)` with `c0 = slopeConst L = 11/(3 pi^2) log L` | [read: RunningCouplingSlope/SlopeOfTheCoupling.lean:13-21] | the per-step drop is within [3/4, 5/4] of one loop only once the remainder Ce*x^(-1/4) < c0/4 |

### 1c. yC: the cold-step coupling floor (pure existence)
| # | Item | Where | What it is for |
|---|---|---|---|
| Y1 | `yC = max y0 1`, `y0` from the last `exists g0, forall coupling >= g0` of the cold-step hierarchy | [read: ClusterExpansionOfAStep/ParametersCanBeChosenProof.lean:357-367] | "the small-field (cold) step with all previously chosen constants works at this coupling" |
| Y2 | `EventuallyInParameters`: choose L0, then Ct, kappa0, eta0, N0 (blockIndex), sigma0, cutoff, Cs, m0 (n0), C1 (CE), then g0 | [read: ColdStepAtMirrorFrames/ParametersOfTheColdStep.lean:35-47] | the order of constants: L first, coupling last; the prose says the same ("The exponents are fixed first. Then L is taken large, then the remaining constants are chosen in their order, and finally g is taken small", [read: YM4/YM4_sketch_500.tex:6881]; full order at :9916, :10582; Theorem 2.1 at :17259) |
| Y3 | thresholds Cs, CE of the cold step: `freezingThreshold`, `expansionConstantThreshold ~ ((Ct+1)(1 + energyRatio*L^4))^2 * (...) + 2E*exp(kappa*blockIndex/2^7)` | [read: ColdStepAtMirrorFrames/FreezingOfTheStep.lean:14-22] | constants that grow like a power of L (L^8 after squaring) and exponentially in blockIndex; g0 must beat them |

### 1d. Parameters that set the physics scales feeding those floors
| # | Item | Where | What it is for |
|---|---|---|---|
| P1 | `L_ge : 2^40 <= L`, `L_gt : 11*2^12*J0 < L`, `J0 >= 625` (so L > 2.9*10^7 anyway) | [read: ParametersOfARenormalizationStep.lean:98-101] | blocking factor large: contraction of irrelevant terms, room for base choices inside a block. Public statement needs only odd L >= 13 [read: Construction/Conventions/StandingParameters.lean:9 per trackYM4] |
| P2 | `sigma_L : 2^10 * L * (N0+1) * threshold <= 1` (chosen in proof as sigma <= 1/(2^10 L (N0+1))) | [read: ParametersOfARenormalizationStep.lean:112; ParametersCanBeChosenProof.lean:306] | the cold threshold sigma (max plaquette defect of a "cold" field) must be ~1/L so the block chart / minimiser stays in one coordinate patch across a block |
| P3 | `kappa <= 1/8`, `kappa1 = min(kappa/16, cE/(4 sigma^2))`, `gasRate = 2^-8 * min(cE, kappa sigma^2, kappa1 sigma^2)` | [read: ParametersOfARenormalizationStep.lean:66-67, 96] | large-field suppression: hot lump costs `exp(-x kappa sigma^2 #lumps - kappa1 x sigma^2 excess)` [read: EffectiveDensityOfAStep.lean:208-210] |
| P4 | `log_powers`, `gas_powers`: x^(1/6) <= gasRate*x, x^C (1+n/n1)^16000 exp(-(gasRate x)/4 ...) <= 1 | [read: ParametersOfARenormalizationStep.lean:141-150] | large-field suppression must beat polynomial entropy of hulls. With sigma ~ 2^-51, gasRate <= 2^-113 [derived]; these need x >~ 2^140, not binding against H2-H8 |
| P5 | ColdChainConstants: cold minimiser, coercive Hessian `lam`, regular cell shares with decay `d1 <= 1/8` | [read: ConstantsOfTheColdChain.lean:9-22] | Gaussian / covariance part: the block-spin propagator decays like e^{-d1 * dist}; all weights are slaved below d1 (H8) |

---

## 2. Convenience or forced? Best value a careful version could get

| Item | Verdict | Careful value [estimate] and reasoning |
|---|---|---|
| F3/F4/F5: range >= 2^16, range = x^(1/100) | **Convenience.** Both numbers are round; nothing physical needs range = 2^16 or the power 1/100 (prior note: the exponent only needs to sit below ~1/72 for `log_powers`, [read: :141]) | What is needed is range >~ (const * log x) so that e^{-c*range} beats x^C, and range >~ 10 L (H1). Choose range(x) = max(10L, K log x): this floor then costs nothing in x. Remove entirely. |
| H1-H3: range >= 2^40 L + 4 n0 + 2^16, boxRadius = range/2^11 | **Form forced, size convenience.** A fine hull must still be a hull after blocking, so range >~ L is real (H1). The 2^40 and 2^11 are slack | range ~ 10-60 L. With range tied to log x instead of x^(1/100), no x-floor at all. |
| H5-H8: degree-16000 weight, n1 = L^(1/640), rt <= 2^-23, sqrt_bounds | **Convenience** (and the actual dominant floor, ~2^972,000). The degree 16000 has no physical meaning; it is room for many polynomial losses across the induction | A polynomial weight of degree ~10-50 (4D summability plus a few losses), or a pure exponential weight with rt ~ d1/10. Then E = O(10-10^3) and sqrt_bounds gives x >~ 10^2-10^6 depending on how many losses are tracked. Real but modest. |
| H9: 200 B <= x, 1% stability | **Convenience** | x >~ 20-100 B. With B = O(1-10): x >~ 10^2-10^3. |
| H10: slope window, x >= (4Ce/c0)^4 | **Form forced** (perturbative remainder < one quarter of one loop). Ce unknown | Empirically not the binding one: measured drop at beta 2.5-2.6 is ~0.20 per doubling vs one-loop 0.258, i.e. 0.78 of one loop, already inside [3/4, 5/4] (trackSS, [measured elsewhere]). A rigorous Ce will be far worse than the truth, but this is a constant-chasing problem, not a wall. |
| P1: L >= 2^40, L > 11*2^12*J0, J0 >= 625 | **Convenience in size, forced in kind.** "L large" is structural (contraction factor C(L)/L < 1 must hold with C(L) from block geometry; P1 order fixes L before everything) | L ~ 3-13 (public statement uses 13). Below that the Gaussian contraction constants are unlikely to close [estimate]. |
| P2: sigma <= 1/(2^10 L (N0+1)) | **Forced in kind** (cold chart across a block: curvature summed over a block, ~L sigma or ~L^2 sigma, must be << 1). 2^10 and N0 slack | sigma ~ 1/(2L) (abelian-like count) to 1/L^2 (non-abelian holonomy around a block face) [estimate]. |
| P3/P4: kappa <= 1/8, gasRate = 2^-8 min(...) | **Forced in kind** (large-field suppression must beat hull entropy). 2^-8 and 1/8 slack | Need x sigma^2 / 4 >= K with K ~ 10-20 (4D hull entropy plus per-cube step costs). |
| Y1-Y3: yC = g0 | **Forced (existence of a small-field step), size unknown.** The cold step's constants grow like L^8 and e^{kappa*blockIndex/2^7}; g0 must beat them | Unknown without an explicit cold step. Given Y3 with L = 13: at least ~13^8 ~ 10^9 times whatever prefactor survives [estimate]; with L = 3 maybe 10^4. This is the piece nobody has numbers for. |
| Stopping exponent 92, curvature threshold q^-16 | Not on the edge path (calibration only, trackYM4 Q1) | n/a |

### Why the prose version does not escape this
The manuscript is Balaban-style, not the fixed-sigma Lean simplification: thresholds p0(g) = (log g^-2)^p0, large-field
cost e^{-c p0(g)}, and "a step without a creation costs e^{+C M^4 R^5 (d+1)} ... the p0(g_j)^2 per cube deposited at the
creation covers R_j^6 per cube, and the powers of log g^-2 are chosen in this order" [read: YM4/YM4_sketch_500.tex:7853].
So in the prose, large-field suppression must beat a per-cube cost polynomial in the hull range, with logs of x as the only
growth. That is the same requirement, only with logs instead of powers, and it makes the edge worse, not better, at
moderate x: (log x)^(2 p0) must exceed C M^4 L^5 R^6.

---

## 3. Bottom line

### The irreducible floor of a small-field / large-field RG [derived + estimate]
- Typical plaquette at weak coupling (SU(2), 4D): equipartition gives <1 - (1/2) tr U_p> = 3/(4 beta_W), so the plaquette
  rotation angle has theta_rms = sqrt(6/beta_W) [derived, leading order]. beta_W = 4, 5, 6 gives 1.22, 1.10, 1.00 rad.
  The measured plaquette at beta_W = 2.5 (<P> ~ 0.652) gives theta_rms ~ 1.67 rad.
- A cold threshold has to be several sigma above this (hot plaquettes rare against entropy):
  P(theta > sigma) ~ exp(-beta_W sigma^2 / 4), so beta_W sigma^2 / 4 >= K, K ~ 10-20 [estimate].
- And sigma has to be small on the block scale (P2): sigma ~ 1/(2L) to 1/L^2.
- Result: beta_W >= 16 K L^2 (sigma = 1/(2L)) to 4 K L^4 (sigma = 1/L^2).
  L = 3: 1,400 to 6,500. L = 13: 27,000 to 2.3*10^6 [derived from the estimates above].
- Adding the cold-step g0 (Y3, constants ~L^8) and the honest per-cube costs, a fully explicit proof in this
  architecture would land at **beta_W ~ 10^4-10^6** [estimate]. **Absolute best case ~10^3** (L = 3, every constant
  optimal, which I doubt anyone can prove). That is 2.5 to 5 orders of magnitude above 4-6.

### Ranking of the inequalities by what sharpening buys
1. H5-H8 (degree-16000 weight, sqrt_bounds): from ~2^972,000 to ~10^2-10^6. Pure convenience; biggest drop.
2. H1-H3 and F3-F5 (hull range as x^(1/100), 2^40 L): from 2^1600-2^9100 to nothing (switch range to ~log x and ~10 L).
3. P1 (L >= 2^40): to L ~ 3-13; matters because every honest floor scales like L^2 to L^8.
4. P2/P3 (sigma ~ 1/L, x sigma^2 >> 1): **cannot be removed**; sets 10^3-10^6.
5. Y1-Y3 (cold step g0): forced; size unknown; probably the largest honest term.
6. H10 (slope): not binding at moderate x on the evidence.

### Can it reach beta_W ~ 4-6?
No. Not with sharper constants, and not with a better choice of L. At beta_W = 5 the typical plaquette is rotated by
~1.1 rad, a block of side 3 carries O(1) holonomy, and the premise "fields are small except on rare large-field regions"
is false for typical configurations. The split has no small parameter there [derived + estimate].

**Single hardest obstruction: the small-field / large-field decomposition itself** (P2 + P3 together: sigma must be
~1/L for the block chart and must also exceed the typical plaquette angle sqrt(6/beta_W) by a margin). Every other
number in the chain is bookkeeping that a careful team could cut.

### What this means for the proposal
- WP2 as written (edge to 4-6) should be re-targeted: an explicit-constant small-field RG is plausibly reachable at
  beta_W ~ 10^4-10^6 (and that alone is a large, publishable job, since nobody has explicit constants for Balaban's
  scheme). Reaching 10^3 would be a stretch target.
- WP3a then has to span [beta*, 10^3-10^6], not [0.3, 5]. At one loop the drop per doubling is 0.258, so that is
  ~3,900 (10^3), ~39,000 (10^4), ~390,000 (10^5) certified doublings [derived]. The upper part of that range is
  perturbative: a certified step there could reuse one interval template many times (an RG-invariant a priori
  estimate on a narrow tube, as in the Navier-Stokes certificate), so per-step cost could be small. The hard,
  bespoke steps are still the ones in ~[0.3, 10], where nobody has a small parameter.
- Alternative that sidesteps WP2: a non-perturbative crossing argument valid on the whole of [beta*, ~10^4]
  (e.g. a certified a priori bound on the symmetric subspace that is uniform in beta) would make the
  10^4 edge acceptable. That is the real target of the firepower, not the constants.

---

## Corrections to earlier notes
- trackYM4_rg-edge said "2^1600 is the binding one in the statements I read". In the statements, yes; in the proofs,
  no: the witnesses take max with (2^40 L + 4 n0 + 2^16)^100 >= 2^8000 (ExponentialMomentOfTheSizesProof.lean:253-266)
  and with a `FloorConditions` threshold that, through sqrt_bounds and the degree-16000 weight, is >= ~2^972,000 [derived].
  The 10^477-step count in JoinWindow.lean is therefore an under-count for their actual construction; the theorem
  `steps_from_floor_to_mk_entry` stays true (it takes 2^1600 as a hypothesis).
- yC is not a free slot: it is the cold-step coupling threshold g0 (ParametersCanBeChosenProof.lean:357-367).

## Not done
- Did not compute lam, N0, Cs, CE, or the cold-step g0: all are existential in the Lean and the prose.
- Did not read the full 1400-page manuscript for an explicit per-cube entropy constant K; K ~ 10-20 is my estimate.
- The plaquette-angle numbers use the leading-order formula and one remembered lattice value (<P>(2.5) ~ 0.652); a
  local Monte Carlo check at beta_W = 4, 5, 6 would firm up section 3 cheaply.
