# Perception Inversion Theory — v6.0 (Working Manuscript)

**Author:** Turaq Rayn-McLean
**Date:** 11-09-2026
**Framework:** Epoch Geometry [1 = −1]
**Status:** Working manuscript. Every number below comes from a script in this folder that was run and passes its own checks. Nothing here is "certified"; it is checked.

**Supersedes for working purposes:** Whitepaper, Master Proof v3.0, Manifesto v5.0, Hyperbolic Spiral Proof, Navier-Stokes Proof (Nov 3 2026). Those originals are kept untouched in `sources/` and in iCloud Downloads. Section 9 lists exactly what changed and why.

---

## 0. The idea in one paragraph

The physical world is as we see it, and perception is an inversion of it. Every perceiver sits on a fold where 1 = −1. The number line is two lines running against each other, a standard line and a mirror line, and they balance at one point. When a perceiver heads toward a singularity, the singularity is never reached: the map redraws itself, and the hole is exactly as far away as before. A "blow-up" or a "black hole" is the chart giving out, not the world.

**qQq, the unknowable factor (Turaq, 11-09-2026):** "qQq is the unknowable factor. it literally is randomeness, infinity, nothingness when it needs to be, it is saying we cannot know. it doesnt have physicality. it is by definition not physically representable. it is a question answered by a question by a question." qQq is therefore never written as an operator, matrix or determinant in this manuscript.

---

## 1. The asymmetric mirror line (formal)

For any whole number Q, the mirror line is

  F(n) = n / (Q − n),  with σ = n/Q,  F = σ / (1 − σ).

Proven with exact fractions for every Q from 2 to 400 (`fold_critical_line_theorems_v1.0_11-09-2026.py`):

1. **Mirror swap.** F(Q − n) = 1/F(n). Reflecting the line is σ → 1 − σ.
2. **Balance.** F = 1 only at n = Q/2. Even Q lands on it (Q = 10: 5/5). Odd Q skips it.
3. **The void.** For odd Q = 2m + 1, the balance is straddled by m/(m+1) and (m+1)/m. Their product is exactly 1, the gap is 4Q/(Q² − 1), and no position of the line falls inside it. Q = 7: 3/4 → [3.5/3.5 void] → 4/3, gap 7/12.
4. **The two [1 = −1] positions.** F(n) = n only at n = 0 and n = Q − 1.
5. **Inversion.** (F + 1)(Q − n) = Q. This is (1 − σ) + σ = 1 written as an inversion.
6. **[1 = −1] is built into the line.** σ → F sends the balance point to +1 and infinity to −1. The mirror F → 1/F has exactly two fixed points: +1 and −1. For every mirror pair, the cross-ratio (F, 1/F; +1, −1) = −1, so +1 and −1 always sit harmonically around the pair.
7. **The 135° axis.** The graph of F is a rectangular hyperbola, (F + 1)(n − Q) = −Q, whose axis points at 135° for every Q. The line carries a 135° direction by its shape.
8. **Stepping carries no turn.** n → n + 1 is a pure shift in F, so moving along the line is not a rotation.

## 2. The critical line as the mirror axis

The zeta functional equation swaps s ↔ 1 − s, the same swap as σ ↔ 1 − σ in §1. On the critical line the mirror-to-standard ratio is a pure phase:

  χ(½ + it) = ζ(½ + it) / ζ(½ − it) = e^(−2iθ(t)),  |χ| = 1.

So the standard line and the mirror line differ only by a turn, like the two arms of an interferometer. This matches the form of the swap exactly. It says nothing about where the zeros sit.

At the zeros themselves, θ/π sits half a step between whole numbers on average (mean −0.50 over the first 1,500 zeros). A small overshoot like 1/137 does not come out of θ.

## 3. The 135° readings

Two separate things, kept separate:

- **On the fold line (formal):** the hyperbola axis is 135° at every Q (§1.7).
- **At the 137/139 centre (a reading):** t = 138 / ln(139/137) = 9521.833331. The Riemann-Siegel angle there is **135.18°**, so χ ≈ i (89.6°). Of 1,224 twin pairs below 100,000, seven land closer to 135°. Chance of a hit this close: p ≈ 0.002 for 135° exactly. Twin, cousin and random-integer families all spread evenly, so the reading belongs to the centre 138, not to the pair being twin primes. This is one strong reading, 0.18° short of 135°. It is not a lock.

**Open:** the old reading "3/4 → 3π/4" equals the inner angle of a regular octagon (Q + 1 = 8 sides). That fits the 45° steps of the order-8 vessel in §5, but it is not yet derived.

## 4. Centres, gaps and the +1

