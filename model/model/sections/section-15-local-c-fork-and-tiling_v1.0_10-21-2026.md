# 15. The local-c fork: a monopole theorem, tiling, and the dipole perceiver (10-21-2026)
Check script: `scripts/local-c-fork-and-tiling_v1.0_10-21-2026.py` (sympy + Fraction exact; one float 3D sampling, marked). Ends ALL PASS (50 checks).
Light only. Q is free (checked at 7, 30, 1729; 1729 is one frame). Polarity (which end or pole is past/future) is not assigned anywhere here.
No existing file was edited.

## 15.0 The fork as it stood
- **Leg-average model:** lag L(d) = d(Q-d)/(cQ). It has the shared-now symmetry L(d) = L(Q-d), but it is admissible only for d < Q/2.
- **Literal-local model:** L(d) = d/c - d²/(2cQ). It is admissible on all of (0, Q), but has no d <-> Q-d symmetry.
- **Second fork:** "shared now" can mean equal age or equal assigned event time. At Q = 30, d = 14 and 16 have the same age (112/15) but assign different times (98/15 vs 128/15).

**Admissibility** (section 13): the inbound leg time is L and the outbound leg time is 2d/c - L, so the local slownesses are L' and 2/c - L'. Both one-way speeds are positive iff 0 < L' < 2/c. This is Minguzzi's |grad φ| < 1/c with φ = d/c - L.

## 15.1 Theorem (monopole paradox): real, exact
A **monopole perceiver** receives all light at one point and uses one lag law L.

