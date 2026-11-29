# Perception Inversion: The Shared Fold

**Turaq Rayn-McLean**
**November 9, 2026**
**Framework:** Epoch Geometry [1 = −1]
**Status:** Working whitepaper. Every result marked *proven* is checked by a script in this folder with exact arithmetic or better than 1e−12 precision. Every result marked *reading* is an interpretation that is not yet derived. Every prediction states the result that would kill it.

---

## Abstract

The world is as we see it, and perception is an inversion of it. This paper builds that idea into one geometric model and checks it.

Five results carry the paper.

1. **The mirror line carries the fold.** The asymmetric mirror line F(n) = n/(Q − n) has exactly two mirror fixed points, +1 and −1, and every mirror pair sits harmonically around them. [1 = −1] is built into the line.
2. **Perception is shared.** An observer's chart is an inversion centred on a second observer. Each observer's hole is the other observer. The two share a mirror, the set of points equally far from both, and that mirror is their common now.
3. **The leak is the map redrawing itself.** As an observer moves, the chart redraws so the hole stays as far away in the chart. The leak around any loop is shared: what one observer reads, the other reads as the remainder of 4π.
4. **The vessel is a lens space.** The substrate is L(1729, 12), with the small cycle L(9, 2). Both are built by the same rule, q³ + 1, and both have a single origin.
5. **Several earlier perception laws are one map.** The focus scale 2/(1 + cos θ), the moon law 2/(1 + sin e), and the bubble law d′ = a·d/(a + d) are all the same fold line.

The paper also states plainly what did not survive testing.

---

## 1. The idea

The number line is two lines running against each other: a standard line and a mirror line behind it. They meet at a fold where 1 = −1. Zero is not empty. It is the fold point, the hole between a one facing negative infinity and a one facing positive infinity.

Perception lives on that fold. When you look at something, you do not see it from nowhere. You see it from your place on a sphere, and the sphere is inverted around a point you can never reach. As you head toward that point, it recedes. In August I put it this way: it is like a hole in an inflated balloon with you on the inside. You see air leak somewhere, but as you approach the hole you are simply in a different sphere, and the leak is exactly as far away as before. The leak is the map redrawing itself.

This paper shows that the picture holds as geometry, and that the point you can never reach is not a private hole. It is another observer.

**qQq, the unknowable.** qQq is the unknowable factor. It is randomness, infinity, nothingness when it needs to be. It is saying we cannot know. It has no physicality and by definition cannot be represented physically. It is a question answered by a question by a question. Nothing in this paper models qQq. It marks where the model stops.

---

## 2. The mirror line *(proven)*

For a whole number Q, the asymmetric mirror line is

  F(n) = n / (Q − n).

Write σ = n/Q. Then F = σ/(1 − σ). The following hold for every Q (checked for Q = 2 to 400 with exact fractions).

- **Mirror.** F(Q − n) = 1/F(n). Reflecting the line is σ → 1 − σ. This is the same swap as the zeta functional equation s → 1 − s.
- **Balance.** F = 1 only at n = Q/2. An even Q lands on it (Q = 10 gives 5/5). An odd Q skips it.
- **The void.** For odd Q, the balance is straddled by two fractions whose product is 1, with no position of the line between them. The gap is 4Q/(Q² − 1). For Q = 7: 3/4, then the void at 3.5, then 4/3.
- **The two [1 = −1] positions.** F(n) = n only at n = 0 and n = Q − 1.
- **Inversion.** (F + 1)(Q − n) = Q.
- **[1 = −1] in the line itself.** σ → F sends the balance point to +1 and infinity to −1. The mirror F → 1/F has exactly two fixed points, +1 and −1. For every mirror pair, the cross-ratio (F, 1/F; +1, −1) = −1.
- **135°.** The graph of F is a rectangular hyperbola whose axis points at 135° for every Q.

**The base-8 cycle is the Q = 7 line.** The eight slots 0 to 7 are the eight positions of the Q = 7 line. The octal fold x → 7 − x is the mirror n → Q − n, balanced at the 3.5 void. It is also the three-bit complement.

**On the critical line** *(proven)*: χ(½ + it) = ζ(½ + it)/ζ(½ − it) = e^(−2iθ(t)), so |χ| = 1. The standard line and the mirror line differ only by a turn. This matches the form of the mirror. It says nothing about where the zeros sit.

---

## 3. Fold points: 138 and 1728

Fold points sit between primes the way 5 sits between 0 and 10.

- **137 | 138 | 139** is the 0, 1, 2 form: a gap of 2 with the fold in the middle.
- **1723 | 1728 | 1733** is the 0, 5, 10 form: consecutive primes, a gap of 10, and the fold at 1728 = 12³. 1729 is the step past the fold.

