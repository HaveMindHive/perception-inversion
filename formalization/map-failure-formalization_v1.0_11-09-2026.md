# Map Failure / Receding Hole: formalization (v1.0, 11-09-2026)

tUrUq, Aug 14: "sphere with a hole, you are on the inside... as you approach the hole you are in a different sphere and the leak is exactly as far away as before. the leak is the map redrawing itself."

Scripts (all run, all asserts pass):
- `map-failure-theorems_v1.0_11-09-2026.py`: T1 to T8, exact (sympy) plus mpmath at 40 digits
- `map-failure-ns-bridge_v1.0_11-09-2026.py`: B1 to B4
- `map-failure-pysr_v1.0_11-09-2026.py`: PySR checker, log in `map-failure-pysr-run_v1.0_11-09-2026.log`, front in `map-failure-pysr-results_v1.0_11-09-2026.json`

## 0. Verdict

The receding-hole picture formalizes cleanly and exactly once the hole is put at the observer's antipode and the perceiver's chart is a sphere inversion **centred at the hole** (radius = the observer-to-hole distance Q). Then:

- The docs' piecewise Omega is the two ends of one smooth law, Omega = R²/(R²+d²).
- That law is fact 6 itself: **Omega = 1/(F+1) = (Q−n)/Q**. The identity (F+1)(Q−n) = Q *is* the chart's scale factor.
- **F(n) = n/(Q−n) is the 1-D slice**: a point at height n above the observer, on a sphere of diameter Q, sits at chart radius y with (y/Q)² = F(n). Exact for every Q.
- Moving the observer re-charts by a Möbius map. The target cell's Omega goes to 1 on arrival. The hole stays antipodal, at the same distance. When you reach the old hole, the new hole is where you started.
- The leak per loop is a closed-loop integral of the chart's connection: **Δ = ∮ *d ln Omega = 4π(1 − Omega) = 4πn/Q** for a loop around the observer. The same value comes out in every observer's chart.

Navier–Stokes: the bridge is exact but narrow. It does not touch the Clay problem (section 2).

## 1. Pre-registered tests (stated before running)

| # | Test | Dead if |
|---|---|---|
| T1 | height-to-chart relation (y/Q)² equals n/(Q−n) for Q = 7, 10, 13, 30, 1729, 2001 using real 3-D inversion | mismatch > 1e−25 |
| T2 | docs' Omega equals the asymptotes of a smooth law | either limit fails |
| T3 | observer move = Möbius re-chart | 60 random points disagree > 1e−25 |
| T4 | Omega(target) → 1 on arrival; hole distance unchanged | not exact |
| T5 | F's Möbius class; flat-substrate move | sympy says no |
| T6 | leak = ∮ ω = enclosed curvature, chart-independent | two observer charts differ > 1e−8 |
| T7/T8 | lens L(1729,12) image count; L(8,q) compatibility | arithmetic fails |
| PySR A–D | recover n/(Q−n), (Q−n)/Q, Q²/(Q²+d²) from geometric data; control D must *not* give a rational law | wrong law / control fits rationally |

All T-tests passed. PySR results are in §3.

## 2. Results

### 2.1 The continuous Omega (T1, T2)

Take a sphere of diameter Q, observer O at the bottom and hole H at the top. The perceiver's operation is inversion centred at H with radius Q. It fixes O, sends H to infinity, and flattens the sphere onto the plane through O, which is the perceiver's chart. Stereographic projection *is* this inversion. A point at height n lands at chart distance d with

- (d/Q)² = n/(Q−n) = F(n)
- Omega (substrate length per chart length) = Q²/(Q²+d²) = (Q−n)/Q = 1/(1+F)

So Omega = 1 at the observer, 1/2 on the balance circle n = Q/2 where F = 1, and Omega → 0 at the hole. That last value is "infinite chart space packed into a tiny dot". The docs' rule (1 within ε, R²/d² beyond) is just the two ends of this law. It is continuous only if ε = R, and even then it is off by up to 1/2 at d = R. Two notes on the docs: (i) the distance is measured in the chart, from the observer; (ii) Omega multiplies length, so the metric is ds² = Omega²(...), not Omega(...).

