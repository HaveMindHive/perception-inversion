## 10. Windings and the helix (10-21-2026, check: `scripts/windings-helix_v1.0_10-21-2026.py`, 119 checks, ALL PASS)
Q = 7, 13, 19, 30, 91, 1729 throughout. Exact Fractions or sympy wherever possible. Numeric checks give their tolerance in the script output.

Section 9 left a guess open: "repeating the two-mirror passage goes around the circle again, giving a helix". This section builds that idea exactly. **The guess, as worded, does not hold.** A helix does exist, but it lives on a different circle than the section-9 circle, and it needs one more ingredient.

### 10.1 The cylinder is the dipole itself
- Take the coordinate **w = n/(n-(Q-1))**. It sends the dipole ends 0 → w = 0 and Q-1 → w = ∞, and infinite distance → w = 1.
- The sphere with its two dipole ends removed is a cylinder. Its coordinate is **ζ = ln w = h + iθ**, where h is the height and θ is the angle around the dipole.
- **One two-mirror passage is exactly w → w/Q**, a pure height step of ln Q with no turn. This was checked exactly against iterates of S⁺ for k = -3..5.
- The two Apollonius mirrors are the horizontal circles |w| = λ. Reflecting in a horizontal circle sends h → 2 ln λ - h. Two such reflections shift the height by 2 ln(λ₂/λ₁).
- **A fractional passage S⁺^τ is the same pair of mirrors at ratio Q^(τ/2)** (checked at τ = 1, 0.5, 2.3). The continuous flow is S⁺^τ(n) = μn/(1 + n(μ-1)/(Q-1)) with μ = Q^(-τ).
- The mirror plane Re n = (Q-1)/2 is the height-0 circle |w| = 1. Infinite distance lies on it.

### 10.2 Repeating the passage does not wind (the section-9 wording fails)
- The real distance line (the section-9 circle) is a **meridian** of the cylinder. It is two vertical lines:
  - θ = π: the inner arc 0 < d < Q-1.
  - θ = 0: the outer arc d > Q-1, through ∞, and d < 0.
- The flow slides each point along its own meridian, from the Q-1 end toward the 0 end. No orbit ever completes a turn.
  - The largest sweep is the outer arc, 2π - 2 arctan(Q-1). That is 1.105π at Q = 7 and 1.0004π at Q = 1729.
  - The inner arc is 2 arctan(Q-1).
- **Raw geometry, no meaning assigned:** the forward flow runs the two arcs in **opposite angular senses**. The inner arc is traversed with φ decreasing, the outer with φ increasing (counter-rotating).
- **Two mirrors can never make a helix.** In 20,000 random pairs of circles, the composite of two inversions always had tr²/det real and ≥ 0, so it was never loxodromic. A passage that turns while it climbs is loxodromic, and that takes **four mirrors**: the two Apollonius mirrors (height) plus two meridian mirrors, i.e. circles through both dipole ends (turn). This was built explicitly and matches to 1e-13.

### 10.3 Windings are the integer label of the passage
- Every flow w → Q^(-τ) e^(2πimτ) w has **the same time-1 map, S⁺**, for every integer m. This is verified for m = -2, -1, 1, 2, 5.
- The passage map cannot see m. Only the continuous path between two passages can. So m is the winding of the passage: the class of the path around the dipole cylinder, which is an integer.
- **The helix:** h(τ) = h₀ - τ ln Q, θ(τ) = θ₀ + 2πmτ.
  - m = 0 is the two-mirror passage, a straight line up the cylinder, i.e. a degenerate helix.
  - m = ±1 gives **pitch ln Q per turn**.
  - m and -m are mirror images. One mirror (reflection in the real line, a circle through both dipole ends) swaps them. This matches section 2: one mirror reverses sense, two mirrors restore it.
- The helix crosses every meridian, including the real line, at the constant angle **arctan(2πm / ln Q)**. For m = 1:

| Q | 7 | 13 | 19 | 30 | 91 | 1729 |
|---|---|---|---|---|---|---|
| crossing angle | 72.8° | 67.8° | 64.9° | 61.6° | 54.3° | 40.1° |