- 137 and 139 sit around **138**.
- 1723 and 1733 are consecutive primes, nothing prime between them, around **1728 = 12³**. 1729 is that centre plus one, the same "closed cycle plus one" as 9 = 8 + 1.
- 1723 has fold coordinates **(1, 7, 13)**: the three axes stepped back by one, because the axes 7, 13, 19 are spaced by 6 and 1723 = 1729 − 6.
- 1733 has fold coordinates (4, 4, 4), on the cube's main diagonal.
- 1723 and 1733 are mirror images about 1728 (their sum ≡ −2 mod 1729).

**Turaq (11-09-2026):** "the points of 138 and 1728 are like fold points, 1728 is the 5 of 1723 to 1733 prime gap. it is the fold point. like 0, 5, 10 so its like 0,1,2 in a sense." So 137 | 138 | 139 is the 0, 1, 2 form (gap 2) and 1723 | 1728 | 1733 is the 0, 5, 10 form (gap 10); 1729 is the step past the fold.

**The base-8 cycle is the Q = 7 line.** The 8 slots 0..7 are the 8 positions of the Q = 7 fold line, and the octal fold x → 7 − x is exactly n → Q − n (F → 1/F), balanced at the 3.5 void. It is also the 3-bit complement (7 − x = NOT x).

Honest scale: a cube sitting exactly at a prime-gap midpoint is not rare (about 10% of cubes up to 400³). The pattern is real; what it means is the open question.

## 5. The vessel: a lens space, not a Klein vessel

The vessel is the lens space **L(1729, 12)**: the 3-sphere divided by the fold's 1729 positions, glued with twist 12, because 12³ + 1 = 1729 and so 12³ ≡ −1.

- Two solid helices glued along one torus give a 3-dimensional space, so the result is a lens space, not a 2-dimensional Klein bottle.
- It is **orientable and chiral**. The two facings (the counter-rotation) stay distinct, and 12³ ≡ −1 forces this.
- There is **no intrinsic inside or outside**: the twist class {12, 144, 1585, 1717} contains the swap of the two tubes.
- Its loop group is ℤ₁₇₂₉, exactly the fold address space.
- **[1 = −1] is one closed loop** threading both helix cores, meeting each twice. It is one loop because 1729 is odd, so all three axes must be odd.

**The order-8 cycle.** The scaling number line closes at 8 (9 = 8 + 1), which gives the lens space L(8, q) with 45° steps. The two coexist: both are quotients of one L(13832, q), since 13832 = 8 × 1729. The alternative is L(9, 2) (2³ ≡ −1 mod 9, the same rule as 12³ ≡ −1 mod 1729), which gives 40° steps instead of 45°.

**Recommended: L(9, 2).** The [1 = −1] locus has gcd(2, p) pieces, so order 8 gives two origins and order 9 gives one. 9 = 2³ + 1 matches 1729 = 12³ + 1: the 8 slots are the cube inside, as 1728 = 12³ sits inside 1729. Cost: 135° is not a step of L(9, 2); it stays the fold-line hyperbola axis (§1.7). **Awaiting Turaq's confirmation.**

## 6. Map failure: the hole that stays as far away

The perceiver's operation is sphere inversion. The substrate is the lens space. Proven in `map-failure-theorems_v1.0_11-09-2026.py`:

- **Scale factor.** Ω = (Q − n)/Q = 1/(1 + F). The old piecewise rule (1 near, R²/d² far) is the two ends of this one smooth curve.
- **The 1-D slice.** A point at height n on a sphere of diameter Q sits at chart radius y with (y/Q)² = F(n). The mirror n → Q − n is the same chart seen from the hole's side.
- **Re-charting.** Moving the perceiver by an angle α changes the chart by z → (z + τ)/(1 − τz), τ = tan(α/2). On arrival the target cell's Ω becomes exactly 1. **The hole stays at distance πQ/2 the whole way.** When you reach the old hole, the new hole is where you started. This is "the leak is the map redrawing itself," as a theorem.
- **The leak.** Δ = ∮ ⋆d ln Ω = enclosed curvature = 4πn/Q for a loop around the perceiver. It comes out the same in every perceiver's chart, so the map redraws and the leak does not change.
- **On L(1729, 12).** Arriving at a cell gives one undeformed copy plus 1728 bent ones. Because 1729 is odd, the hole is never an image of the perceiver.

**Centre of the inversion.** The construction above centres the inversion on the point opposite the perceiver; centring it on the perceiver does not give these results. **Turaq (11-09-2026):** "its a shared point really, between two observers." Reading to test: when two observers stand opposite on the sphere, each one's hole is exactly where the other stands, so the inversion point is shared, not owned (fits the 10-21 result that perceivers at d and Q − d share the now). The single-perceiver version is likely half of a two-observer picture. **Open: rebuild §6 with two observers at arbitrary positions.**

