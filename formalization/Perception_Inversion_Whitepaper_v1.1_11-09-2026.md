# Perception Inversion: The Shared Fold

**Turaq Rayn-McLean**
**November 9, 2026**
**Framework:** Epoch Geometry [1 = −1]
**Version:** 1.1 (revised after adversarial review; v1.0 kept unchanged alongside)

**How to read this paper.** Each result carries one of four labels:
- **[checked]:** a script in this folder verifies it. Most checks use exact fractions or symbolic algebra. Some are numerical (tolerance stated where it matters), and a few are sampled at chosen points rather than proved in general; those are marked "sampled".
- **[structure]:** true, but it holds for any sphere inversion, any Q, or any lens space. It is the geometry the theory lives in, not evidence for the theory.
- **[reading]:** an interpretation, not derived.
- **[cited]:** a standard mathematical result used, not re-proved here.

A theorem about the **model** is never a claim about the **world** until a prediction in §8 survives data.

---

## Abstract

The world is as we see it, and perception is an inversion of it. This paper builds that idea into one geometric model and checks it.

**The main result is a unification.** The asymmetric mirror line F(n) = n/(Q − n) is exactly the stereographic chart of a sphere, seen along the line from an observer to the point opposite. Its scale factor is Ω = 1/(1 + F). The same single map is three laws from earlier perception work: the focus scale 2/(1 + cos θ), the moon law 2/(1 + sin e), and the bubble law d′ = a·d/(a + d). Four pieces that looked separate are one map.

**The second result corrects the model.** The single-observer picture, a perceiver inverted around a hole it can never reach, is the special case of a two-observer construction. Each observer's hole is the other observer, and the two share a mirror. The fold-line identity (F + 1)(Q − n) = Q is exactly this geometry for an opposite pair.

**The third is one numerical reading.** At the fold point 138, the Riemann-Siegel angle is 135.18°: a near-hit, not a lock.

Most of the remaining theorems are true but generic. They are the geometry of inversion and lens spaces, which the theory lives in. Each is labelled as such. One new prediction was tested on existing data and did not survive. Three wait on new data.

---

## 1. The idea

The number line is two lines running against each other: a standard line and a mirror line behind it. They meet at a fold where 1 = −1. Zero is not empty. It is the fold point, the hole between a one facing negative infinity and a one facing positive infinity.

Perception lives on that fold. In August I put it this way: it is like a hole in an inflated balloon with you on the inside. You see air leak somewhere, but as you approach the hole you are simply in a different sphere, and the leak is exactly as far away as before. The leak is the map redrawing itself.

The point you can never reach is not a private hole. It is shared between two observers.

**qQq, the unknowable.** qQq is the unknowable factor. It is randomness, infinity, nothingness when it needs to be. It is saying we cannot know. It has no physicality and by definition cannot be represented physically. It is a question answered by a question by a question. Nothing in this paper models qQq. It marks where the model stops.

---

## 2. The mirror line

For a whole number Q, F(n) = n/(Q − n). Write σ = n/Q, so F = σ/(1 − σ). These are **[checked]** with exact fractions for Q = 2 to 400.

- **Mirror.** F(Q − n) = 1/F(n). Reflecting the line is σ → 1 − σ, the same swap as the zeta functional equation s → 1 − s. **[structure]**
- **Balance and void.** F = 1 only at n = Q/2. Even Q lands on it (Q = 10: 5/5). Odd Q skips it. The two fractions straddling the void multiply to 1, with gap 4Q/(Q² − 1). At Q = 7: 3/4, then the void at 3.5, then 4/3.
- **The two [1 = −1] positions.** F(n) = n only at n = 0 and n = Q − 1.
- **Inversion.** (F + 1)(Q − n) = Q. On the sphere this is Thales' theorem for an opposite pair (§4).
- **±1.** The mirror F → 1/F has exactly two fixed points, +1 and −1, and every mirror pair has cross-ratio −1 with them. This holds for any map of the form x → 1/x. **[structure]**