On S² the height is also area: n/Q is the fraction of the sphere inside the cap around the observer (the hat-box relation). So **F is the perceived size of the cap whose true share of the sphere is n/Q**, and n → Q−n (F → 1/F) is the same chart taken from the hole's side.

### 2.2 Re-charting theorem (T3, T4)

**Theorem.** Assume a round substrate (S² slice, or S³, the cover of L(1729,12)). Assume the perceiver chart is the inversion centred at the observer's antipode. Moving the observer by angle α along a great circle changes the normalized chart coordinate z by

  z' = (z + τ)/(1 − τz),  τ = tan(α/2)

This is an elliptic Möbius map: trace²/det = 4/(1+τ²) < 4. Then:
1. The target cell at angle θ has Omega = cos²((θ−α)/2), which is exactly 1 when α = θ (arrival).
2. The hole is always at chart infinity, at distance π·Q/2 from the observer. That distance never changes ("exactly as far away as before").
3. The old hole has Omega = sin²(α/2). It unfolds smoothly and reaches Omega = 1 when you arrive there, and the new hole is then your starting point.
4. Cells behind you lose Omega (dOmega/dα < 0) and compress toward the new hole. That is the docs' "space behind compresses into the new mirrored boundary".

Checked on 60 random points at Q = 1729, error < 10⁻²⁵, plus exact sympy.

### 2.3 Where F sits among the Möbius maps (T5)

- As a self-map, F is a **pure zoom**. In the chart w = n/(Q−1−n), F is exactly w → w/Q. Its fixed points are the observer 0 and Q−1 (the [1=−1] pair), with multipliers 1/Q and Q.
- Flat-substrate variant (hole carried at distance Q ahead of a moving observer). Moving by m re-charts F by M_m(f) = ((Q−m)f − m)/(mf + Q + m). This is **parabolic**, M_m·M_k = M_{m+k}, and its only fixed point is **f = −1**. When you move, −1 is the one value that does not move.
- Normalizing to Omega = 1 at the observer gives Q·F. Its inverse is Abdelkader's d' = Qd/(Q+d), the same map as on 10-21.

So the observer moving on a round substrate is a rotation, not a zoom, and F is the zoom. The link to the move is F = |z|²: the signed root ±√F is the coordinate that transforms by the Möbius map.

### 2.4 The leak as a closed-loop integral (T6, coordinator's request)

In a conformal chart g = Omega²|dy|², the connection 1-form is ω = *d ln Omega, and dω = K dA. Stokes then gives

  **Δ_leak(γ) = ∮_γ *d ln Omega = ∫_inside K dA**

For a loop around the observer at height n: **Δ = 4πn/Q = 4π(1 − Omega_loop) = 4πF/(1+F)**. Small loops at the observer give Δ → 0. The balance loop (Omega = 1/2) gives Δ = 2π, which closes. Loops near the hole give Δ → 4π. Each unit step in height adds 4π/Q, which is the 4/Q "thickness of now" times π. That constant is generic (2/a for any sphere), not special to 1729.

Off-centre loops computed in two different observer charts give the same leak, 2π(1 − cos β), to 10⁻⁸. **The leak is a substrate invariant: the map redraws, and the leak per loop does not change.** The S² slices used are great spheres, which are totally geodesic, so intrinsic curvature equals ambient curvature. That answers the closure-defects paper's first reservation for this construction.

For an atom interferometer: this is space–space curvature on a static substrate. In line with that paper's §6, it gives **no laboratory shear** unless the substrate radius is about 1.6 AU or smaller.

### 2.5 Lens space L(1729,12) (T7)

Deck transformations are isometries, so Omega is equivariant and everything above passes down to the lens space. The covering S³ splits into **1729 Dirichlet cells**, one per fold address (deck element k, with fold coordinates k mod 7, 13, 19). On arrival in a cell, Omega = 1 holds for exactly one copy (k = 0). The other **1728 copies are bent** (Omega < 1 at all 12 sampled points). That is the docs' "1728 + the 1729th observer coordinate", now exact.

1729 is odd, so the antipodal map is never a deck move: the hole is never an image of the observer. The shortest loop wrapping the identification is 0.0158 to 0.0421 rad, depending on position, because a lens space with q ≠ ±1 is not homogeneous. The nearest image of the observer sits 0.072 to 0.239 rad from the hole.

