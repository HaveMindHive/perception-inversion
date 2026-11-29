# PIF integration: does v6 help the Perception Inversion Framework? (v1.0, 11-09-2026)

tUrUq, 11-09-2026: "bring it all in and see if this helps us with out research in PIF"

Scripts (run 11-09-2026, all asserts pass):
- `pif-bridges_v1.0_11-09-2026.py`: BR1 to BR9, exact (sympy) plus mpmath at 40 digits. Log: `pif-bridges-run_v1.0_11-09-2026.log`.
- `pif-curvature-sign-test_v1.0_11-09-2026.py`: new data test on the corpus distance data. Log: `pif-curvature-sign-run_v1.0_11-09-2026.log`.

PIF sources read (not edited): inverted-perception-model FINAL-REPORT v3.0 and spatial-restart model; abdelkader-geocosmos-scans (two-mirror model, equations rebuilt, Test 1 prereg/results, data-osf-pnw73); perception-optics-final-report 10-30; perception-inversion-framework (README, whitepaper C1 to C8, section 08); memory note project-perception-as-inversion.

## 0. Verdict

**Yes, v6 helps PIF, mostly by showing that several separate PIF pieces are one map.** It does not give PIF a new data win.

- **One map.** v6's chart scale Omega = (Q−n)/Q = 1/(1+F) is the same map as PIF's focus-snapshot scale 2/(1+cos θ) and its moon law 2/(1+sin e). Each of those is 1/Omega = 1 + F. On the moon sky, the **horizon is the balance point** (n = Q/2, F = 1, Omega = 1/2), the zenith is the observer, and the **hole is the nadir, under your feet**. The visible sky is the standard half of the mirror line (F from 0 to 1); the ground hides the mirror half.
- **Explicit focus shift.** PIF's focus shift (a Möbius map, checked 10-21 only by cross-ratio) is v6's re-chart z → (z − τ)/(1 + τz), τ = tan(α/2), exact. "We head where we face", which was unmodelled, is v6's moving-perceiver theorem.
- **The unit of Q is settled.** The PIF bubble radius a equals v6's Q, and it is a length. PIF's bubble law d' = a·d/(a+d) is exactly the inverse of v6's axial chart D = Q·F(n). The 10-21 "Q = a²" was a slip. The perceived horizon *is* v6's hole.
- **Three open questions turn out to be one sign.** These three are the same choice:
  - v6's "circular or hyperbolic turns";
  - PIF's two mirrors (fold S⁺ vs Geocosmos S⁻);
  - expansive vs compressive perceived distance.
  
  Round substrate = S⁺ = hole at +Q = expansive. Hyperbolic = S⁻ = hole at −Q = compressive. Exactly, Omega_hyp = 1/(1 + F(−m)).
- **Two real conflicts, both polarity.**
  - v6 §6 makes a finite substrate into an infinite chart. PIF's bubble and C8 ("finite map of infinite substrate") go the other way.
  - v6's vessel has finite loop group ℤ₁₇₂₉, so it must be spherical (round). A round substrate cannot satisfy C8 as written.
  
  This is tUrUq's call. I do not assign polarity.
- **New prediction, tested today, did not reproduce.**
  - Pre-registered test: does the local log-slope of perceived distance show a curvature sign (rising for round, falling for hyperbolic, or crossing 1 for both)? Run on the corpus's 25 usable distance series, 0.4 m to 4.8 km.
  - **All three versions are dead.** The slopes sit at about 1.1 to 1.2 at every range and fall slightly with distance.
  - A plain power law beats both pole laws in 8 of 8 far series.
  - So v6's round chart law does not show up in perceived distance at any scale these data reach.
- **Two-observer "shared point".** A substrate-preserving inversion that swaps two observers has R² = |PA|·|PB|. That is PIF C7's geometric mean R = √(r_locus·r_object), now forced by geometry instead of chosen. Only its mirror-plane limit carries one observer's hole to the other's. For opposite observers that mirror is both their balance circles.
- **Lens order matters for the locus.** On every L(8,q) the hole is an image of the perceiver ("you are your own hole"). On L(9,2) and L(1729,12) it never is. This is a geometric reason that favours L(9,2), and a candidate answer to PIF §08's "what individuates a locus".

