# Section 13. Internal audit of sections 1-9, and the origin-sphere rho built in (10-21-2026)
Check script: `scripts/audit-and-origin-sphere_v1.0_10-21-2026.py` (sympy + Fraction exact, one float path integral). ALL PASS.
Each PASS confirms the audit finding, including findings that a claim does not close.
Scope: the model's own arithmetic only. Q is free. Light only. Polarity (past/future, which end is which) is left open.
No existing file was edited. Proposed fixes are listed at the end.

Verdicts: **CLOSES**, **CLOSES-WITH-CAVEAT**, **DOES-NOT-CLOSE**.

## A. Audit, claim by claim

### Section 1 (one mirror)
| Claim | Verdict | Evidence |
|---|---|---|
| d' = a·d/(a+d) measured from the observer, = Q·S⁻(d) at a = Q | CLOSES | exact symbolic |
| rR = a² applied twice is the identity | CLOSES at rho = 0 only | with rho > 0 the map is not an involution (B2) |
| "can never be tested", "one mirror has no motion" | interpretive, no arithmetic | |

### Section 2 (two mirrors)
| Claim | Verdict | Evidence |
|---|---|---|
| S⁺(n) = −S⁻(−n) | CLOSES | exact |
| fixed points 0, Q−1; multipliers 1/Q, Q | CLOSES | now derived by differentiation; the old script hard-codes Q/(Q−n)², so its check was tautological |
| S⁺ is exactly two inversions, ratios Q^−1/4 and Q^+1/4 | CLOSES-WITH-CAVEAT | see below |
| mirror plane at (Q−1)/2; "the two positions straddling it" give gap 4Q/(Q²−1) | CLOSES-WITH-CAVEAT | gap is exact, but (Q−1)/2 and (Q+1)/2 straddle **Q/2** (the unity point, S⁺ = 1), not (Q−1)/2. (Q−1)/2 is itself one of the two positions |
| Q·gap → 4 "falls out of the two-mirror construction" | CLOSES-WITH-CAVEAT | it is S⁺ at two integers; the two-inversion decomposition is not used |

**Two inversions, verified independently.** In the cross-ratio coordinate g = z/(z−(Q−1)), S⁺ acts as g → g/Q (exact). An inversion in the Apollonius circle of ratio λ acts as g → λ²/conj(g). Two in a row give g → (λ₂/λ₁)² g. So:
- **Order:** invert first in the λ = Q^+1/4 circle (it encloses Q−1), then in the λ = Q^−1/4 circle (it encloses 0). This is checked with exact complex fractions at square Q (4, 9, 49, 169, 361, 1764), where λ² is rational.
- **Reverse order** gives the inverse map Qz/(1+z), not S⁺. The doc does not state the order. The old script picks whichever order is smaller and labels it "outer->inner". That label does not say which circle is which.
- **Orientation:** each inversion is antiholomorphic. The composite is holomorphic and equals S⁺ at non-real z, so sense is restored.
- **Not unique:** any pair with λ₁/λ₂ = √Q works. For example λ₁² = 4Q then λ₂² = 4 is exact at Q = 7, 30, 1729. Q^±1/4 is the symmetric gauge (λ₁λ₂ = 1), which puts the λ = 1 line, Re z = (Q−1)/2, midway. "Ratio √Q" is the invariant; the specific pair is a choice.
- The old float check uses absolute tolerance 1e−6·Q (1.7e−3 at Q = 1729). That is loose, but the exact test confirms nothing was hidden.

### Section 5 (local c)
| Claim | Verdict | Evidence |
|---|---|---|
| c'(r) = c(r/a)², equals c only at r = a | CLOSES | |
| one mirror leaves travel time unchanged (39 = 39) | CLOSES (by construction) | eq. 16 is the pullback scale factor, so time invariance is an identity, not a finding. It also holds at rho > 0 along an oblique ray with the anisotropic factors (B3) |
| any split e keeps the round trip | CLOSES | |