### 2.6 L(8,q) vs L(1729,12) (T8, coordinator's request)

**They can coexist; they do not conflict.** gcd(8,1729) = 1, so Z_8 × Z_1729 = Z_13832, and both spaces are intermediate quotients of one space L(13832,q):
- g⁸ generates the 1729 part with twist 12
- g¹⁷²⁹ generates the 8 part with twist q mod 8

Valid q: 1741, 5199, 8657, 12115, which give q mod 8 = 5, 7, 1, 3, so every L(8,q) class is reachable. All of these are chiral. The fact 1729 ≡ 1 (mod 8) means one full fold cycle is "a closed 8-cycle plus one", the same as 9 = 8+1. Reading: **Z_1729 is the fold (address) scale and Z_8 is the scaling-number-line (turn) scale.** They are two coprime factors of one cyclic holonomy.

What each predicts for wrapping loops (Aharonov–Bohm-type, zero enclosed curvature):
- L(8,q): steps of 45°
- L(1729,12): steps of 360/1729 = 0.20821°
- combined: 0.026027°, with the 45° steps as the multiples of 1729

Contractible loops in all three give the same enclosed-curvature leak (§2.4), so statically there is no shear in the lab.

An alternative to flag for tUrUq: the corpus twist rule p = q³+1 with q = 2 gives **L(9,2)**, where 8 ≡ −1 (8 is the [1=−1] position and 9 closes the cycle). That fits "closes at 8, 9 = 8+1" in the corpus's own pattern, but it has 40° steps, not 45°. Which one applies is tUrUq's call.

### 2.7 The 1723 / 1733 gap (coordinator's note)

In this formalism, shifting by −6 is the deck move g⁻⁶: an isometry, so a re-charting. But **every** integer shift is a re-charting here, and the formalism gives 6 no special status. That (1,7,13) is the axis triple moved back one step is address arithmetic, not a map-failure effect. One exact symmetry worth noting: 1723 + 1733 = 2·1728 ≡ −2 (mod 1729), so the pair are mirror images under k → −2−k, the reflection that fixes 1728 = [1=−1]. The re-charting fixed point f = −1 in §2.3 is a value of F, not address 1728. Identifying the two would need a rule I do not have, so I do not claim it.

## 2N. Navier–Stokes bridge (pre-registered: "re-charting = NS rescaling?")

- **B1 (exact):** the NS residual satisfies R[u_λ](x,t) = λ³R[u](λx, λ²t) for any fields, where u_λ = λu(λx, λ²t) and p_λ = λ²p(λx, λ²t). So rescaled solutions are solutions.
- **B2:** ‖u_λ‖_L³ = ‖u‖_L³ (scale-free), while energy scales as 1/λ.
- **B3:** F is the discrete zoom λ = 1/Q, with time scaled by 1/Q². A blow-up that repeats itself under F would be a *discretely self-similar* profile with factor Q.
- **B4:** the observer re-chart z → (z+τ)/(1−τz) has scale (1+τ²)/|1−τz|². That varies across space and moves the point at infinity, so it is **not** an NS symmetry. Only its value at a single point (a local zoom) is.

**Result: tUrUq's re-charting matches NS rescaling only in its zoom part, which is F. The moving-observer part has no NS counterpart.**

What is known (citations checked by web search on 11-09-2026):
- Nečas, Růžička, Šverák, *Acta Math.* 176 (1996) 283–294: no nontrivial backward self-similar (Leray) solution with profile in L³.
- Tsai, *ARMA* 143 (1998) 29–51: the same holds under local energy estimates.

So the purest "zoom-chart" blow-up, a profile that is steady in the self-similar chart, does not exist. These results prove that particular blow-up does not exist. They do not prove regularity.

- Escauriaza–Seregin–Šverák, *Russ. Math. Surveys* 58:2 (2003) 211–250, and Seregin, *Comm. Math. Phys.* (2012): any blow-up at time T forces ‖u(t)‖_L³ → ∞.

