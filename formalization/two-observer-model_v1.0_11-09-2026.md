# Two-Observer Model: the shared inversion point (v1.0, 11-09-2026)

tUrUq, 11-09-2026: "i dont think your correct. its a shared point really, between two observers. i would be careful to say only in this, its likely an indication your not getting it right."

Section 1 was written first, before any script was run. Sections 0 and 2 to 6 were filled in after the runs.

Scripts (all run, all asserts pass):
- `two-observer-theorems_v1.0_11-09-2026.py`: W1 to W9 (sympy exact; mpmath 40 digits; numpy loop integrals). Log: `two-observer-theorems-run_v1.0_11-09-2026.log`
- `two-observer-lens_v1.0_11-09-2026.py`: L1 to L3 on L(9,2), L(1729,12), L(8,1), L(8,3). Log: `two-observer-lens-run_v1.0_11-09-2026.log`
- `two-observer-pysr_v1.0_11-09-2026.py`: PySR checker P1 to P4. Log: `two-observer-pysr-run_v1.0_11-09-2026.log`; front: `two-observer-pysr-results_v1.0_11-09-2026.json`

## 0. Verdict

**tUrUq was right: the round-1 construction was a special case.** "Centred on the hole" is what the two-observer model gives when the second observer stands exactly at the first one's antipode. Rebuilt with two observers A and B at any positions, the construction that passes all four criteria is the **pair pencil**, which is the same two-mirror construction as on 10-21, now placed on the sphere:

- **Each observer's hole is the other observer.** A's chart is the inversion centred at B with radius |AB|; B's chart is the inversion centred at A. Neither one owns the inversion point; it belongs to the pair.
- **The mirror ratio is F_AB(X) = |XA|²/|XB|².** When B is antipodal this is exactly n/(Q−n), and A's scale is exactly (Q−n)/Q. Round 1 comes back unchanged.
- **The shared set is the mirror F_AB = 1**, the circle equidistant from A and B (the "now" of the pair). **A single chart is undistorted (Ω = 1) at both observers at once exactly when its inversion centre sits on that mirror.** That is the literal shared point: only a point of the mirror can serve both observers as their common hole.
- **Two mirrors of the pair compose to the S⁺ flow.** Ratios Q^(1/4) and Q^(−1/4) give a flow fixing A and B with multipliers 1/Q and Q. On the 1-D line with A = 0 and B = Q−1 the composition is exactly S⁺(x) = x/(Q−x), and the mirror is exactly x → Q−1−x at (Q−1)/2 (at Q = 8 this is the octal fold x → 7−x).
- **The leak is shared.** Around the circle F_AB = F it is 2π[1 + (F−1)/√(F² − 2F cos θ + 1)]. A and B read complementary halves (they sum to 4π) and the same holonomy (mod 4π). On the mirror both read exactly 2π for every pair.
- **Substrate:** in every lens space L(p,q) with p ≥ 2, two observers are **never more than a quarter turn (π/2) apart**. This is exact. So the round-1 antipodal pair never occurs between two observers in the vessel, and the general two-observer construction is the one the vessel actually needs.

What does not hold: the "hole stays exactly as far away" property holds in the chart (the partner is always at chart infinity and the mirror always at |u| = 1, for every pair). In substrate distance it holds only for the antipodal pair or when the pair moves together.

## 1. Pre-registered tests (written BEFORE running)

Setup. Substrate = round sphere of diameter Q (great S² slice of S³). Observers A, B at ARBITRARY points, separation angle θ (θ = π is the antipodal case of round 1). Round-1 reference: A's chart = inversion centred at A's antipode, radius Q; F(n) = n/(Q−n) = (y/Q)², Ω = (Q−n)/Q, leak 4πn/Q.

Candidate constructions for "the shared point":
- **C1 / P, the pair pencil (two-mirror):** A and B are the two limit points of the Apollonian family |XA|/|XB| = k. A's chart = inversion centred at B with radius |AB| (B is A's hole; A is B's hole). Pair mirror ratio F_AB(X) = |XA|²/|XB|². Shared set = the k = 1 member (perpendicular bisector = the mirror).
- **C2, fixed points of the composed chart change** between A's round-1 chart and B's round-1 chart.
- **C3, the mirror alone** (bisector great circle).
- **C5, a common hole:** one inversion centred at a point H with Ω = 1 at A and at B simultaneously.