### Section 6 (local c derived)
| Claim | Verdict | Evidence |
|---|---|---|
| out = cQ/(Q+d), in = cQ/(Q−d), round trip 2d/c | CLOSES | exact |
| e(d) = (Q−d)/2Q; lag d(Q−d)/(cQ); bowl d²/(cQ) | CLOSES | |
| local speeds cQ/(Q∓2r), local round trip c | CLOSES | |
| "chart clean to the mirror plane; past it the other side" | CLOSES-WITH-CAVEAT | the bowl T = t + f(r), f = r²/(cQ), is an admissible synchrony (both local one-way speeds positive, \|f'\| < 1/c) **iff r < Q/2**. At Q/2 inbound light is null (instant). For Q/2 < r < Q **local inbound speed is negative**: inbound light runs backward in the perceiver's chart. Lag is still positive on average, but it decreases with distance. The doc says "the other side of the mirror" but never states the sign |
| lag(d) = lag(Q−d): "share the same now exactly" | CLOSES-WITH-CAVEAT | equal **age** is exact. Assigned emission clock times differ, d²/Q vs (Q−d)²/Q (14, 16 at Q = 30: 98/15 vs 128/15). For d ≠ Q/2, one of the pair is always past their own Q/2, i.e. outside their admissible chart |
| Q = 30 vs 60 at d = 10: 6.667 vs 8.333 | CLOSES | |
| swapped postulate: lag > textbook, shared now lost | CLOSES | lag = d/c + d²/(cQ); not symmetric. Not checked in the old script, now checked |
| "Each leg's speed factor is that side's local log-slope" | CLOSES-WITH-CAVEAT (wording) | the log-slope at the endpoint d is used as the **leg average**. The local speeds then derived, cQ/(Q∓2r), are not the log-slope at r. Read literally (local speed = log-slope Q/(Q∓r) at each point), the postulate gives a **different model that also closes exactly**: lag = d/c − d²/(2cQ), bowl curvature 1/(2cQ), inbound instant at the singularity **Q**, admissible on the whole first order 0 ≤ r < Q. It has no d ↔ Q−d symmetry; its symmetry is about Q. tUrUq's choice |

### Section 7 (three distances)
| Claim | Verdict | Evidence |
|---|---|---|
| lags 25/6, 36/5, 24/5; spread 91/570 = 16% | CLOSES | exact |
| B: 5/6, 24/5, 96/5; curved simultaneity −d²/(cQ) | CLOSES | |
| "perceiver at 24: incoming light is instant at the source end" | **DOES-NOT-CLOSE** | the formula gives cQ/(Q−48) = **−5/3 c** at r = 24, Q = 30. The script's `np.where(D < Q/2, ..., inf)` prints inf and hides the sign. Instant happens only at exactly Q/2 |
| C: age peaks Q/4 at Q/2, zero at 0 and Q | CLOSES | the falling branch is the negative-speed region |

### Section 8 (past Q)
| Claim | Verdict | Evidence |
|---|---|---|
| naive \|Q−d\| breaks the round trip (240 vs 120) | CLOSES | |
| R1 values (0 at kQ, (Q−1)/Q at kQ−1, max Q/4) | CLOSES | "almost now" 0.967 is near 0 only relative to Q/4 |
| "all round trips stay 2d/c" | CLOSES (tautological) | outbound is defined as 2d/c − L. The real constraint is admissibility |
| R2 mirror-side age n²/(c(Q+n)) | **DOES-NOT-CLOSE as a principled rule** | it equals n − Q·S⁻(n) (textbook minus Abdelkader's image distance) with an extra n/Q factor that has no source. It is not the log-slope postulate. It is **discontinuous at w = Q**: age jumps 0 → (Q−1)²/(2Q−1) = 14.254 at Q = 30. So the outbound time drops across that point, which means negative outbound speed. The script's max 14.217 is sampled; the sup is 841/59 |
| "age bounded by ~Q/c at any distance" | CLOSES for R1/R2 as defined | bounded age with continuous L forces L to decrease somewhere, so inbound speed is negative there (see admissibility rule below) |

### Section 9 (circle)
| Claim | Verdict | Evidence |
|---|---|---|
| quarter points 0, +1, ∞, −1 | CLOSES | this is the real projective line |
| age (Q/2c)·sinφ/(1+sinφ) = d(Q−d)/(cQ) "in the first order" | CLOSES-WITH-CAVEAT | identical for **all** d ≠ Q. The circle adds nothing to the age: past Q it is the section-6 polynomial continued |
| folds kQ−1 → −k/(k−1) | CLOSES-WITH-CAVEAT | exact value −(kQ−1)/((k−1)Q−1); −k/(k−1) is the large-Q limit only (−59/29 at Q = 30, k = 2) |
| −7.2, −60, −600 at 1.2Q, 2Q, 5Q | CLOSES | exact |
| "instrument round trips stay 2d/c" past Q | CLOSES (tautological) | out = d(Q+d)/(cQ) > 0, in = L < 0 |
| what is violated | **DOES-NOT-CLOSE against the model's own rule** | inbound one-way time is negative: emission is after reception in the perceiver's chart. Section 8's script asserts 0 ≤ L ≤ 2d/c as the admissibility test; section 9 fails it for every d > Q. The age also diverges to −∞ toward the infinity point S = −1, so it is not bounded |

### Script audit
- `verify-geocosmos` (16) "rho = 0 reduces": the `... if False else abs(r·r/a² − (r/a)²)` expression compares a quantity with itself. It returns 0 even when fed a wrong factor, so it **cannot fail**. (The algebra it intends is trivially true.)
- `verify-geocosmos` (9): the tolerance is 1e−6 relative to a⁴, which is loose. The residual under proper scaling is 8e−16, so nothing is hidden.
- `local-c-derivation`: the integration test stops at 0.4Q and the speed grid at 0.49Q, so the negative-slowness region is never exercised. Check 6 (lag max) only prints.
- `three-point-timing`: inf masking (above).
- `fold-two-mirror`: claim 3 hard-codes the derivative; claim 4 uses a float tolerance and an unreported order label (above).
- `past-Q-extension`: the R2 maximum is sampled.

### The one rule the audit turns up (admissibility)
For any perceived-age function L(d), with round trip 2d/c fixed:

**both local one-way speeds are positive ⇔ 0 ≤ L'(d) ≤ 2/c**, i.e. perceived age never decreases with distance.

Sections 6 (beyond Q/2), 7C, 8 (R1, R2) and 9 all have falling branches, so all of them run inbound light backward in the chart there. This is the precise content of "the other side of the mirror". The model has to either adopt it explicitly as the meaning of the mirror side (tUrUq's call), or use a monotone L.

## B. Origin-sphere rho built into the local-c model

1. **Eq. 4 in observer form.** Perceiver on the sphere a, source at R = a+d gives image distance (a−rho)·d/(a+d) = (1 − rho/a)·a·S⁻(d). **rho is a pure scale factor.** The image of infinity (the horizon) moves from a to a − rho.
2. **Not an involution.** Applied twice it does not return. Section 1's "twice = identity" is a rho = 0 property.
3. **One mirror still cannot move the now.** The radial eq.16 factor (r−rho)²/(a(a−rho)) = |dr/dR| and the tangential factor r(r−rho)/(a(a−rho)) = r/R are both exact pullbacks. An oblique ray timed in G with the anisotropic factors gives 10.295630 = its length in C. The anisotropy is in lengths, not in time.
4. **Rebuild with the model's postulate (log-slope).** The log-slopes of (a−rho)d/(a±d) are a/(a±d), and **rho drops out exactly**. One-way speeds, lag, bowl and the shared-now symmetry are all unchanged. **The round trip still closes exactly (2d/c).**
5. **Abdelkader's own speed rule fails.** Using the eq.16 metric factor (the derivative) as the one-way speed gives a round trip of 2d(a²+d²)/a² ≠ 2d **even at rho = 0**. The log-slope is precisely the rule that closes, and it is blind to constant scales.
6. **Closure forces one horizon.** With different horizons per side (Q₁ inbound, Q₂ outbound) the round-trip error is d²(1/Q₂ − 1/Q₁)/c. It is zero iff Q₁ = Q₂. So rho can never be a one-sided inflation of the pole. A shift common to both sides is just a relabel Q → Q−rho.
7. **Fold inversion form.** Put rho into (F+1)(Q−n) = Q as (F+1−rho)(Q−n) = √Q(√Q−rho). Re-zeroed at the perceiver, this is **(1 − rho/√Q)·S⁺(n)**, again a scale. The point Abdelkader inflates is the **image of infinity, S = −1** (section 9's infinity point), which moves to −(1 − rho/a). **Correction to section 3's slot:** Abdelkader's origin-sphere is not "the pole at Q inflated". It is the **infinity point −1 inflated**. The pole Q still maps to ∞.
8. **What rho does change** (k = 1 − rho/a): fold values scale by k. The unity point moves out to Q/(2 − rho/a) while the inbound-instant plane stays at Q/2, so rho splits the two. The now gap becomes Q·gap = 4kQ²/(Q²−1).

**Natural rho candidates (exact conditions, neither forced):**
- **rho/a = 1/Q²** makes the now exactly 4/Q at finite odd Q (Q·gap = 4 exactly at Q = 7, 13, 19, 1729). With a = Q (section 1's frame) this is **rho = 1/Q = Δ/4**. The infinity point then sits at −(Q²−1)/Q² (−48/49 at Q = 7). For even Q the natural value is rho = 0, since unity is already exact at Q/2. This matches "even Q has a real present; odd Q has the gap".
- **rho/a = 2/(Q+1)** puts exact unity back on the lattice point (Q+1)/2 for odd Q.
- Abdelkader's own ratio is 50/6371 ≈ 1/127.4, which is not a fold quantity.

**Bottom line for rho:** in the local-c model as postulated, rho is a resolution or scale parameter on the perceived line (horizon, unity point, gap width). It **cannot** change timing without breaking round-trip closure. Timing stays Q's alone.

## C. Proposed fixes (existing files untouched)
1. Section 2: state the order (circle round Q−1 first, then round 0), the gauge freedom (only λ₁/λ₂ = √Q is fixed), and that the gap straddles Q/2, not (Q−1)/2.
2. Section 3: change the rho slot from "pole at Q inflated" to "infinity point −1 inflated", and note that rho is a scale (section 13 B).
3. Section 6: state the admissibility window r < Q/2 and the negative inbound speed beyond it. Define "share the now" as equal perceived age, not equal assigned time. Offer the literal-local reading (admissible to Q) as the alternative.
4. Section 7A: replace "instant at the source end" with "−5/3 c (backward in the chart)". Fix the `np.where`.
5. Section 8: mark R2's mirror formula as arbitrary and discontinuous. A principled replacement must keep L continuous with 0 ≤ L' ≤ 2/c. The one available from the model's own pieces is the literal-local reading continued past Q with L' = 0 (inbound instant beyond the singularity): age rises monotonically to Q/(2c) and stays there. That is bounded, admissible everywhere and closes. It gives up the d ↔ Q−d symmetry and the negative ages. tUrUq's call.
6. Section 9: say the circle age is the section-6 polynomial everywhere, unbounded (→ −∞ at the infinity point), and fails section 8's own 0 ≤ L test past Q. Give the exact kQ−1 values.
7. Scripts: replace the (16) tautology with a real rho = 0 comparison, extend the integration tests past Q/2, assert check 6, and use exact checks for section 2.