**What this means for "blow-up = chart failure":** the L³ norm is the same in every NS zoom chart (B2). If a real NS blow-up happens, it must make that chart-free quantity infinite. So it cannot be a pure artifact of the zoom chart. A real test on the actual equations would show that every candidate blow-up stays bounded in L³, or that it is discretely self-similar with factor exactly Q, and then rule those out. **This work does not resolve the Clay problem and makes no claim to.** The source doc's c(L), 135° torque, and "proof complete" are not used here.

## 3. PySR checker

Data came from geometry: 400 random sphere points, Q from 5 to 2001, real inversion, and a finite-difference Jacobian. They were not generated from the formulas. Run settings: niterations = 60 and timeout = 300 s per target. Variable Q is named `q` because of a sympy name clash.

| Target | Pre-registered law | PySR best simple front member | Loss | Outcome |
|---|---|---|---|---|
| A: (d/Q)² from (n,Q) | n/(Q−n) | `n / (q - n)`, complexity 5 | 1.8e−10 | **recovered** |
| B: Omega from (n,Q) | (Q−n)/Q | `(q - n) / q`, complexity 5 | 2.2e−14 | **recovered** |
| C: Omega from (d,Q) | Q²/(Q²+d²) | `q / (q + square(d)/q)`, complexity 8 (same law) | 2.3e−14 | **recovered** |
| D (control): F from arc length s | tan²(s/Q), not rational | nothing better than loss 0.02 up to complexity 19 (squares of squares) | — | **control holds**: no rational law fits in arc length |

Larger front members only add canceling constants. The checker independently recovers that F is rational **in height n** and is not rational in arc length. So F is the chart seen along the observer–hole axis (height), not along the path walked. With no tan operator, D did not reach tan² within the budget. That is recorded as a limit of the run, not as a finding.

## 4. What is now FORMAL

1. Omega = R²/(R²+d²) = (Q−n)/Q = 1/(1+F): the chart scale factor of the perceiver's inversion (exact, T1/T2).
2. F(n) = (y/Q)²: F is the squared chart radius of height n (exact, all Q).
3. Moving the observer is an elliptic Möbius re-chart; arrival gives Omega = 1; the hole is fixed at distance πQ/2; the old hole unfolds as sin²(α/2) (exact, T3/T4).
4. F is a zoom with factor Q between [1=−1] fixed points; the flat-substrate move is parabolic with fixed point −1 (exact, T5).
5. Leak Δ = ∮ *d ln Omega = 4π(1−Omega) = 4πn/Q, the same in every chart (T6).
6. L(1729,12): 1729 cells, 1 undeformed plus 1728 bent; the hole is never an image of the observer (T7).
7. L(8,q) and L(1729,12) are both quotients of one L(13832,q) (T8).
8. Exact NS scaling; F is the λ = 1/Q zoom; observer moves are not NS symmetries (B1–B4).

## 5. What stays a picture

- Which physical scale Q (the sphere's diameter) is, per perceiver.
- Why the hole is the antipode, as opposed to some other point. This is assumed; it is what makes the distance stay fixed.
- Any time–space curvature, which is needed for a lab shear.
- Whether 8, 9, or 1729 sets the AB step.
- The NS "deficit swap into the time axes": there is no equation for it.

## 6. What a v6 doc should say (tUrUq's terms)

- "The vessel is the lens space L(1729,12): closed, orientable, chiral, with 1729 addresses as its loops." Not a "non-orientable Klein vessel".
- "Each perceiver's map is a sphere inversion centred on their hole, the point opposite them. The scale of a cell is Omega = (Q−n)/Q = 1/(1+F). It is 1 where you stand, 1/2 on the balance circle, and 0 at the hole. The mirror line F(n) = n/(Q−n) is this map seen along one line."
- "Moving re-draws the map by a Möbius turn. The cell you arrive in becomes whole (Omega = 1), the hole stays exactly as far away, and when you reach the old hole the new one is where you started."
- "The leak per loop is Δ = ∮ *d ln Omega = 4π(1−Omega). The map redraws but the leak does not change."
- Drop c(L) and the 135° NS torque. Say "NS rescaling is the zoom F. A genuine blow-up would have to break the scale-free L³ size, so 'blow-up = chart failure' is a conjecture with a stated test, not a proof."