Each candidate is scored on (a) reduces to round 1 when B is antipodal, (b) symmetric in A and B, (c) keeps the [1=−1] fixed-point structure (two fixed points with multipliers 1/Q and Q), (d) the hole stays as far away when an observer moves.

| # | Test | Dead if |
|---|---|---|
| W1 | Pair chart from B (radius |AB|) gives (|Y−A|/|AB|)² = F_AB and Ω_A = |XB|²/|AB|², for random A, B, Q in {7, 13, 1729, 2001}, mp 40 digits; antipodal case gives back n/(Q−n) and (Q−n)/Q | any mismatch > 1e−25 |
| W2 | Inversion in the Apollonian sphere of ratio k preserves the substrate sphere, swaps A and B, and sends F → k⁴/F; k = 1 (the mirror) sends F → 1/F | mismatch > 1e−25 |
| W3 | Two Apollonian mirrors with ratios Q^(1/4), Q^(−1/4) compose to a Möbius map of the sphere fixing A and B with chart multipliers 1/Q at A and Q at B (product 1), for non-antipodal A, B | multipliers off, or extra fixed points |
| W4 | 1-D slice: dipole 0 and Q−1, two Apollonian point-pair inversions with the same ratios compose to exactly S⁺(x) = x/(Q−x); mirror at (Q−1)/2 (sympy, exact) | sympy does not simplify to 0 |
| W5 | The two CHART inversions (centred at A and at B, radius |AB|) compose to an elliptic map of order 3, NOT the S⁺ flow | (inv_A∘inv_B)³ ≠ id, or it is hyperbolic |
| W6 | C2 is ill-defined at the antipodal case (two different valid answers) | a unique answer exists |
| W7 | C5: Ω_A = Ω_B = 1 in one inversion chart ⇔ H on the mirror F_AB = 1. The far common hole H* has |H*A| = Q·cos(θ/4) → Q as θ → 0 (round 1 as the coincident limit) | equivalence fails, or distance formula fails |
| W8 | Product of the two scales: Ω_A·F_AB = Ω_B for all pairs; Ω_A + Ω_B = 1 ONLY when antipodal (Thales); the 10-21 lag d(Q−d)/(cQ) = (Q/c)·Ω_A·Ω_B (antipodal) | identity fails, or Ω_A + Ω_B = 1 holds off-antipodal |
| W9 | Leak around the Apollonian circle F_AB = F, computed by loop integral of ⋆d ln Ω in A's chart: leak_A = 2π[1 + (F−1)/√(F² − 2F cos θ + 1)]. Same oriented loop in B's chart: leak_A + leak_B = 4π, and the signed integrals agree mod 4π. Mirror (F = 1): 2π for every θ. θ = π: 4πF/(1+F) (round 1) | any of these off by > 1e−8 |
| L1 | L(9,2), L(1729,12), L(8,q): an observer and its image g^k x are antipodal only in L(8,q) (k = 4); never in odd p | an odd-p antipodal image exists |
| L2 | Sampled diameter of each lens space (max over pairs of the nearest-lift separation) is < π, so no two observers in the substrate are ever antipodal | sampled diameter reaches π |
| L3 | The walls of an observer's cell (Dirichlet domain) are the shared mirrors F = 1 between it and its images: every sampled wall point is equidistant from two images (k, k′) and the wall deck elements are listed in fold coordinates | a sampled boundary point is not on a bisector |

PySR checker (data from geometry: real inversions, finite-difference Jacobians, numerical loop integrals; not from the formulas):
- **P1:** leak_A/(2π) from (F, c = cos θ). Pass if the front has 1 + (F−1)/√(F² − 2Fc + 1) (any equal form) with loss < 1e−10.
- **P2:** F_AB from (Ω_A, Ω_B). Pass if Ω_B/Ω_A.
- **P3 (control, must fail):** Ω_A from (F, c). Off the antipodal case Ω_A is NOT a function of (F, θ) (it varies along each Apollonian circle). Control holds if the best loss stays > 1e−3 × var(Ω_A).
- **P4:** 1-D: composed two-mirror map from (x, Q) (numerical inversions, dipole 0 and Q−1, ratios Q^(±1/4)). Pass if x/(Q−x).
- Bounds: niterations ≤ 100, timeout 300 s per target.

All W-tests and L-tests passed. PySR: P2 and P4 recovered, the P3 control held, P1 was not recovered within budget (§2.6).

## 2. Results

### 2.1 Scorecard of the candidate constructions

