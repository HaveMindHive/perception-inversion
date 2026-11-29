# 18. PIF reconciliation, paradox catalog, single-observer handle (10-21-2026)
Check script: `scripts/pif-reconciliation-and-paradoxes_v1.0_10-21-2026.py` (sympy exact + Fractions, random networks numeric; 62 checks, ALL PASS).
Light only. Q is free (7, 30, 1729; physical metres in 18.3). Polarity (which sign is past/future, what "ahead" means) is NOT assigned. Where a sign is read as "ahead" or "futureward" below, that is a label for the negative side, open for tUrUq.
Model used: the section 6 leg-average reading (A(d) = d(Q-d)/(cQ), bowl T = t + d²/(cQ)), with the section 13 admissibility window r < Q/2 kept in view. Two realities as in `project-perception-axis-thesis`: instrument (spacetime) existence reads round trips and clock times; perception-space existence reads the perceiver's assigned times and ages.

Three charts of one distance line are used throughout. All are built from pieces already in the model.

| chart | coordinate | where it comes from |
|---|---|---|
| instrument | d (instrument age t_i = d/c) | round trips, section 6 |
| outbound image | D = Q·S⁻(d) = Qd/(Q+d) | Abdelkader's mirror, section 1 |
| inbound (fold) image | P = Q·S⁺(d) = Qd/(Q-d), fold time τ_P = P/c | inbound light rides S⁺, section 6 postulate |

**Exact:** Q·S⁺(Q·S⁻(d)) = d. The outbound and inbound images are each other's inverse.

---

## 18.1 Reconciling the three PIF conflicts

### (a) Two infinities: both identifications hold, each in its own reality. WORKS.
**Hypothesis.** PIF's i⁺ = i⁻ and the model's gluing are about two different infinities. PIF's infinity is instrument infinity (d → ±∞). The model's is the perceiver's horizon Q.

**Where each point sits in each chart (exact):**

| point | instrument d | outbound D | inbound P (fold value S) |
|---|---|---|---|
| perceiver | 0 | 0 | 0 (S = 0) |
| singularity / horizon | Q | **Q/2** | **±∞** (S = ±∞) |
| instrument infinity | **±∞** | **Q** (from both sides) | −Q (S = −1) |

**What is glued, and in which time:**
- **Instrument reality.** t_i = d/c runs to +∞ and −∞ at instrument infinity, with opposite signs. That is PIF's i⁺/i⁻ structure: two opposite-signed ends of one time line meet at one point.
  - In the outbound (Abdelkader) chart this meeting needs **no compactification**. d → +∞ lands at D = Q from below, d → −∞ lands at D = Q from above. The point PIF closes by hand with T ~ T + 2π is an ordinary finite point, D = Q, in Abdelkader's image.
  - So the claim in 14.4 that "PIF's joined infinity matches the model's Q" is literally true in the outbound chart. The point is instrument infinity, and it sits at the position labelled Q.
- **Perception reality.** At the horizon d = Q, fold time τ_P runs to +∞ from inside and −∞ from outside. Perceived age passes 0⁺ → 0⁻ there. That is the same opposite-signed gluing, in perception's own time.
- **Cross-check.** Each reality's glued point is ordinary or one-sided in the other reality:
  - Instrument time at d = Q is Q/c, finite and smooth.
  - Perceived age at instrument infinity is −∞ from both sides. That is one-signed, so it is not a gluing.

**The map between PIF's chart and the model's chart.**
- PIF's Penrose angle for instrument time is Θ_I = 2·arctan(x), with x = d/Q. (The scale Q is a choice; the glued point does not depend on it.)
- The model's circle angle is φ = 2·arctan(S).
- Exact relation: **S = x/(1−x)**. This is the PSL(2,R) element [[1,0],[−1,1]] (det 1) acting on the circle, checked at Q = 7, 30, 1729.
  - It carries PIF's glued point (x = ∞, Θ_I = π) to S = −1 (φ = −π/2).
  - It carries the model's glued point (S = ∞, φ = π) back to x = 1, i.e. d = Q (Θ_I = π/2).