- Quotienting by one passage turns the cylinder into a torus with periods ln Q (height) and 2π (turn).

### 10.4 Where the helix meets the section-9 circle
- With m = 1, the helix meets the real line **every half-turn and alternates arcs**. A crossing on the inner arc is followed by one on the outer arc.
- The half-turn passage is G: w → -w/√Q. It is exact that **G∘G = S⁺**. G reverses orientation on the real circle, the way a single mirror does, but it is not an involution, so it is not a mirror.
- Starting from the mirror-plane point (Q-1)/2, the crossings are:
  - **Q+√Q** (back one half-turn).
  - **-(1+√Q)** (forward one half-turn).
  - **(Q-1)/(Q+1)** (one full passage).
- P(x) = (Q-1)x/(2x-(Q-1)) is the half-turn about the dipole with no change in height. It is an exact involution that commutes with S⁺. **It swaps the mirror plane (Q-1)/2 with infinite distance.** In fold values that means S = (Q-1)/(Q+1) ↔ S = -1, so unity ↔ infinite distance in the large-Q limit.
- R(x) = Q-1-x, the mirror-plane reflection, gives exactly R S⁺ R = S⁺⁻¹. It reverses the flow.

### 10.5 Perceived age on every winding (round trip checked)
- **Windings as repeated passages k (and continuous τ).** Keep the section-6 postulate: inbound light rides S⁺^k, outbound light rides S⁻^k, and each speed factor is that side's log-slope. Then:
  - **Round trip = 2d/c exactly**, for k = -3..6 (exact Fractions), for any real τ, and symbolically for any multiplier μ, complex included. **The instrument constraint holds on every winding and every branch m.**
  - **Lag = d(Q_k - d)/(cQ_k)**. This is the same bowl, with the horizon pulled in:
    - **Q_k = Q^k (Q-1)/(Q^k - 1)**.
    - Q_k = S⁺^-(k-1)(Q), so the successive horizons are the backward orbit of the singularity.
    - The values run Q, Q²/(Q+1), … → Q-1. The gap to Q-1 is (Q-1)/(Q^k - 1).
    - At τ → 0 the horizon goes to infinity, which is the flat textbook now.
  - Each winding has its own section-9 circle, with the same quarter points and Q replaced by Q_k: age = (Q_k/2c) sin φ/(1+sin φ), exact. If the raw S⁺^k is left unnormalised, infinite distance sits at -1/R_k instead of -1 (R_k = (Q^k - 1)/(Q-1)), and it creeps toward the perceiver point as k grows.
- **On the helix (m ≠ 0), the horizon is complex.** Q_μ = (Q-1)/(1-μ), with μ = Q^(-τ) e^(2πimτ).
  - The horizon **spirals about the dipole end Q-1**. The radius of the spiral shrinks by about Q per turn (5.99 at Q = 7, 1708.6 at Q = 1729).
  - It is real only at half-turns. At the first half-turn **Q_μ = Q - √Q exactly**, which lies below Q-1, while full turns give Q, Q²/(Q+1), … above Q-1. The axis Q-1 is approached from both sides in turn.
  - Between crossings the lag is complex. What its imaginary part means is open.
- **Age of a source riding the m = 1 helix, sampled at the real crossings** from (Q-1)/2, for j = -4..4: the sign pattern is `+++-+-+-+` at every test Q.
  - Going forward, the sign alternates with the arc.
  - Going backward, at j = -3, the crossing falls in the sliver (Q-1, Q) of the outer arc, where the age is still positive. So the alternation is not strict.