*Proven facts about them:*
- 1723 has fold coordinates (1, 7, 13). The axes 7, 13, 19 are spaced by 6, and 1723 = 1729 − 6, so stepping back six moves each axis to the one before it.
- 1733 has fold coordinates (4, 4, 4), on the cube's main diagonal.
- 1723 and 1733 are mirror images about 1728.

*A reading at 138:* at t = 138/ln(139/137) = 9521.833331, the Riemann-Siegel angle is 135.18°, so χ is close to i. Of 1,224 twin-prime pairs below 100,000, seven land closer to 135°. Twin, cousin and random families all spread evenly, so this belongs to the centre 138, not to the pair being twins. It is one strong reading, 0.18° short of 135°, not a lock.

*Honest scale:* a cube sitting exactly at a prime-gap midpoint is not rare (about 10% of cubes up to 400³). The pattern is real; what it means is open.

---

## 4. The shared fold: two observers *(proven)*

Put two observers, A and B, anywhere on the perception sphere.

**Construction.** A's chart is the inversion centred at B, with radius equal to the distance between them. Each observer's hole is the other observer. The mirror ratio at a point X is

  F_AB(X) = |XA|² / |XB|².

**The shared now.** The set where F_AB = 1 is the circle equally far from A and B. It is the only place both observers' charts agree on scale (Ω = 1 for both, exactly when the chart's centre lies on it). This circle is the pair's shared point, their common now.

**It contains the earlier model.** When B stands opposite A, F_AB reduces exactly to F(n) = n/(Q − n), and the scale factor becomes Ω = (Q − n)/Q. The single-observer model was the opposite-pair case of this one.

**Swapping observers is the mirror.** Every inversion that swaps A and B and keeps the sphere sends F to k⁴/F. The mirror itself sends F to 1/F. So n → Q − n is the swap of the two observers.

**The two-mirror flow.** Two pair mirrors with ratios Q^(+1/4) and Q^(−1/4) compose to a flow that fixes A and B, with multipliers 1/Q and Q. On the line, with A at 0 and B at Q − 1, the composition is exactly x/(Q − x), with the mirror at (Q − 1)/2. This is the two-mirror model from October 21, placed on the sphere.

**Shared lag.** The lag d(Q − d)/(cQ) from the October model equals (Q/c)·Ω_A·Ω_B, which is symmetric in A and B. Perceivers at d and Q − d share the now exactly.

**The leak is shared.** Around the circle F_AB = F, observer A reads

  leak_A = 2π [1 + (F − 1)/√(F² − 2F cos θ + 1)],

where θ is the angle between A and B. Then leak_A + leak_B = 4π: each observer reads the side they stand on. The leak is the same in A's chart, in B's chart and in the shared-hole chart. On the shared mirror both read exactly 2π, for every pair.

**The map redraws, the hole recedes.** As an observer moves by an angle α, the chart changes by z → (z + τ)/(1 − τz), with τ = tan(α/2). The cell you arrive at becomes undeformed (Ω = 1). For an opposite pair the hole stays at distance πQ/2 the whole way. For any pair this holds in the chart, and in actual distance when the pair moves together.

*A reading, not derived:* a lone perceiver's partner may be its own image around the fold loop. This is the natural place for a single observer in the two-observer picture.

---

## 5. The vessel: a lens space *(proven)*

The substrate is not a Klein vessel. Two solid helices glued along a torus give a three-dimensional space, and the only such spaces are the sphere, S² × S¹, and the lens spaces. The fold's vessel is the lens space L(1729, 12): the 3-sphere divided by the 1729 fold positions, with twist 12, because 12³ + 1 = 1729.

- It is **orientable and chiral**. The two facings, the counter-rotation, stay distinct, and 12³ ≡ −1 forces this.
- It has **no intrinsic inside or outside**.
- Its loop group is the fold address space, ℤ₁₇₂₉.
- **[1 = −1] is one closed loop**, threading both helix cores. It is one loop because 1729 is odd.

**The small cycle.** The same rule at small scale gives L(9, 2): 9 = 2³ + 1, just as 1729 = 12³ + 1. The eight slots are the cube 2³ inside it, as 1728 = 12³ sits inside 1729. Three facts favour L(9, 2) over an order-8 vessel:

1. Order 9 has one [1 = −1] origin. Order 8 has two.
2. On every order-8 lens space, each observer's opposite point is a copy of the observer itself. On L(9, 2) and L(1729, 12) this never happens. The observer is never its own hole.
3. It follows the same rule as 1729.

**Observers in the vessel.** Every lens space has diameter exactly π/2, so no two observers inside the vessel are ever fully opposite. An observer's cell is walled by the mirrors it shares with its own images:

- In L(9, 2) the walls come from the images ±1, ±2, ±3, ±4.
- In L(1729, 12) they come from ±1, ±143, ±144.
- In both, the image q² (4 and 144) acts as exactly −1 on the second axis.

---

## 6. One map for perception *(proven)*

Three laws from the earlier perception work turn out to be the same fold line.