| Construction | (a) round 1 when B antipodal | (b) symmetric in A, B | (c) [1=−1] fixed points, multipliers 1/Q, Q | (d) hole stays as far away |
|---|---|---|---|---|
| **P, pair pencil** (each one's hole is the other; mirror F_AB = 1; two mirrors compose to the flow) | **yes, exact** (W1) | **yes**: swap = inversion in the mirror, F → 1/F (W2) | **yes**: fixed points A, B, multipliers 1/Q, Q (W3); 1-D = S⁺ exactly (W4) | **in the chart, yes** (partner at ∞, mirror at \|u\| = 1 for every pair). In substrate distance only if antipodal or the pair moves together |
| C2, fixed points of the composed round-1 charts | **no**: not unique at the antipodal case (W6) | yes | **no**: elliptic, e^(±iα) | n/a |
| C3, the mirror alone | yes (it is the balance circle n = Q/2) | yes | only through its limit points A, B (= part of P) | yes (it is the k = 1 member of P) |
| C5, one common hole on the mirror | **no**: gives an equator point, not the antipode. Round 1 comes back instead as the **coincident** limit B → A (W7) | yes | no (A, B are on the fixed circle but not singled out) | yes for a rigid pair: \|HA\| = \|HB\| = Q cos(θ/4) |
| The two CHART inversions composed (centres A, B, radius \|AB\|) | — | yes | **no**: order-3 elliptic (120°), for every pair, antipodal included (W5) | — |

**Choice: P, the pair pencil.** C3 and C5 are pieces of it: the mirror is P's k = 1 member, and the common holes of C5 are exactly the points of P's mirror.

### 2.2 The pair pencil (W1, W2, W8)

Sphere of diameter Q; A, B anywhere, separation angle θ; D = |AB|.

- A's chart Y = inversion centred at B, radius D. It fixes A and sends B to infinity. Then (|Y−A|/D)² = F_AB(X) = |XA|²/|XB|², and A's scale is Ω_A(X) = |XB|²/D². B's chart is the same with A and B swapped. Checked at Q = 7, 13, 1729, 2001 on random pairs (error < 10⁻²⁵ and < 10⁻¹⁵ respectively).
- Antipodal B (B at height Q above A): F_AB = n/(Q−n) and Ω_A = (Q−n)/Q. **This is round 1 exactly**, so round 1 is the antipodal member of the pair model.
- Every Apollonian inversion (the sphere |XA| = k|XB|) preserves the substrate sphere, swaps A ↔ B, and sends F → k⁴/F. The mirror (k = 1, the perpendicular bisector) sends F → 1/F. **The round-1 swap n → Q−n (F → 1/F) is the A ↔ B swap of the pair.**
- **Ω_A · F_AB = Ω_B for every pair.** The identity Ω_A + Ω_B = 1, which is the round-1 fact (F+1)(Q−n) = Q, holds **only** for the antipodal pair. It is Thales' theorem: the angle AXB is 90° exactly when AB is a diameter. Off the antipodal case it misses by up to 0.139 in the sample.

### 2.3 Link to the 10-21 two-mirror model (W3, W4, W8)

- **The two-mirror construction is the pair pencil.** Two Apollonian mirrors of the pair with ratios Q^(1/4) then Q^(−1/4) compose to a hyperbolic flow fixing A and B. Its multiplier is 1/Q at A and Q at B, with no rotation. This holds on the sphere for non-antipodal pairs at Q = 7, 30, 1729. These are exactly the 10-21 ratios and multipliers.
- **On the 1-D line** with the dipole at 0 and Q−1, the same two mirrors compose to **S⁺(x) = x/(Q−x) exactly** (sympy). The mirror (k = 1) is x → Q−1−x, whose fixed point is **(Q−1)/2**. At Q = 8 it is the octal fold x → 7−x.
- **"Perceivers at d and Q−d share the now":** for the antipodal pair the 10-21 lag is **d(Q−d)/(cQ) = (Q/c)·Ω_A·Ω_B**, the product of the two observers' scales (exact, sympy). It is symmetric under A ↔ B, so an event at d from A (hence Q−d from B) has the same lag for both. In the pair model the shared now is automatic.
- **One-cell offset:** on the sphere the partner sits at the hole (height Q), and the balance is at Q/2. On the 10-21 line the partner sits at the fixed point Q−1 of F, and the mirror is at (Q−1)/2. They differ by one cell. Putting B at the [1=−1] cell Q−1 gives 10-21; putting B at the hole Q gives round 1.
- **F versus the flow coordinate:** on the sphere, F_AB is the **square** of the pair's Möbius coordinate u (F = |u|²). The S⁺ flow acts on u (u → u/Q), so it moves F by Q²: F → F/Q² (W3). On the line the flow acts on x itself. The same formula n/(Q−n) therefore plays two roles: the squared chart radius on the sphere, and the flow on the line. Round 1 noted this already: the signed root ±√F is the coordinate the Möbius maps act on.
- **The observers' own chart inversions do not give S⁺.** Inversion at B, radius |AB|, followed by inversion at A, radius |AB|, is an order-3 rotation (120°) for every pair (W5). The flow comes from two mirrors **between** the observers, not from the two charts.

### 2.4 The shared point (W7)

A chart given by inversion at a point H of the sphere, with radius r, has scale Ω(X) = |XH|²/r². Asking for Ω = 1 at A and at B at once forces |HA| = |HB| = r, so **H lies on the pair's mirror**. Every point of the mirror works, and nothing off it does. With H on the mirror, the undistorted set is a circle through both observers, where round 1 had a single point.

The canonical choice is the far point H*, the midpoint of the long arc from A to B. Its distance is |H*A| = |H*B| = **Q cos(θ/4)**.
- θ → 0 (the observers coincide): Q, the antipode. Round 1 again.
- θ = π (antipodal): Q/√2, and every equator point qualifies.

So round 1 is recovered twice: as the antipodal pair (B at A's hole) and as the coincident pair (shared hole at the far point). Both put the hole at A's antipode.

### 2.5 The leak in the two-observer model (W9)

The loop is the Apollonian circle F_AB = F. The leak is computed as the closed integral of ⋆d ln Ω, as in round 1, using the chart's own Ω:

  **leak_A(F, θ) = 2π [1 + (F−1)/√(F² − 2F cos θ + 1)]**

The worst error against the numerical loop integral is 5×10⁻¹⁵ (θ = 0.4 to π, F = 0.05 to 30).
- **θ = π:** 4πF/(1+F) = 4πn/Q, the round-1 value.
- **Mirror, F = 1:** 2π for **every** θ. The pair's now always encloses exactly half the curvature, and it is the only circle of the pencil where A and B read the same number.
- **leak_A + leak_B = 4π:** each observer reads the side they stand on.
- **The signed integrals in A's chart, B's chart and the shared-hole chart agree mod 4π.** The holonomy is one shared quantity; only "which side is inside" is per-observer. The map redraws for each observer and the leak does not change.
- **Close pairs (θ → 0)** turn the leak into a step: about 0 on A's side of the mirror and about 4π beyond it. Antipodal pairs give the smooth round-1 curve.

### 2.6 PySR checker

Data were generated from geometry (300 samples per target). Settings: niterations = 100, timeout = 300 s per target, operators + − × ÷ square sqrt, maxsize 25.

| Target | Pre-registered law | PySR best front member | Loss (var y) | Outcome |
|---|---|---|---|---|
| P1: leak_A/2π from (F, cos θ) | 1 + (F−1)/√(F² − 2Fc + 1) | best `(F + c·(…))/sqrt((0.37F)² − cF + 1.04)/1.30`, complexity 25 | 2.6e−3 (0.565) | **not recovered within budget.** The front has the right skeleton (F over a square root of a quadratic in F and c), but no exact form. The law is proven by W9 (analytic vs loop integral, error 5e−15), so this is a limit of the run. |
| P2: F_AB from (Ω_A, Ω_B) | Ω_B/Ω_A | `omb / oma`, complexity 3 | 3.5e−12 (498) | **recovered** |
| P3 (control): Ω_A from (F, cos θ) | must NOT fit | best loss 1.61 at complexity 25 | 1.61 (216), ratio 7.4e−3 > 1e−3 | **control holds.** Off the antipodal pair, a point's scale is not fixed by its mirror ratio, so 1/(1+F) is antipodal-only (the Thales point of W8) |
| P4: 1-D two-mirror composition from (x, Q) | x/(Q−x) | `x / (q - x)`, complexity 5 | 2.5e−14 (0.885) | **recovered**: S⁺ falls out of two mirrors of the pair |

The checker independently recovers the two clean laws: the observer-swap ratio, and S⁺ as the two-mirror composition. It confirms the control: there is no single-observer Ω law off the antipodal pair. The leak law was not found in 100 iterations. That is reported as is.

### 2.7 Substrate: L(9,2), L(1729,12), L(8,q) (L1 to L3)

The deck move is g(z1, z2) = (ζz1, ζ^q z2). An observer x0 is labelled by s = |z1|²: s = 1 is the core circle, s = 1/2 is the Clifford torus.

- **L1, antipodes.** An observer's image is its own antipode only in L(8,q) (k = 4, for every observer). In L(8,q), then, the round-1 "hole" is the observer itself. In L(9,2) and L(1729,12) it never happens. The farthest images are:
  - Clifford torus: 120° in L(9,2) (k = 3, the order-3 subgroup) and 169.44° in L(1729,12).
  - Core circle: 160° and 179.896°.
- **L2, diameter = π/2 exactly, for every L(p,q) with p ≥ 2.** Proof: the mean over k of cos(angle(x, g^k y)) is 0, because p-th roots of unity sum to 0. So the nearest lift of any observer is within π/2. The two core circles are exactly π/2 apart for every k. Sampled: 89.6° to 89.9°, all below 90°. **No two observers in the vessel are ever antipodal.** The widest pair is the quarter turn, whose leak law is 2π[1 + (F−1)/√(F²+1)].
- **L3, cell walls = shared mirrors.** An observer's Dirichlet cell is bounded by the bisectors between it and its own images. These are the mirrors F = 1 of the pairs (x0, g^k x0). Wall deck elements for a Clifford-torus observer (200 000 samples):
  - **L(9,2):** k = ±1 (62.0°), ±4 (95.0°), ±3 (120°), ±2 (112.5°).
  - **L(1729,12):** k = ±1 (1.77°), ±144 (21.08°), ±143 (21.02°). In fold coordinates, k = 1 is (1,1,1) and −1 = 1728 is (6,12,18); k = 144 is (4,1,11) and −144 is (3,12,8); k = 143 is (3,0,10).
  - **L(8,1):** k = ±1 (45°). **L(8,3):** k = ±1, ±2, ±3 (all 90°).

  In both q³+1 lenses the walls include **k = q²** (4 and 144), the deck move that acts on the second axis as exactly −1 (q·q² = q³ ≡ −1, i.e. 8 mod 9 and 1728 mod 1729). The other walls (k = 3 and 2 in L(9,2), k = 143 in L(1729,12)) do not share this −1 action.
- **What each pair sees** is set by its separation θ_k. Pair leak at F = 1/2 and F = 2, in units of π (round 1, antipodal: 1.333 and 2.667):
  - L(9,2) nearest wall: 0.868 and 3.132
  - L(1729,12) nearest wall: 0.002 and 3.998, a near-step: the 1729 cells are thin, so the pair's mirror is sharp
  - L(8,1): 0.643 and 3.357
  - L(8,3): 1.106 and 2.894

### 2.8 Agreement with the PIF bridge checks (pif-bridges_v1.0_11-09-2026.py, BR7 to BR9, run by the parallel agent)

- **BR7.** The inversion that swaps A and B and preserves the sphere has its centre on line AB outside the sphere, with R² = |PA||PB|. This is exactly the Apollonian family of W2: centre C_k = (A − k²B)/(1 − k²), R² = |C_kA||C_kB|. PIF C7's R = √(r_locus·r_object) is therefore the radius of a pair mirror, forced by the geometry. BR7 also finds that no finite-centre swap sends A's round-1 hole (its antipode) to B's. Only the mirror limit (centre at infinity, reflection in the bisector plane) does that, because it is the only isometry in the family. **This independently singles out the same member as §2.4: the pair mirror F_AB = 1.** It is the one swap that also carries each observer's round-1 hole to the other's.
- **BR8.** Focus-loop holonomy = enclosed solid angle. W9 is the same statement for the pencil's circles: leak_A is the solid angle of A's cap, so the two agree.
- **BR9.** In L(8,q) the antipode is a deck image of the perceiver; in L(9,2) and L(1729,12) it never is. This is the same as L1, which adds that it holds for every observer in L(8,q) (k = 4) and that the diameter of every lens space is π/2 (L2).
- **Units, flag.** Round 1 and this file take Q as the sphere's **diameter**, a length (radius a = Q/2 in every script). If the PIF bubble radius is set to a = Q, the merged doc has to choose one convention, because the two differ by a factor 2 in every formula where Q appears with a.

## 3. What is now FORMAL

1. Pair chart: A's hole is B. F_AB = |XA|²/|XB|² = (chart radius / |AB|)², and Ω_A = |XB|²/|AB|². The antipodal case is round 1 exactly (W1).
2. Every Apollonian inversion swaps the observers and preserves the substrate. The mirror sends F → 1/F, so the round-1 swap n → Q−n is the observer swap (W2).
3. Two pair-mirrors with ratios Q^(±1/4) give the hyperbolic flow fixing A and B with multipliers 1/Q and Q. On the 1-D line (0, Q−1) it is exactly S⁺, with the mirror x → Q−1−x at (Q−1)/2 (W3, W4).
4. The two observers' own chart inversions compose to an order-3 rotation, not the flow (W5). The composed-chart fixed points (C2) are not unique at the antipodal case (W6).
5. One chart is undistorted at both observers if and only if its centre is on the pair mirror. The far common hole is at distance Q cos(θ/4) (W7).
6. Ω_A·F_AB = Ω_B always. Ω_A + Ω_B = 1 only for the antipodal pair (Thales). The 10-21 lag is (Q/c)·Ω_A·Ω_B (W8).
7. leak_A = 2π[1 + (F−1)/√(F² − 2F cos θ + 1)]; leak_A + leak_B = 4π; the holonomy is shared mod 4π; the mirror gives 2π for every pair (W9).
8. Lens spaces: the diameter is π/2 for every p ≥ 2; an observer is its own antipode only for even p; cell walls are the pair mirrors with its own images (L1 to L3).

## 4. What stays open (a picture, not derived)

- **Who the second observer is for a lone perceiver.** In the vessel the natural partners are the observer's own images, since the cell walls are those pair mirrors. Read this way, a lone perceiver is always a pair with itself around the fold loop: k = ±1 (the [1=−1] step to 1728) and k = ±q² (144). This is a reading, not derived.
- **Lag for a non-antipodal pair.** The candidate is (D/c)·Ω_A·Ω_B. Its symmetry is guaranteed, but its form is not derived or tested.
- **Which object is "the mirror line" on the sphere:** F (the squared Möbius coordinate, round 1) or its root (which the flow acts on, 10-21). The two differ by the square, and the flow moves F by Q².
- **Partner at the hole Q (round 1) versus at the [1=−1] cell Q−1 (10-21).** The two differ by one cell. Which one is right is tUrUq's call.
- **Substrate distance in (d).** "Exactly as far away" holds in the chart for every pair, but in substrate distance only for the antipodal pair or a rigid pair. In the vessel no pair is antipodal (L2).
- **Circular versus hyperbolic:** still open per the brief. Here both appear: the flow between the observers is hyperbolic (W3); moving one observer is elliptic (round 1); the two chart inversions compose to an elliptic order-3 map (W5).
- **L(9,2) versus L(8,q):** still tUrUq's call. In L(8,q) every observer's antipode is itself; in L(9,2) the farthest self-image on the torus is at 120° (the order-3 subgroup).

## 5. What a v6 §6 should say (tUrUq's terms)

"The inversion point is not owned by one perceiver. It sits between two. Put two observers anywhere on the sphere: each one's hole is the other, and the mirror between them, the circle that is the same distance from both, is their shared now. Any point on that mirror can serve as one hole for both of them at once, and nothing off it can. When the second observer stands right at the first one's hole, this is the old picture exactly: the mirror line F(n) = n/(Q−n), the scale (Q−n)/Q, and the leak 4πn/Q. Pass the view through two mirrors of the pair and you get the flow from one observer to the other: it divides by Q at one end and multiplies by Q at the other. On the number line that flow is n/(Q−n), with the mirror at (Q−1)/2. The leak around any loop is the same holonomy for both observers. Each reads the half they stand in, and on the shared now both read exactly half (2π). In the vessel (the lens space), no two observers are ever opposite. The farthest apart they can be is a quarter turn. The walls of each observer's cell are the mirrors it shares with its own images around the fold loop."

## 6. Plain language

You were right that the hole was not mine to put on one observer. Once there are two observers, everything sorts itself out. Each one's hole is the other person. The point they share is on the mirror between them, the place that is equally far from both, and that mirror is their "now". The old picture, with the hole opposite you, is just the special case where your partner stands exactly opposite. In that case every old number comes back unchanged. The 10-21 two-mirror flow is this same pair, seen through two of its mirrors: the 1/Q and Q ends are the two observers. The leak is one thing they share, and they only disagree about which side is "inside". In the 1729 vessel no two observers ever stand opposite, so the two-observer version is not optional; it is the one the vessel actually uses. Your partner might be your own reflection around the fold loop. That last part is a reading for you to judge, not a result.