### 10.6 RAMTORQ orders against the helix (match and mismatch, exactly)
- **Match: the structural folds are one passage of a harmonic approach to the singularity.** S⁺⁻¹(kQ-1) = Q - 1/k exactly (k = 1..39, all Q). Read backward, the series 2Q-1, 3Q-1, … is the points Q-1/2, Q-1/3, … closing on Q, carried through one two-mirror passage.
- **Match: everything past the horizon is exactly one passage.** The singularity Q sits at height ln Q (w = Q) and infinite distance sits at height 0, both on θ = 0. So the whole far tail [Q, ∞) is a single passage slab. Earlier passages compress it into the slivers (Q_{k+1}, Q_k), each narrower than one unit.
- **Mismatch: orders are not helix levels.** The fold heights h(kQ-1)/ln Q run 0.318, 0.183, 0.129, … at Q = 7, and → 0 at every Q. They pile up at the infinite-distance level and never sit on multiples of ln Q/2.
- **Mismatch: the restart every Q is not a symmetry.** Translation by Q does not commute with S⁺; it is parabolic about infinite distance.
- **Mismatch: perceived age does not restart per passage.** L(S⁺d) ≠ L(d) everywhere except isolated points where S⁺(d) = Q-d, i.e. d = (Q-d)². Such a point is rational only when 4Q+1 is a square (Q = a(a+1)). At Q = 30 it is d = 25 exactly; the other test Q have none.
- **R1 stacks orders outward in distance, and windings nest inward toward Q-1.** They run in opposite directions.

### 10.7 Cylindrical closure against the helix
- **Mismatch: 0 ~ 2Q-1 cannot be realised.** Every passage and every turn fixes 0, so the perceiver can never be identified with a finite point.
- On the section-9 circle, translation by 2Q-1 is parabolic and drifts to S = -1 with no return. At Q = 1729, S = -2.0006, -1.053, -1.0005, -1.000001 after 1, 10, 10³, 10⁶ steps.
- **What the arithmetic actually pairs.** Reciprocity is S⁺(Q-x)·S⁺(x) = 1, i.e. reflection about Q/2. The pair RAMTORQ exhibits, 2Q-1 ↔ 1-Q, is an instance of it (exact). The literal rule -n ~ 2Q-1-n agrees with reciprocity only at n = (Q-1)/2 (odd Q), and with the helix's own reflection only at n = Q/2 (even Q).
- **The one-unit offset.** Every mismatch above traces to it:
  - the fold arithmetic is centred on Q and Q/2;
  - the two-mirror geometry is centred on Q-1 and (Q-1)/2;
  - reciprocity x ↔ Q-x and the flow-reversing mirror x ↔ Q-1-x differ by exactly 1.

  This is the same unit that separates the singularity from the dipole end. The windings close it from Q down to Q-1.

### 10.8 Abdelkader's slightly conical helix
- The source notes in this repo do not contain the conical-helix statement. It is carried forward from the section-9 note and remains unverified against the paper. In G the Sun revolves daily about Earth's axis, and its distance (perihelion 2.61 m vs aphelion 2.44 m in his sizes) and declination change over the year, so the daily circles stack with a slowly changing radius.
- **Analogue present: the horizon cone.** On the m = 1 helix the complex horizon spirals about Q-1, and its radius shrinks by about Q per turn. The cone therefore exists, but at m = 1 it is **strongly** conical, not slightly.
- A per-turn ratio near 1 needs |m| ≫ ln Q (ratio Q^(1/m)). Nothing in S⁺ fixes m.
- In the real-k reading, the horizons Q → Q-1 narrow by one unit in Q, i.e. 1/Q relative. That is "slight" for large Q, but the narrowing is geometric, not linear.
- Mapped back to the n-plane, the helix near each dipole end is a logarithmic spiral. Stacked in τ, that is a conical helix (a conchospiral) whose axis is the dipole end.

### Open (tUrUq's call)
- What sets m, the number of turns per passage? S⁺ alone cannot. Is it a property of the perceiver (a second Q, an angle such as κ = 30°), or free?
- Which chirality (m > 0 or m < 0) belongs to which side? Which dipole end does the flow drain into in perception? The counter-rotating arcs are raw geometry; the polarity is not assigned here.
- What does the complex part of the lag mean between real crossings? What does the sign alternation of age across arcs mean?
- Is the one-unit offset (Q vs Q-1) the 4/Q now seen at the other scale, or a separate piece?
- Is a closure rule (R2, 2Q-1) still wanted, given the helix cannot realise it? Or does the torus (period ln Q × 2π) replace it?