## 1. Pre-registered tests (written before running)

**Bridges (exact, sympy / Fraction / mpmath dps 40) — `pif-bridges_v1.0_11-09-2026.py`.** Each is dead on one failure.
- BR1: v6 Omega = Q²/(Q²+d²) = (Q−n)/Q = 1/(1+F), with n/Q = sin²(θ/2), gives 1/Omega = 2/(1+cos θ) (PIF focus-snapshot scale) and, with θ = 90° − e, 1/Omega = 2/(1+sin e) (PIF moon law). Horizon e = 0 must land on n = Q/2, F = 1.
- BR2: PIF moon family M(e) = (a+h)/(a sin e + h) equals 1 + F for some σ(e) in [0, 1), with F at the horizon = a/h. Dead if no such σ exists.
- BR3: PIF bubble law d' = a·d/(a+d) is the inverse of v6's axial chart D = Q·F(n) with a = Q (both lengths). Dead if it needs a = Q² or any other power.
- BR4: PIF focus shift (Möbius between snapshots) is v6's re-chart z → (z+τ)/(1−τz), τ = tan(α/2): rotating the visual sphere by α and re-projecting from the new antipode of focus must agree with the formula (60 random points, error < 1e−25). Fixated target goes to scale 1.
- BR5: Reading B (physical direction, image distance) is not conformal (radial/tangential ≠ 1) and Reading A is. Dead if B is conformal.
- BR6: Curvature sign. Hyperbolic (Poincaré disc radius Q) has Omega = 1/(1−G), G = (y/Q)²; sphere has 1/(1+F). Claim: the hyperbolic case is the fold line read on its negative side, Omega_hyp = 1/(1 + F(−m)) with G = S⁻(m) = m/(Q+m). Leaks: +4πF/(1+F) (sphere), −4πG/(1−G) (hyperbolic). Chart radii Q·tan(s/Q) vs Q·tanh(s/Q). Dead if any identity fails.
- BR7: Two observers. A substrate-preserving inversion that swaps observers A and B exists, its centre P is on line AB outside the sphere, and R² = |PA|·|PB| = power of P (PIF C7: R = √(r_locus·r_object)). Only its limit (P → ∞, reflection in the bisector plane) sends A's hole to B's hole. For antipodal A, B the fixed circle is both observers' balance circle (Omega = 1/2, F = 1). Dead if any fails.