**Why the two cannot be merged into one.** Every Möbius chart has exactly one pole. No single chart can put both d = Q and d = ∞ at infinity. Two infinities therefore need two charts, one per reality. This is a structural statement, not a choice.

**Bonus identity (exact, but true by construction).** Perceived age × fold time = (instrument time)², i.e. **t_i = √(A·τ_P)**.
- A = t_i(Q−d)/Q and τ_P = t_i·Q/(Q−d) are mirror images of each other about t_i in log-space. That is PIF's r → R²/r inversion with R = t_i, the same geometric-mean form as R = √(r_locus·r_object).
- At the horizon it swaps A = 0 with τ_P = ∞. This is PIF's "locus ↔ infinity" swap (the 14.3 C1 conflict), seen in the time variables.
- Flag: it is an algebraic identity of the definitions, not an independent result.

**Caveats carried forward.**
- PIF's i± are timelike infinity; distance along light is the null (𝓘) analogue (14.4).
- τ_P is a constructed perception time: the inbound image over c. It is not a quantity the earlier sections defined. tUrUq's call whether it is perception's clock.

### (b) C7 "farther is more past": exact in instrument reality, turns over in perception, and holds in perception on the size axis. WORKS, with one limit.
- **Instrument reality:** dt_i/dd = 1/c > 0 at every d. C7's distance flavour holds exactly everywhere.
- **Perception reality:** dA/dd = (Q−2d)/(cQ). Age rises to Q/(4c) at Q/2 and falls after. Exact at Q = 7, 30, 1729 (peaks 7/4, 15/2, 1729/4).
- **Both true, each in its own reality.** No event gets two values inside one reality. They disagree only across realities. Example at Q = 30, sources at 10 and 25:
  - Instrument says 25 is older (25 vs 10).
  - Perception says 10 is older (20/3 vs 25/6).
  - The order flips exactly when d₁ + d₂ > Q.
- **No relabelling of distance rescues C7 in perception.** A monotone change of distance variable cannot remove a turnover. Checked:
  - in fold distance P, the turnover is at P = Q;
  - in Abdelkader distance D, it is at D = Q/3;
  - both are d = Q/2.