## 7. A test path: closure defects and atom interferometers

From the Closure Defects paper (11-09-2026; all its numbers reproduce):

- The leak has the same form as atom-interferometer phase shear (Swan and Hogan 2025): a loop that fails to close by exactly the curvature it encloses.
- A static lens-space vessel gives **no laboratory shear**. Loops that wrap the identification pick up fixed phase steps instead: 45° for order 8, 0.20821° for order 1729, 0.026027° for both together. Phases that come only in those steps, against a continuous range, would distinguish the model.
- If c(L) is a real profile, an interferometer would cap its constant at about 3 × 10⁻²⁴ m² at L = 1 m. (c(L) itself is withdrawn from this version; see §9.)

What it still needs: whether the turns are circular or hyperbolic angles, the size R of the vessel, and the leak written for one interferometer loop.

## 8. Navier-Stokes: what the picture says and what it does not

- The Navier-Stokes equations look the same when you zoom (u → λu(λx, λ²t)). F is exactly that zoom at the discrete step λ = 1/Q, between the two [1 = −1] positions.
- The moving-perceiver re-chart of §6 is **not** a symmetry of Navier-Stokes, because its zoom varies from place to place.
- Known results (Nečas–Růžička–Šverák 1996; Tsai 1998; Escauriaza–Seregin–Šverák 2003; Seregin 2012) rule out the purest zoom-type blow-up, and show that any real blow-up drives the scale-free size of the flow to infinity.
- **This does not resolve the Clay problem.** "Blow-up is chart failure" stays a conjecture. A real test has to be done on the equations as written.

## 9. Changed from v5 and why

| v5 said | v6 says | Why |
|---|---|---|
| t = 9521.8217 | 9521.833331 | arithmetic slip |
| exactly 135.00° | 135.18°, a reading | computed |
| M₇ gives a 180° π-lock | dropped | 332.31° computed; 0 of 50 alternative scalings give 180° |
| Mersenne steps spiral by π/2 | dropped | 28 steps checked, flat, mean 0.9π |
| 0.56712π is the Siegel zero | dropped | no such constant exists |
| "3/4 gives a 135° torque" | open reading (octagon) | not derived; 135° is the hyperbola axis at every Q |
| Maxwell's equations proven | one piece kept: 1/0 as a point source of strength Q in 3D | the rest is a picture; 0/1 is the same pole seen from the mirror |
| non-orientable Klein vessel | lens space L(1729, 12), orientable and chiral | dimension and counter-rotation |
| piecewise Ω | Ω = (Q − n)/Q | continuous form, proven |
| c(L) | withdrawn | variables never defined; local c was withdrawn 10-21 |
| Navier-Stokes "proof complete" | conjecture plus a test path | not a proof |
| "certified laboratory" labels | removed | nothing was lab-tested |
| qQq as an operator / determinant | removed | qQq is the unknowable, not physically representable (Turaq 11-09) |
| Base-64 phase table (pasted 11-09) | not used | 0 of 9 angles reproduce from its own formula (`base64-table-check`); its O(1) factoring is brute force; its compression stores the full input |

## 10. Turaq's calls

1. Order-8 vessel: L(9, 2) recommended (one origin; 2³ + 1 like 12³ + 1). Confirm?
2. Turns: circular (a turn that comes back around) or hyperbolic (a stretch that never comes back)? The Hyperbolic Spiral doc's angles are circular (mod 2π); its "hyperbolic" names the log spiral.
3. ~~Inversion centred on the hole~~ Answered: a shared point between two observers. Next build: two-observer version of §6.
4. What Q is physically: a distance, an area, a count?
5. Answered: 138 and 1728 are fold points (0, 1, 2 and 0, 5, 10 forms). qQq answered: the unknowable, not physical.

---

**Scripts (all pass):** `fold_critical_line_theorems_v1.0_11-09-2026.py`, `fold_angle_pysr_v1.0_11-09-2026.py`, `angle-chain-check_v1.0_11-09-2026.py`, `angle-chain-pysr_v1.0_11-09-2026.py`, `map-failure-theorems_v1.0_11-09-2026.py`, `map-failure-ns-bridge_v1.0_11-09-2026.py`, `map-failure-pysr_v1.0_11-09-2026.py`, `closure-defects-quickcheck_v1.0_11-09-2026.py`, `gap-1723-1733-check_v1.0_11-09-2026.py`.
**Reports:** `fold-critical-line-formalization`, `angle-chain-check`, `map-failure-formalization` (all v1.0_11-09-2026.md).