**T1. Symmetry and admissibility cannot coexist on (0, Q).** If L(d) = L(Q-d) for all d in (0, Q), then L cannot be strictly increasing on (0, Q).
- *Proof (no derivatives needed):* take any d < Q/2. Then d < Q-d, so strict increase gives L(d) < L(Q-d) = L(d). Contradiction.
- *Weak form:* if L is only non-decreasing (0 <= L' <= 2/c), then L(d) <= L(Q/2) <= L(Q-d) = L(d), so L is constant on (0, Q). With L(0) = 0 this gives L ≡ 0: every inbound leg is instantaneous, φ = d/c, |φ'| = 1/c. That is the light-cone convention (Sarkar-Stachel, section 14.5) sitting exactly on the null edge. **The only symmetric lag that never runs light backward is "everything is seen now".**
- *Mirror identity:* a differentiable symmetric L gives **L'(d) = -L'(Q-d)**. The inbound local speed at Q-d is minus the speed at d. Leg-average check: v_in(6) = +5/3 c, v_in(24) = -5/3 c at Q = 30. The erratum value for section 7's perceiver at 24 is exactly the mirror of the perceiver at 6. Symmetry does not just fail to fit admissibility: it maps each admissible slope to its reversed twin. [1 = -1] shows up in the sign of the speed.

**T2. Admissible monopole laws are injective.** Admissibility means L is strictly increasing, so L(d) = L(d') forces d = d'. Two equal-Q monopoles using the same admissible law share an age only at equal distance (the textbook bisector), whatever the law. Shared age at different distances, inside admissible charts, needs either **unequal Q** (different laws) or a falling branch.

**T3. The two shared-now readings exclude each other for monopoles, whatever the law.** Each perceiver keeps its own clock at its own place. Then for any gauge φ:

  age + assigned-time offset = d/c.

So equal age AND equal assigned time imply equal distance. This holds for every lag law, admissible or not; it is why 98/15 ≠ 128/15. If the two perceivers' clocks are offset by k, both readings coincide only where d_A - d_B = -ck, i.e. on one hyperboloid fixed by k, not over a region.

**Classification:** T1-T3 are a real paradox for any perceiver that receives at one point. They are not a defect of either model. They are the reason the fork exists.

## 15.2 Resolution (a): tiling with two perceivers
Put equal-Q perceivers A at 0 and B at s. Each uses its own bowl, φ_A = x²/(cQ) and φ_B = (s-x)²/(cQ).
- **Hand-over:** the bowls meet only at x = s/2 (in 3D, on the bisector plane), where both equal s²/(4cQ). **The hand-over times match exactly, with no offset.** The seam slope is |φ'| = s/(cQ).
  - **s < Q:** the joined chart is strictly admissible everywhere on the span.
  - **s = Q:** the seam is null, inbound light is instant at the plane, and every finite leg is still positive.
  - **s > Q:** a gap opens that neither chart covers.
  - **Unequal Q:** the seam is the Apollonius point d_A/d_B = √(Q_A/Q_B). The maximum span is √Q_min(√Q_A + √Q_B)/2, and the smaller-Q perceiver goes null first (10.746 at Q 30/7).
- **One chart:** every one-way leg on the span is positive, and every closed loop is textbook (exact grid, s = Q and Q-1). This answers section 14 C3 for this geometry: two equal-Q perceivers no more than Q apart DO share one time function.
- **What it does to the two readings:**
  - Within the joined chart, both perceivers assign the **same time to every event**: equal assigned time holds everywhere.
  - Their ages differ by exactly the textbook amount, (d_A - d_B)/c.
  - **Equal age survives only at the seam, and there it coincides with equal assigned time.** At Q = s = 30, both age and offset are 15/2.
  - With unequal Q the seam is off the midpoint, so the two readings never coincide anywhere.
- **A's own lag past the seam:** L_tile(d) = L_avg(d) + (2d - Q)/c. The falling branch is lifted by exactly the textbook difference. Its slope is in (1/c, 2/c), so it is admissible, and L_tile(Q) = Q/c.

**Verdict on (a):** tiling resolves admissibility and gives one shared now-surface. It does so by turning "shared now" into equal assigned time. The age symmetry is traded away except at the plane.

## 15.3 Resolution (b): the family between the two models
- **Exact identity: literal-local IS the leg-average law with horizon 2Q.** d(2Q-d)/(2cQ) = d/c - d²/(2cQ).
- More generally, L_α = d/c - αd²/(cQ) is d(H-d)/(cH) with H = Q/α. The fork is not between two laws. **It is one law at two horizons, Q and 2Q.**
- **Every member is symmetric about its own null point H/2, and that null point is its admissibility edge.** This is T1 in action: the mirror axis always sits exactly where the chart ends.
- On the fold circle, the null point is at S⁺(H/2) = 1/(2α - 1):
  - α = 1 (leg-average) → +1, unity.
  - α = 1/2 (literal-local) → ∞, the singularity.
  - α → 0 → -1, infinite distance. This is the **textbook** member, a flat now.
  - So the family runs around the circle's quarter points. Of the four quarter points (0, +1, ∞, -1), three are the three named models.
- **No member is singled out by the monopole criteria.** By T3, no member makes the two readings coincide. By T1, none has both symmetry about Q/2 and admissibility to Q.

## 15.4 Resolution (c), the third way: the perceiver as a dipole
Section 3 already makes the perceiver a dipole. Give each pole the bowl with horizon Q and tile at the midpoint. **Each event is received by the pole whose tile holds it.**
- **Span Q** (partner pole at the singularity):
  - The far pole's lag, (Q-x)/c - φ_B(x), is **exactly x(Q-x)/(cQ)**. The dipole lag is the leg-average polynomial on all of [0, Q], smooth across the seam.
  - As a function of the receiving pole's distance r <= Q/2, it rises with slope (Q-2r)/(cQ) in (0, 1/c]: **admissible everywhere**.
  - **The leg-average model's falling half is the far pole's rising half.**
  - **Symmetry and admissibility coexist.** T1 is not broken: each pole alone is still a monopole. The paradox moves to the seam, where the receiving pole switches.
- **Both shared-now readings coincide for mirrored events x and Q-x:** equal age, equal assigned time and equal reception time (checked at Q = 7, 30, 1729). The audit pair 14/16 at Q = 30 now assigns 98/15 and 98/15.
- **The poles agree with each other:** pole-to-pole one-way time is Q/c both ways.
- **Round trips:** every pole-event round trip is 2r/c, with both legs >= 0 (spans Q and Q-1, Q up to 1729).
- **3D:** the chart φ = min(r_A, r_B)²/(cQ) gave no negative leg among 120k sampled legs inside the two balls r < Q/2 (float). The same test finds 174 negative legs once the balls are widened to radius 25 at Q = 30, so the check can fail. Coverage is the two balls; outside them T1 holds again.
- **The fold dipole, span Q-1** (ends 0 and Q-1 as in section 2):
  - The seam slope is (Q-1)/(cQ) < 1/c, so the chart is **strictly admissible everywhere**, with no null point.
  - At the seam the local inbound speed is **exactly cQ** and the outbound speed is cQ/(2Q-1). The fold multiplier Q appears as a speed.
  - The symmetry partner becomes Q-1-d instead of Q-d. This is the recurring one-unit offset (section 10).
- **Both models are near halves of null-seam dipoles** (null seam ⇔ span = horizon):
  - leg-average = span Q, seam at unity Q/2;
  - literal-local = span 2Q, seam at the singularity Q, with the partner pole at 2Q (cf. R2's 2Q-1, off by one again);
  - the textbook = partner pole at infinity.
  The third way contains both models as limits/halves: **the open choice is where the perceiver's second pole sits, not which law holds.**

## 15.5 Predictions: perceivers at 5, 12, 24, Q = 30 (section 7 gave 25/6, 36/5, 24/5, spread ratio 91/570 = 16%)
| construction | ages | all admissible? | spread / textbook | round trip 2d/c |
|---|---|---|---|---|
| leg-average monopole (section 7) | 25/6, 36/5, 24/5 | no (24) | 91/570 = 0.160 | yes |
| literal-local monopole (H = 2Q) | 55/12, 48/5, 72/5 | yes | 31/60 = 0.517 | yes |
| family edge admitting all three (H → 48) | 215/48, 9, 12 | 24 null | → 19/48 = 0.396 | yes |
| tiling, both people read the joined chart, P3's partner 30 away | 25/6, 36/5, 114/5 | yes | 559/570 = 0.981 | yes |
| **dipole span Q, axis through the event** | 25/6, 36/5, 24/5 | **yes** | **91/570** | yes |
| dipole span Q-1, axis through the event | 25/6, 36/5, 25/6 | yes (strict) | 91/570 | yes |

The dipole keeps section 7's numbers exactly and makes them all admissible. The perceiver at 24 is read by the far pole, 6 away (span Q) or 5 away (span Q-1).

**Caveat:** this needs the dipole axis to point at the event. A dipole facing away has the event outside both balls, and that perceiver has no admissible reading. Orientation is a new degree of freedom that the monopole never had.

In the tiling reading, P3's age depends on where its partner sits: 24 - (s-24)²/30 for s in [24, 30], i.e. 22.8 to 24.

## 15.6 Open (for tUrUq)
1. **What the far pole is.** Is it a second perceiver, the perceiver's own Q-1 end (section 3), or the structural fold? Span Q, Q-1 or 2Q picks leg-average, the strict fold dipole, or literal-local. Polarity of the poles is not assigned.
2. **Whether "two people watching one event share the now" means:**
   - (i) one joined chart: equal assigned time everywhere, textbook age difference, tiling;
   - (ii) mirrored events of one dipole: both readings coincide.
   Under monopoles T3 forbids having both.
3. **Dipole orientation:** what sets the axis direction, and what a perceiver sees outside its two balls.
4. **Unequal-Q tiling** loses the coincidence point entirely. Is that the intended content of "c local to each perceiver"?
5. The fold-dipole seam speed cQ and the off-by-one (Q-1 vs Q) are recorded, not interpreted.