**New data test (curvature sign of perceived distance) — `pif-curvature-sign-test_v1.0_11-09-2026.py`.**
Data: `~/HaveMindHive/seeing-q-distance-data_v2.0_10-30-2026.csv` (48 series, 12 studies, 0.4 m to 4.8 km; already in the corpus, never fitted with a pole-type law). Per series: average ln(perceived) at each distinct physical distance; keep series with ≥ 3 distinct distances; local log-slope s = Δln d'/Δln D between neighbours, placed at the geometric-mean distance. The log-slope does not depend on the overall level of over/underestimation, so method bias cancels.
- Circular (v6 as written: round substrate, perceived = chart, d' = c·Q·tan(D/Q)): every slope ≥ 1 and rising with D. **Dead** if a majority of kept series have mean slope < 1, or if the pooled Spearman(slope, ln D) is ≤ 0.
- Hyperbolic (d' = c·Q·tanh(D/Q), the PIF bubble side): slopes ≤ 1 and falling. **Dead** if a majority of kept series have mean slope > 1, or if the pooled Spearman(slope, ln D) is ≥ 0.
- Two-sided ([1 = −1]: hyperbolic/S⁻ near, circular/S⁺ far, slope rising through 1). **Dead** unless all three hold: median slope for D_mid < 20 m is < 1; median slope for D_mid > 70 m is > 1; pooled Spearman(slope, ln D) > 0 with p < 0.05.
- Genericness, stated now: this test sorts "pole-type" (any expansive law with a pole: tan, x/(1−x)) from "horizon-type" (tanh, x/(1+x)). It cannot single out tan from the Möbius fold. Methods differ by range (near = walking/matching, far = verbal), which confounds the pooled trend; the within-series trend is reported separately for that reason.
- Sanity re-run: the Holway & Boring 1940 points already digitized in the corpus are refitted with model A (2/(1+sin e), as 1/(1+sin e) relative to horizon) and B (free r = F at horizon); must reproduce the 10-30 numbers (r ≈ 0.847).

(BR8 and BR9 were added after the pre-registration above, as further exact checks. They are not data tests.)

## 2. The table: every PIF open item / claim / prediction against v6 + round 1

R = resolved, A = advanced, C = conflict, U = unaffected.

| # | PIF item (source) | Status | What v6 / round 1 does, concretely |
|---|---|---|---|
| 1 | Focus-snapshot scale 2/(1+cos θ) (FR v3 §C3) | **R** | = 1/Omega = 1 + F with n/Q = sin²(θ/2) (BR1). The focus is v6's observer; the point behind the head is v6's hole. |
| 2 | Focus shift = Möbius map, cross-ratio only (FR v3 §C3) | **R** | Explicit: z → (z − τ)/(1 + τz), τ = tan(α/2); 194 random points < 1e−25 (BR4). The fixated target goes to scale 1. |
| 3 | Zenith-centred moon law 2/(1+sin e) (FR v3 §C2) | **R** | Same map with θ = 90° − e (BR1). Horizon = balance (F = 1, Omega = 1/2); nadir = hole. |
| 4 | Moon behind atmosphere M(e) = (a+h)/(a sin e + h); a = h "a choice" (FR v3 §C4) | **A** | M = 1 + F with σ = (r/(1+r))(1 − sin e), F at horizon = a/h (BR2). a = h now reads "the horizon sits on the balance circle". 10-30 fitted r = 0.847 means F_horizon = 0.847 (re-run reproduces). Still a choice, now with a meaning. |
| 5 | Moon-elevation test go/hold (FR v3 §F4) | U | Already run 10-30 (fits Holway & Boring at 30°, sits low above 60°). v6 adds no data. Re-run: model A RMS 0.0755, B r = 0.847. |
| 6 | What a is; Q = a or a² (FR v3 §D, root-error review #3) | **R** (unit), A (meaning) | a = Q, a length: d' = a·d/(a+d) ⇔ d = Q·F(d') with Q = a; Q = a² fails (BR3). Meaning: a is the observer-to-hole distance, and the perceived horizon is v6's hole. Its size per scene stays open. This also answers v6 §10 Q4 for the perception chart: Q is a distance. |
| 7 | Reading A vs B (FR v3 §F1) | **A** | Reading A (image) is conformal. Reading B has radial/tangential = a/(a+d) ≠ 1 (BR5). Every v6 theorem (one scalar Omega, Möbius re-chart, leak = curvature) needs conformal, so internal consistency leans A. Not resolved: the atmosphere route (item 4) is B-type and reaches the same curve. |
| 8 | Two spheres at once: body axis-up + gaze snapshot (FR v3 §F3) | **A** | Both are the same Omega law with a different observer point. Going from the body chart to the gaze chart is one v6 re-chart, α = the gaze's angle from zenith. They are two charts of one substrate, linked exactly. "At once or alternating" stays his call. |
| 9 | "We head where we face" (motion), unmodelled (FR v3 §D) | **A** | v6 moving-perceiver theorem: the target cell → Omega = 1 on arrival, cells behind compress, the hole stays πQ/2 away, the old hole unfolds as sin²(α/2). Heading = a sequence of re-charts. |
| 10 | Direction dependence (a+d)/√(a²+d²), √2 at d = a (spatial restart) | U | v6 does not touch it. |
| 11 | Local c, withdrawn 10-21; 10-30 "c in perceived space = cQ²/(Q+d)²" | U | v6 also withdraws c(L). Omega is a conformal (coordinate) factor; the chart speed c/Omega = c(1+F) is the same kind of coordinate speed that was withdrawn. The 10-30 line should carry the same label. |
| 12 | Two-mirror model: Geocosmos = S⁻, fold = S⁺ (two-mirror §1-2) | **A** | S⁺ = round substrate, K = +4/Q², hole at +Q, chart y = Q tan(s/Q). S⁻ = hyperbolic, K = −4/Q², hole at −Q (vertex of the other sheet), y = Q tanh(s/Q). Omega_hyp = 1/(1+F(−m)) = (Q+m)/Q (BR6). The two mirrors are the two curvature signs, which are the two sides of the observer on the line. |
| 13 | Polarity: which side is perceived (two-mirror §3; memory "polarity his call") | **C** | v6 §6: finite substrate → infinite chart (expansive; hole at chart infinity). PIF bubble: infinite physical → finite perceived (horizon a). It is one involution read in opposite directions. **tUrUq's call.** |
| 14 | C8 "finite map of infinite substrate" (whitepaper) | **C** | v6's vessel has finite loop group ℤ₁₇₂₉. A closed 3-space with a finite loop group is spherical (elliptization), so the substrate is finite and its chart infinite, the reverse of C8. C8 holds as written only for a hyperbolic substrate, which cannot be a lens space. The options are listed in §5. |
| 15 | (v6 §10 Q2) circular vs hyperbolic, as it lands in PIF | **A** | For the substrate, finite loop group forces circular. Angles of regard (moon, focus) are circular by nature, since directions form a sphere. Only perceived *distance* can carry the hyperbolic side (S⁻). |
| 16 | Shared now: d and Q−d share the now; shared-now ellipsoid; "shared point" (two-mirror §6, FR v1) | **A** | For opposite observers a point at height n from A is at Q − n from B, so F_B = 1/F_A: each sees the other's mirror, the 10-21 d ↔ Q−d symmetry. In general: a substrate-preserving inversion swapping A and B exists for every centre P on line AB outside the sphere, with R² = \|PA\|·\|PB\|. It never sends A's hole to B's hole (40/40); only the mirror plane (P → ∞) does. For opposite observers that mirror's fixed circle is both balance circles (BR7). |
| 17 | C7: inversion radius R = √(r_locus·r_object) (calculations/addendum) | **A** | Forced: it is the radius of the sphere-preserving inversion that swaps locus and object (BR7). Before this it was chosen as a log-space midpoint. |
| 18 | Future/past infinity are one point (calc 08-23); third-way circle: infinite distance at S = −1 | **R** | Identical to v6 §1.6: σ → F sends σ = ∞ to −1 and the balance to +1, harmonic cross-ratio −1 (round 1, A8). "Reach the old hole and the new hole is where you started" is the same closure. |
| 19 | 4/Q thickness of now (two-mirror §2) | **A** | Same constant as v6's leak step per unit height, 4π/Q = π·(4/Q), and the void gap Q·4/(Q²−1) → 4. Generic (any sphere), not 1729-specific. |
| 20 | Past-Q continuation: R1/R2/third way; windings need four mirrors (two-mirror §8-9, FR v2) | A (picture) | The lens space supplies the windings as deck moves. Past the hole is one of the 1728 bent copies (map-failure T7). Not built as an age rule. |
| 21 | Seeing-Q: far space judged *longer*; "look at the expansive side" (optics 10-30) | **C** (with data) | v6's round chart is the expansive side, so it was tested (§3). All three pre-registered versions are dead. Power beats pole laws 8/8. Expansion is there (slope ~1.2), but it has no curvature signature. |
| 22 | Test 1 (Norman 2024): INV vs POW vs FOLD | U | v6's laws fall in the same two families (tanh ≈ INV, tan ≈ FOLD). Same 7-point data, nothing new. |
| 23 | §08 Q1: what individuates a locus; do only some geometries admit an inversion centre? | **A** | On L(8,q), for every q, the antipodal map is a deck move: the perceiver's hole is an image of the perceiver. On L(9,2) and L(1729,12) it never is (BR9). Candidate criterion: a locus needs a hole that is not itself. This supports v6's L(9,2) recommendation. |
| 24 | §08 Q2: combination / decombination | U | Charts compose as Möbius maps (already known 10-21). Nothing new. |
| 25 | §08 Q3-Q6: body illusion, as-if gap, irreversibility, basal cognition | U | Not touched. (Item 31 is a gaze protocol, not a body-illusion one.) |
| 26 | Whitepaper §3.3: C1 vs C6 null-cone collision | **A** | v6 takes move (c): the locus-dependent piece is the dilatation Omega = 1/(1+F), and the null cones are untouched. It drops the varying c (move b). |
| 27 | Whitepaper §3.3: "which compactification/covering?" | A (partial) | Spatial substrate specified: S³ / ℤ₁₇₂₉ (or L(9,2)). Spacetime still unspecified. |
| 28 | Whitepaper §3.3 (d): relocate the empirical content (Harlow–Numasawa) | **A** | v6 §7 puts it in wrapping-loop phase steps (45°, 0.20821°, 0.026027°). A static substrate gives no lab shear. |
| 29 | Distance duality, GW170817, isotropy of c, wide-binary γ, CMB EE | U | v6 makes no statement. |
| 30 | Hubble exponent slip, clock tests | U | Not touched. |
| 31 | Closure-defect leak as a PIF test (asked) | **A** | New: a closed loop of focus shifts returns rotated about the start focus by the enclosed solid angle, the v6 leak (BR8, 20/20 triangles exact). See prediction P2. |
| 32 | 1729 not magic; fit Q freely (tUrUq 10-21) | U | Consistent. In v6, Q (a length) and 1729 (a count of addresses) are separate symbols. |

**Counts: 5 resolved (1, 2, 3, 6, 18), 15 advanced, 3 conflict (13, 14, 21), 9 unaffected.**

## 3. Results of the new data test (pre-registered in §1)

Data: 25 series with at least 3 distinct distances; 149 local log-slopes; 0.4 m to 4.8 km.

| quantity | value |
|---|---|
| series with mean slope < 1 / > 1 | 3 / 22 |
| pooled Spearman(slope, ln D) | −0.200, p = 0.0143 |
| median slope, D < 20 m (n = 107) | 1.138 |
| median slope, D > 70 m (n = 23) | 1.226 |
| within-series trend, rising / falling | 6 / 19 (sign test p = 0.0146) |

Verdicts against the pre-registered rules:
- **Circular-only: dead.** The pooled trend is negative.
- **Hyperbolic-only: dead.** 22 of 25 series have slope > 1.
- **Two-sided: dead.** The near median is above 1.

Post-hoc checks, labelled as such:
- **Dropping the 7 pictorial (VR) Houck series**, which hold most of the slopes: 15 of 18 series are still > 1. The trend becomes +0.183 but is not significant (p = 0.148). The near median is 1.066, so the two-sided version still fails.
- **Far-series shape fits**, level fitted out, two parameters each: a plain power law has the lowest error in **8 of 8**.
  - Round law Q tan(D/Q): it puts its pole 1.5 to 2.5 × the farthest target in each scene. That looks like the fit chasing the scene's edge, not a scale in perception.
  - Hyperbolic tanh law: worst in every Daum series.
- **Method confound**, visible in the log: blind walking has median slope 0.987; verbal methods 1.03 to 1.49. Most of the expansion lives in verbal estimates.

PySR was not used. The largest far series has 6 points, so a symbolic search would only overfit, and the bridges are pure algebra.

## 4. What is now FORMAL (exact, `pif-bridges`)

1. 1/Omega = 1 + F = 2/(1+cos θ) = 2/(1+sin e). Horizon n = Q/2, zenith n = 0, nadir = hole (BR1).
2. PIF's atmosphere moon family = 1 + F, with F at the horizon = a/h (BR2).
3. PIF bubble d' = a·d/(a+d) = inverse of v6 axial D = Q·F(n), with Q = a a length (BR3).
4. Focus shift = z → (z − τ)/(1 + τz), τ = tan(α/2) (BR4).
5. Reading A is conformal and Reading B is not, ratio a/(a+d) (BR5).
6. Curvature sign = side of the line. Round: Omega = 1/(1+F), leak +4πF/(1+F), y = Q tan(s/Q). Hyperbolic: Omega = 1/(1+F(−m)) = (Q+m)/Q, leak −4πG/(1−G), y = Q tanh(s/Q). Hole at +Q vs −Q (BR6).
7. Swap inversion of two observers: R² = |PA|·|PB| = power of P, substrate preserved; only the mirror plane carries hole to hole (BR7).
8. Focus-loop holonomy = enclosed solid angle (BR8).
9. L(8,q): hole = an image of the perceiver; L(9,2), L(1729,12): never (BR9).

## 5. What stays a picture, and the calls for tUrUq

- **Polarity (items 13 and 14).** Which side of the involution is perceived? The options:
  - (a) v6 as written: finite round substrate, infinite chart. C8 flips to "infinite map of a finite substrate".
  - (b) PIF as written: infinite substrate, finite chart. This needs the hyperbolic side, and the vessel then cannot be a lens space.
  - (c) Both: the substrate is round (lens space) and the perceiver's own operation is the S⁻ (hyperbolic, bubble) side. This is the [1 = −1] option, but the distance data in §3 show no curvature of either sign, so (c) has no data support yet either.
- **Reading A.** It is recommended on internal consistency (BR5), not on data.
- **L(9,2).** BR9 adds a second reason to prefer it: on L(8,q) every perceiver is its own hole.
- **Whether the horizon is exactly the balance circle (a = h).** The data fit F_horizon = 0.847, which is close to but not exactly the balance value 1.

## 6. New predictions (kill test stated first)

- **P1, tested today: curvature sign of perceived distance.** Kill tests in §1. **Result: dead in all three forms** (§3). What would test it properly: per-observer data, one method (blind walking or one verbal protocol), at least 6 distances from 2 m to 2 km in one scene. The 10-30 field protocol (`seeing-q-field-protocol_v1.0_10-30-2026.md`) can carry this if the distance list is widened.
- **P2, data needed: the focus-loop leak.**
  - *Kill test, stated first:* if, after head-fixed gaze traces a closed loop at eccentricity θ, the perceived orientation of the fixated line shows no residual that grows with 2π(1−cos θ), the reading "focus shifts transport the frame" is dead. The leak then stays substrate-only, which supports PIF's own reading that focus change is a jump between snapshots.
  - Size if alive: 21.71° for a 20° circle (BR8). Everyday experience suggests no tilt that large, so I expect the kill.
  - Note: the eye's own movement rules are known to keep its physical twist path-independent (recalled, verify before citing). Any residual would have to be perceptual.
  - Data needed: gaze-loop / perceived-vertical studies. None are in the corpus.
- **P3, data needed: horizon on the balance circle.** If the zenith moon is measured at a ratio clearly different from 1/(1 + F_horizon) once F_horizon is fixed from the 0-30° data, the balance reading is dead. This re-uses the 10-21 pre-registration (a = h ⇔ F_horizon = 1). The current fit (0.847) predicts a zenith/horizon ratio of 1/1.847. Zenith data exist in two studies only (optics 10-30).

## 7. What PIF should do next

1. Put tUrUq's three calls first: polarity (§5 a/b/c), Reading A, and L(9,2).
2. Correct the PIF record: Q = a, a length. Strike "Q = a²". Label the 10-30 "c in perceived space" as a coordinate speed.
3. Adopt the explicit focus-shift formula and v6's moving-perceiver theorem as the model of "heading where we face".
4. Build v6 §6's two-observer version on the BR7 family, with the mirror member as tUrUq's "shared point".
5. Stop expecting far-range data to show a curvature pole. The corpus shows a flat log-slope of about 1.2 in verbal estimates. Get one-method, wide-range, per-observer data before fitting Q again.