- **The variable in which C7 does hold in perception: intrinsic size (PIF's second scale axis).** Exact: ∂A/∂Q = d²/(cQ²) > 0 at every d, including past Q. With Q set by the pair, Q = κ√(r_locus·r_object) (see 18.1c):
  - ∂A/∂r_object > 0 at every d ≠ 0. **Larger objects sit more past and smaller ones less, at any fixed distance.** This is C7's size polarity, exact and global in perception-space.
  - r_object → ∞ gives A → d/c. **The instrument age is the large-object limit of the perceived age.** This is a raw limit, not an interpretation.
  - r_object → 0 gives A → −∞, the negative ("ahead") side. Whether that is PIF's "futureward" is a polarity call for tUrUq.
- **Other monotone option:** fold time τ_P is monotone in d (dτ_P/dd = Q²/(c(Q−d)²) > 0) and wraps once at Q. C7 holds in τ_P piecewise, if τ_P is accepted as perception's time (see the caveat in (a)).

### (c) Q set by the (perceiver, object) pair: closes, and changes shared now. WORKS.
Take Q = f(r_locus, r_object), with PIF's R: Q = κ·R = κ√(r_locus·r_object).
- **Round trip:** a perceiver-object round trip uses one pair, so both legs share one Q. Then d(Q+d)/(cQ) + d(Q−d)/(cQ) = 2d/c for any Q, so for any f.
  - Different Q on the two legs breaks closure by d²(1/Q₂ − 1/Q₁)/c (section 13 B6). So f must be one value per pair. PIF's R is symmetric in locus and object, so this is satisfied automatically.
- **Networks:** in 2000 random 3D networks with Q per (perceiver, object), every closed loop is textbook in the perceiver's chart. Each event carries one φ, so the φ terms telescope.
- **What changes in shared now:**
  1. **Mutual perception becomes symmetric.** Q_A(B) = κ√(r_A r_B) = Q_B(A), so lag_A(B) = lag_B(A) for every pair of sizes (2000 random cases). The section 11 asymmetry s²(Q_A−Q_B)/(cQ_AQ_B) (s = 10: 20/3 vs 25/3) disappears. This needs **κ universal**: with a per-perceiver κ the asymmetry comes back. That matches PIF's "Δ one universal value".
  2. **The shared-age ellipsoid d_A + d_B = Q** needs Q_A(E) = Q_B(E). The ratio is √(r_A/r_B), which does not depend on the object. Perceivers of equal size share the ellipsoid for every object. Its major axis is κ√(r_A r_E), so bigger events have bigger shared-now ellipsoids.
  3. **New paradox (P11 below):** two objects at one place get different assigned times.
- **Not resolved:** the S2 failures in section 11 (unequal Q creating disagreement at equal distance) remain whenever perceivers differ in size.

---

## 18.2 Paradox catalog (classified, not removed)
Classes:
- **IN-REALITY:** a contradiction inside one reality's own assignments.
- **CROSS-REALITY:** instrument and perception assign different things to the same events.
- **CROSS-CHART:** two perceivers' perception charts disagree.

| # | paradox | arithmetic (checked) | class |
|---|---|---|---|
| P1 | Light sub-leg placed arriving before it left, past Q/2 | Q=30, sub-leg 24→20: −28/15. Negative iff r₁+r₂ > Q. Local inbound speed at r=24 is −5/3 c | CROSS-REALITY. The perception chart's order runs against the instrument's causal order. The chart itself is single-valued |
| P2 | Negative age past Q | A(1.2Q) = −7.2, A(2Q) = −60 (Q=30) | CROSS-REALITY. Instrument delay is positive (2Q/c). Note: it violates section 8's 0 ≤ L rule. That rule must be declared an **instrument** rule for the model to stay consistent |
| P3 | Effect placed before cause, seen by one perceiver with no instruments | Lamp at 24 lights a wall at 20, collinear, Q=30. Both arrive together. Ages: lamp 24/5, wall 20/3. The lit wall is placed 28/15 **before** the lamp fired. Happens iff d_wall + d_lamp > Q | CROSS-REALITY. Perception's assigned order vs instrument causal order. It is the sharpest one: both events live in one perceiver's perception |
| P4 | Equal age, different assigned times | Q=30, perceivers at 14 and 16: both age 112/15. Assigned emission 98/15 vs 128/15 | CROSS-CHART. Age is a duration inside each chart; assigned times belong to different charts |
| P5 | No single cross-perceiver chart: one ray, two one-way times | A's chart minus B's chart = s²(1/Q_A + 1/Q_B)/c > 0, never zero | CROSS-CHART. This is C3 in literal form |
| P6 | Chained synchrony is non-transitive | A(0)→B(10)→C(20), Q=30: 10/3 + 10/3 = 20/3 vs direct 40/3. Defect 2·s_AB·s_BC/(cQ). Within one chart, "same T" is transitive, and so is equal age for one event (checked) | CROSS-CHART |
| P7 | Mutual asymmetry (per-perceiver Q) | s=10, Q 30 vs 60: 20/3 vs 25/3 (difference 5/3) | CROSS-CHART. **Dissolved** under relational Q with universal κ (18.1c) |
| P8 | The horizon is perceived as now | A(Q) = 0, instrument age Q/c | CROSS-REALITY |
| P9 | Bounded past | Inside Q, A ≤ Q/(4c) at every distance; the instrument age is unbounded | CROSS-REALITY |
| P10 | Farther is younger past Q/2 | 18.1b, flip iff d₁+d₂ > Q | CROSS-REALITY |
| P11 | Coincident events get two times (relational Q only) | Perceiver Q₀=30, r_l=1; objects r=1 and r=100 at one point d=10: emission offsets 10/3 vs 1/3, differ by 3 | **IN-REALITY, if events are spacetime points.** Not a contradiction if a perceived event is the (locus, object) relation (PIF C5 / relational R). Open, tUrUq's call |

**Verdict.**
- With per-perceiver Q and point events, **no paradox is a contradiction inside one reality**. The perception chart is one single-valued function, and durations along any light path add exactly (checked on 1000 random paths). Every paradox is either perception vs instrument, or chart vs chart. This is what "two coexisting realities, plural charts" predicts.
- The only in-reality candidate (P11) appears when Q is made relational, and it turns on what an "event" is.

---

## 18.3 Any handle for a single unaided observer?
The model leaves every arrival time untouched: (t_e + d²/(cQ)) + A = t_e + d/c, and Q drops out. So what a single observer can perceive depends on a **bridge rule**, which is not in the model yet.

**(i) Arrival reading (experience = arrival).** The effect is **exactly 0 for every Q**. Judged temporal order of flashes is arrival order, the same as the textbook. **No handle.**

**(ii) Bridge reading (the experienced time of a flash = the perceiver's assigned emission time T_e).**
- **Departure from the light-time-corrected textbook:** d²/(cQ).
- **Two flashes arriving together at d₁ < d₂:** the judged gap is (d₂−d₁)(Q−d₁−d₂)/(cQ). The farther flash is placed **later** iff d₁+d₂ > Q. This order reversal is the model's only qualitative signature.
- **Inside the admissible chart (d < Q/2):** the departure is below d/(2c) for every Q.
  - At 100 km that is under 0.167 ms, about 120× below a visual temporal-order threshold of about 20 ms. (Raw literature order-of-magnitude, not re-verified.)
  - Nothing inside the chart is noticeable unless d > 2cτ ≈ 12,000 km.
- **Past the chart, the effect can be large.** It becomes noticeable when Q < d²/(d + cτ). At τ = 20 ms:
  - a 10 km flash needs Q < 16.7 m;
  - a 100 km flash needs Q < 1640 m.
  - Below those values, a flash (lightning, fireworks) would be experienced as tens of milliseconds to seconds **ahead**.
  - Everyday experience ("seen now") therefore gives **Q > 16.7 m / 1640 m** under this bridge.
- **The Moon** (d = 3.844×10⁸ m): "seen now" forces Q into (3.785×10⁸, 3.905×10⁸) m, i.e. within about 1.6% of the lunar distance. No single Q satisfies the Moon and the stars at once.
  - The light-time-corrected textbook (1.282 s ago) is rejected by the same everyday report.
  - So the report rejects the bridge rule itself, not the model specifically.
- **What the "seen now" report matches:** A = 0 at every distance. That is the backward-light-cone convention (Sarkar-Stachel, 14.5). The model reaches it **only with Q_pair = d for each object**: a relational Q set by distance, not by PIF's intrinsic sizes.

**Net.**
- There is no perception-only handle for a single unaided observer at terrestrial range inside the admissible chart. The bound is exact: the departure is below d/(2c).
- The one qualitative signature, order reversal for d₁+d₂ > Q, needs a stated bridge rule. Under that rule, ordinary experience already sets lower bounds on Q (tens of metres to kilometres for terrestrial flashes).
- Putting the handle on perception needs tUrUq to state what in experience corresponds to the assigned time T_e (or to τ_P). That is the open piece, not more arithmetic.

## 18.4 Open (tUrUq's call)
1. Is τ_P (inbound image over c) perception's clock? It is what makes the horizon a PIF-type gluing in perception.
2. Polarity of the negative side: is it PIF's "futureward" (small objects, past-Q sources)?
3. Is a perceived event a spacetime point or a (locus, object) relation? This decides whether P11 is a contradiction.
4. Is κ universal (it must be, for symmetric mutual perception)? What value does it take?
5. The bridge rule: what in experience is T_e? Without it, a single observer has no handle (18.3).
6. Should section 8's 0 ≤ L rule be restated as an instrument-only rule (P2)?