| Earlier law | Same as |
|---|---|
| Focus scale 2/(1 + cos θ) | 1/Ω = 1 + F |
| Moon law 2/(1 + sin e) | 1/Ω = 1 + F |
| Bubble law d′ = a·d/(a + d) | the inverse of the axial chart D = Q·F(n) |

On the sky:
- the horizon is the balance point (F = 1),
- the zenith is the observer,
- the hole is the nadir, under your feet.

A focus shift is the re-charting map of §4. The body sphere and the gaze sphere are linked by one re-chart. The geometric-mean radius R = √(r_locus·r_object) from the earlier work is the radius of the inversion that swaps two observers.

---

## 7. A test path: closure defects

The leak has the same form as atom-interferometer phase shear (Swan and Hogan, 2025): a loop that fails to close by exactly what it encloses.

- A static lens-space vessel predicts no shear in a laboratory interferometer.
- Paths that wrap the vessel's identification pick up fixed phase steps instead: 40° for L(9, 2), 0.20821° for L(1729, 12).
- Phases that come only in these steps, rather than in a continuous range, would distinguish the model.

---

## 8. Predictions and their kill tests

| # | Prediction | Kills it | Status |
|---|---|---|---|
| P1 | Perceived distance bends toward the round chart at long range | A plain power law fits better | **Dead.** 25 series, 0.4 m to 4.8 km. A power law wins in 8 of 8 far series. Spoken estimates expand; blind walking stays near a slope of 1. |
| P2 | A closed loop of focus shifts returns rotated by the solid angle it encloses (21.71° for a 20° gaze circle) | No such rotation in a gaze-loop experiment | Needs data. If it dies, the leak lives in the substrate, which fits "jump between snapshots." |
| P3 | With the horizon on the balance circle, the zenith/horizon moon ratio is fixed by the low-elevation data (current fit F = 0.847 at the horizon) | Measured ratio outside that fit | Needs data. |
| P4 | Interferometer paths that wrap the vessel show phase steps of 40° (L(9, 2)) | A continuous range of phases | Needs a vessel size R small enough to wrap. |

---

## 9. What did not survive

These claims appeared in earlier drafts and are withdrawn after checking.

- **t = 9521.8217 and "exactly 135.00°":** the correct t is 9521.833331 and the angle is 135.18°.
- **The M₇ "π lock":** the angle is 332.31°; none of 50 alternative scalings gives 180°.
- **A π/2 spiral of Mersenne steps:** 28 steps checked; they are flat, with a mean of 0.9π.
- **"0.56712 is the Siegel zero":** no such constant exists.
- **"3/4 gives a 135° torque":** not derived. 135° is the hyperbola axis at every Q.
- **Maxwell's equations as a proof.** One piece stands: 1/0 read in three dimensions is a point source of strength Q. The 0/1 node is the same pole seen from the mirror side.
- **A non-orientable Klein vessel:** replaced by the lens space.
- **A local speed of light c(L):** withdrawn.
- **Navier-Stokes "solved":** the fold line is the equations' zoom symmetry at the step 1/Q, and known results rule out the purest zoom-type blow-up. "Blow-up is chart failure" stays a conjecture.
- **qQq as an operator:** qQq is the unknowable and is not modelled.
- **A base-64 phase table and "constant-time" algorithms built on it:** none of its angles reproduce, and its algorithms do not do what they claim.

---

## 10. Open questions

1. **Circular or hyperbolic turns?** The round substrate is the S⁺ side of the two mirrors; a hyperbolic substrate is the S⁻ side. This is one choice, shared with the earlier model.
2. **Order of the small cycle:** L(9, 2) is favoured (§5), not yet confirmed.
3. **The partner of a lone perceiver:** its own image around the fold loop, or something else? And does the partner sit at the hole Q or at cell Q − 1? They differ by one cell.
4. **Q's size:** Q is the sphere's diameter in the two-observer construction and the bubble's radius in the bubble law. One convention must be chosen.
5. **Polarity:** the model maps a finite substrate to an infinite chart; the earlier bubble runs the other way. Which way does perception go?
6. **Finite map of an infinite substrate:** a vessel with a finite loop group is round. Does "finite map of an infinite substrate" need a different reading?
7. **Lag for observers who are not opposite:** not yet derived.

---

**Scripts (all pass):** fold_critical_line_theorems, angle-chain-check, map-failure-theorems, map-failure-ns-bridge, two-observer-theorems, two-observer-lens, pif-bridges, pif-curvature-sign-test, closure-defects-quickcheck, gap-1723-1733-check, base64-table-check (all v1.0_11-09-2026). PySR checks: fold_angle_pysr, angle-chain-pysr, map-failure-pysr, two-observer-pysr.
**Detailed reports:** fold-critical-line-formalization, angle-chain-check, map-failure-formalization, two-observer-model, pif-integration (all v1.0_11-09-2026.md).