**The base-8 cycle is the Q = 7 line.** The slots 0 to 7 are the eight positions of the Q = 7 line, and the octal fold x → 7 − x is the mirror n → Q − n, balanced at the 3.5 void.

**On the critical line [checked]:** χ(½ + it) = ζ(½ + it)/ζ(½ − it) = e^(−2iθ(t)), so |χ| = 1. The standard line and the mirror line differ only by a turn. This matches the form of the mirror. It says nothing about where the zeros sit.

*Withdrawn from v1.0:* "the hyperbola axis points at 135° for every Q." That angle depends on drawing n and F in the same units. Rescale F by 2 and it becomes 125.26°. It is a feature of the plot, not of the line.

---

## 3. Fold points: 138 and 1728

Fold points sit between primes the way 5 sits between 0 and 10.

- **137 | 138 | 139** is the 0, 1, 2 form: a gap of 2 with the fold in the middle.
- **1723 | 1728 | 1733** is the 0, 5, 10 form: consecutive primes, a gap of 10, and the fold at 1728 = 12³. 1729 is the step past the fold.

**[checked], address arithmetic:**
- 1723 has fold coordinates (1, 7, 13): the axes stepped back by their spacing of 6.
- 1733 has fold coordinates (4, 4, 4).
- The two primes are mirror images about 1728.

These follow from the numbers' positions. A cube sitting exactly at a prime-gap midpoint is not rare (about 10% of cubes up to 400³).

**The 138 reading [checked, reading].** At t = 138/ln(139/137) = 9521.833331, the Riemann-Siegel angle is **135.18°**, so χ is close to i.
- Among 1,224 twin-prime pairs below 100,000, seven land closer than 137/139 to some multiple of 45°, and **one (27917) lands closer to 135° itself**.
- The chance of a hit this close is p ≈ 0.0016 for 135° exactly, valid because 137 was chosen for another reason (α) before anyone looked at θ.
- Twin, cousin and random families all spread evenly, so the reading belongs to the centre 138, not to the pair being twins.
- At α⁻¹ = 137.036 itself the angle is 97.6°, so there is no direct α link.

This is one strong reading, 0.18° short of 135°. It is not a lock.

---

## 4. Two observers in the model

Put two observers, A and B, anywhere on the perception sphere (the observer's sphere of directions).

**Construction [checked].** A's chart is the inversion centred at B, with radius |AB|. B's chart is the inversion centred at A. Each observer's hole is the other. The mirror ratio at a point X is F_AB(X) = |XA|²/|XB|².

**The shared mirror [checked].** The circle F_AB = 1 is the set of points equally far from A and B. It is the pair's shared mirror, the model's version of a common now.

**The shared point [checked].** A single chart gives scale Ω = 1 at both observers exactly when its centre lies on the shared mirror. The far point of the mirror circle, at distance Q·cos(θ/4) where θ is the angle between A and B, is the **shared hole**. When A and B coincide in the limit it becomes the round-1 hole. This is the literal "shared point between two observers."

**It contains the single-observer model [checked].** When B stands opposite A, F_AB reduces exactly to F(n) = n/(Q − n) and Ω = (Q − n)/Q. The single-observer picture was the opposite-pair case. The relation Ω_A + Ω_B = 1 holds only for this opposite pair (Thales). For general pairs the identity is Ω_A·F = Ω_B.

**The swap is the mirror [checked, structure].** Inversions that swap A and B send F to k⁴/F, and the mirror sends F to 1/F. So n → Q − n is the observer swap.

**The two-mirror flow [checked, structure].** Two mirrors of the pair compose to a flow that fixes A and B. Choosing the mirror ratios Q^(±1/4) gives multipliers 1/Q and Q. That choice is made to match the October two-mirror model, not derived. On the line with A = 0 and B = Q − 1, the composition is exactly x/(Q − x), with the mirror at (Q − 1)/2.

**Shared lag [checked].** The October lag d(Q − d)/(cQ) equals (Q/c)·Ω_A·Ω_B, symmetric in A and B. Perceivers at d and Q − d share the now. The lag for pairs that are not opposite is not yet derived.

**The leak [checked numerically, ~1e−8 to 1e−15].** Around the circle F_AB = F, observer A reads leak_A = 2π[1 + (F − 1)/√(F² − 2F cos θ + 1)]. The two observers' readings add to 4π: each reads one of two caps that make up the sphere **[structure]**. The holonomy agrees in A's chart, B's chart and the shared-hole chart. On the shared mirror both read 2π.

**Re-charting [checked].** Moving an observer by an angle α changes the chart by z → (z + τ)/(1 − τz), τ = tan(α/2). The arrived-at cell becomes undeformed. For an opposite pair the hole stays at distance πQ/2 the whole way. For other pairs this holds in the chart, and in actual distance only when the pair moves together.

**[reading]** A lone perceiver's partner may be its own image around the fold loop.

---

## 5. The vessel: a lens space

**[cited]** Two solid tori glued along their boundary give a sphere, S² × S¹, or a lens space (genus-1 Heegaard classification). Read literally, the earlier two-helix join is such a gluing, so the vessel is a lens space, not a Klein bottle.

The fold's vessel is L(1729, 12): the 3-sphere divided by the 1729 fold positions.
- The twist 12 is one of four equivalent labels {12, 144, 1585, 1717}. The label 12 gives 12³ + 1 = 1729, but the label 144 gives 144³ ≡ +1. So "q³ + 1" is how the vessel is presented, not a property all its labels share.
- **[structure, checked]** It is orientable and chiral. Its loop group is the fold address space ℤ₁₇₂₉.
- **[from the 09-27 work, computed there]** It has no intrinsic inside or outside. The [1 = −1] fixed set is one closed loop threading both helix cores, and the number of such loops is gcd(2, p).

**The small cycle.** The same presentation at small scale gives L(9, 2): 9 = 2³ + 1, as 1729 = 12³ + 1. The eight slots are the cube 2³ inside it, as 1728 = 12³ sits inside 1729.

What favours L(9, 2) over an order-8 vessel, stated at its true strength:
1. **[structure, checked]** On any lens space of even order, each observer's opposite point is a copy of the observer. On any odd order, never. This favours odd over even, not 9 specifically.
2. **[from the 09-27 work]** Odd order gives one [1 = −1] loop; even order gives two.
3. **[presentation]** 9 = 2³ + 1 follows the same presentation as 1729.

**Observers in the vessel [structure, checked].** Every lens space has diameter π/2 in its round metric, so no two points of the vessel are fully opposite. The opposite-pair charts of §4 live on the observer's sphere of directions, not in the vessel itself.

An observer's cell is walled by the mirrors it shares with its own images. **[sampled, one observer position]**
- L(9, 2): images ±1, ±2, ±3, ±4.
- L(1729, 12): images ±1, ±143, ±144.

In both, the image q² (4 and 144) turns the second axis one step backward (exponent −1). *Corrected from v1.0, which said "acts as −1".*

---

## 6. One map for perception: the main result **[checked]**

| Earlier law | Same as |
|---|---|
| Focus scale 2/(1 + cos θ) | 1/Ω = 1 + F, with θ measured from the observer |
| Moon law 2/(1 + sin e) | 1/Ω = 1 + F, with elevation e |
| Bubble law d′ = a·d/(a + d) | the inverse of the axial chart D = Q·F(n) |

This is the paper's genuinely theory-specific result. The asymmetric mirror line, the focus snapshot, the moon law and the bubble are one stereographic chart seen along the observer–hole axis.

**[reading]** On the sky:
- the zenith is the observer,
- the hole is the nadir, under your feet,
- placing the horizon on the balance point (F = 1) is a modelling choice; the current moon data fit F = 0.847 at the horizon.

**[structure]** A focus shift is the re-charting map of §4. The radius R = √(r_locus·r_object) from earlier work is the radius of the inversion that swaps two observers (R² = |PA|·|PB|).

---

## 7. A test path: closure defects

The leak has the same form as atom-interferometer phase shear (Swan and Hogan, 2025): a loop that fails to close by exactly what it encloses.
- **[cited]** A static lens-space vessel predicts no shear in a laboratory interferometer.
- **[structure]** Paths that wrap the vessel's identification pick up phase steps of 360°/p: 40° for L(9, 2), 0.20821° for L(1729, 12).

---

## 8. Predictions and their kill tests

| # | Prediction | Kills it | Status |
|---|---|---|---|
| P1 | Perceived distance bends toward the round chart at long range | A plain power law fits better | **Dead.** 25 series, 0.4 m to 4.8 km; power law wins 8 of 8 far series. Spoken estimates expand, blind walking stays near slope 1. |
| P2 | A closed loop of focus shifts returns rotated by its enclosed solid angle (21.71° for a 20° gaze circle) | No rotation in a gaze-loop experiment | Needs data; expected to die. If it does, the leak lives in the substrate. |
| P3 | With the horizon on the balance circle, the zenith/horizon moon ratio is fixed by the low-elevation fit | Measured ratio outside that fit | Needs data. |
| P4 | Interferometer paths wrapping the vessel show only 40° phase steps (L(9, 2)) | A continuous range of phases | Needs a vessel small enough to wrap. |

---

## 9. What did not survive

- t = 9521.8217 and "exactly 135.00°": the correct t is 9521.833331, and the angle is 135.18°.
- The M₇ "π lock": the angle is 332.31°, and none of 50 alternative scalings gives 180°.
- A π/2 spiral of Mersenne steps: 28 steps are flat, with a mean of 0.9π.
- "0.56712 is the Siegel zero": no such constant exists.
- "3/4 gives a 135° torque": not derived. The 135° hyperbola axis in v1.0 was a plotting artefact.
- Maxwell's equations as a proof. One piece stands: 1/0 read in three dimensions is a point source of strength Q.
- A non-orientable Klein vessel: replaced by the lens space.
- A local speed of light c(L): withdrawn.
- Navier-Stokes "solved." The fold line is the equations' zoom symmetry at step 1/Q, and known results rule out the purest zoom-type blow-up. "Blow-up is chart failure" stays a conjecture.
- qQq as an operator: qQq is the unknowable.
- A base-64 phase table and "constant-time" algorithms: none of its angles reproduce, and the algorithms do not do what they claim.
- P1 (§8): dead on existing data.

**PySR checks:**
- **Recovered:**
  - the θ formula (positive control),
  - n/(Q − n), (Q − n)/Q and the inversion law from geometric data,
  - F_AB = Ω_B/Ω_A,
  - the two-mirror composition x/(Q − x).
- **Found no law:**
  - in θ against twin primes (pseudorandom in p),
  - in the Mersenne steps,
  - in any fold-line angle giving 135° at Q = 7.
- **Did not recover in budget:** the leak law (proved directly instead).

---

## 10. Open questions

1. Circular or hyperbolic turns? The round substrate is the S⁺ side of the two mirrors; a hyperbolic one is the S⁻ side. This is one choice, shared with the earlier model.
2. The small cycle: L(9, 2), or another odd order?
3. The partner of a lone perceiver, and whether it sits at the hole Q or at cell Q − 1.
4. Q's size: the sphere's diameter in the two-observer construction, the bubble's radius in the bubble law. Choose one.
5. Polarity: the model maps a finite substrate to an infinite chart; the earlier bubble runs the other way.
6. "Finite map of an infinite substrate" versus a vessel with a finite loop group.
7. Lag for pairs that are not opposite.

---

**Scripts (all exit cleanly):** fold_critical_line_theorems, angle-chain-check, map-failure-theorems, map-failure-ns-bridge, two-observer-theorems, two-observer-lens, pif-bridges, pif-curvature-sign-test, closure-defects-quickcheck, gap-1723-1733-check, base64-table-check (all v1.0_11-09-2026).
**Reports:** fold-critical-line-formalization, angle-chain-check, map-failure-formalization, two-observer-model, pif-integration, whitepaper-review (all v1.0_11-09-2026.md).
