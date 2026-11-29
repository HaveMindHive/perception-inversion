# 12. Three-axis version (10-21-2026, check: `scripts/three-axis_v1.0_10-21-2026.py`, ALL PASS 91/91)
Open question from section 3: are r7, r13, r19 three two-mirror pairs, one per axis, each with its own Q?
Built here as: one two-mirror map S+(n) = n/(Q-n) per fold axis (Q = 7, 13, 19), acting on a position's
fold residues (fold decomposition p -> (p mod 7, p mod 13, p mod 19)). Every number below is exact (Fractions)
unless marked float. Light only.

**Choices made (open for tUrUq):**
- Per-axis distance is the fold residue u = p mod Q. This is the section 8 "orders" reading (R1) applied per axis.
- Counter-rotation is a step of (-1, +1, +f) on (r7, r13, r19) per tick. "Fast" for r19 is the rate f; tested f = 1, 2.
- Combined age is the plain sum or the signal-weighted sum (weights 1/7, 1/13, 1/19, normalized).

## 12.1 How the three maps combine on the 1729 cube
Three candidates were tried.
- **(a) Modular shadow + fold recomposition. CLOSES.**
  - Reduced on its own residues, each prime axis map is a pure dipole projection: 0 -> 0, and every other residue -> Q-1. The two-mirror flow, seen modulo its own Q, is only its two ends.
  - Recomposed over the three axes, the image is exactly the 8 cube corners {0, Q-1}^3: positions 0, 455, 532, 741, 987, 1196, 1273, 1728.
  - It is defined at every position. The single-line S+_1729 reduced mod 1729 is undefined at 49 positions.
  - It agrees with the single line on all 1296 positions where no residue is 0.
  - Where an axis sits at 0, the single line reads one order deeper on that axis: k/(1729/Q - k) mod Q, with k = p/Q.
    So the two agree there only when p ≡ 0 mod Q² (for example 49, 169, 361). Example: p = 7 gives single line (1, 12, 18) and three-axis (0, 12, 18).
  - (First run claimed disagreement at every zero-residue position. That was false: 46 agree. It was corrected to the exact rule above.)
- **(b) Dipole charts. CLOSES.**
  - Send each axis's dipole (0, Q-1) to (0, ∞) with phi(n) = n/(n-(Q-1)). Each axis becomes the dilation z -> z/Q.
  - The three dilations compose to z -> z/1729, which is S+_1729 in its own dipole chart. The rates multiply.
  - With r7 run backward (the inverse map), the chart rate is 7/247, not 1/1729. **Open:** whether the backward sign enters the rate, or only the phase (see 12.2).
- **(c) Direct composition on one line. DOES NOT CLOSE.**
  - In all 6 orders the multiplier at 0 is exactly 1/1729.
  - But the pole sits at 1729/267 up to 247/15 (6.5 to 17.5), never at 1729, and the far fixed point is never 1728.
  - The three axes are not three mirrors stacked on one line.

## 12.2 Counter-rotation and perceived age
- **One orbit covers the whole cube.** The walk (-1, +1, f) visits all 1729 cells in one orbit for f = 1 and f = 2.
  - As a scalar step, r7-backward is fold_recompose(-1, 1, 1) = 1483 ≡ -246 (f = 1), or 1028 ≡ -701 (f = 2).
  - The time-vector phases (-d/7, d/13, f·d/19) have minimal period 1729.
- **Per-axis perceived age** is a_i(p) = u(Q-u)/(cQ) with u = p mod Q. The maxima are 12/7, 42/13 and 90/19, each equal to (Q²-1)/(4Q).
- **Reversal is invisible in age:** age(Q-r) = age(r) exactly. Counter-rotation shows in phase (direction) only, never in perceived age.
- **Combined age** (vector, sum or weighted sum) has minimal period 1729.
- **The lag numerator closes under fold recomposition:** p(1729-p) mod 1729 = fold_recompose(r_i(Q_i - r_i) mod Q_i) for every p. The lag values themselves do not:
  - The three-axis summed age peaks at 16740/1729 ≈ 9.68, the sum of the three axis maxima, reached together at 8 positions.
  - The single-line Q = 1729 peak is 432.25, 44.6 times larger.
  - Correlation across the cube is +0.0001 (float).
  - **A three-axis perceiver and a single-Q=1729 perceiver are different perceivers. Which one applies is open.**
- Position 1728 = (6, 12, 18) = (-1, -1, -1): every axis is at age (Q-1)/(cQ), "almost now" on all three at once. Position 0 is now on all three.

## 12.3 Now / bubble width
- **Per axis:** gap = 4Q/(Q²-1), so Q·gap = 4.083, 4.024, 4.011 (the 4/Q now on each axis).
- **Joint now:** the cells where all three axes are in their now strip are exactly 8 = 2·2·2. These are 123, 332, 409, 864, 865, 1320, 1397, 1606, and their fraction 8/1729 = Π(2/Q_i).
  - They are the same 8 cells where combined age peaks.
  - They include 864 and 865, the single-line mirror-plane straddlers, so the single-Q now sits inside the three-axis now.
- **Width:** 1729·Π gap_i = 64·1729²/Π(Q_i²-1) = 65.90, which tends to 64 = 4³. **The 4/Q form does not come back on the combined cube. What comes back is 4³/Q:** the now is a cell with three per-axis widths, not one width.
  - Geometric-mean width (float) = 4/∛1729 = 0.3333, with ∛1729 = 12.0023 (1728 = 12³).
  - Flagged as a number only, not interpreted.

## 12.4 Horizon
- The combined horizon (the minimal period of everything above) is lcm(7, 13, 19) = 1729.
- The dipole-chart rate is 7·13·19 = 1729.
- The two readings agree **because the axes are pairwise coprime**. This is consistent with "1729 = horizon, local per perceiver": a perceiver with another triple has horizon lcm(triple).

## 12.5 Round trip
- **Per axis, first order:** d/(cQ/(Q+u)) + d/(cQ/(Q-u)) = 2u/c exactly.
- **Orders past Q:** 0 ≤ age ≤ 2d/c on every axis for d up to 1728. The 2d/c there holds by construction, as in section 8.
- **All three axes give the same round trip,** so instruments cannot tell the axes apart. Perception can.
- **Combined:** an affine mix of the axes (weights sum to 1) keeps 2d/c exactly. Two mixes break it:
  - the raw signal weights 1/7, 1/13, 1/19 (which sum to 0.28);
  - multiplying the axis speed factors.
  So the axes may combine only as a normalized weighted mix if instruments are to read the textbook.

## 12.6 Coupling gcd(Qi,Qj)/Qj
- Knowing r_i leaves exactly Q_j/g values of r_j open, so **coupling = g/Q_j = 1/(that count)**, checked for every ordered pair.
- For 7, 13, 19 (g = 1) the coupling is 1/Q_j, the same number as the axis signal strength. This is the deafest possible coupling.
- **Counter-rotation is allowed exactly when gcd(Qi,Qj) divides (δi - δj),** checked by brute force for f = 1..5 on every triple.
  - Backward against forward needs gcd | 2.
  - On 7, 13, 19 any directions are allowed.

## 12.7 Other triples: what is general, what is specific
| triple | coprime | horizon lcm | product | recomposition | joint now | maxima together | counter-rot f=1 / f=2 |
|---|---|---|---|---|---|---|---|
| (7,13,19) | yes | 1729 | 1729 | yes | 8 | yes | yes / yes |
| (2,3,5) | yes | 30 | 30 | yes | 4 | yes | yes / yes |
| (5,7,11), (3,5,7), (11,13,17) | yes | = product | | yes | 8 | yes | yes / yes |
| (4,6,9) | no | 36 | 216 | no | **0** | no | yes / no |
| (6,10,15) | no | 30 | 900 | no | **0** | no | no / no |
| (7,14,21) | no | 42 | 2058 | no | **0** | no | no / no |

- **General (any pairwise-coprime triple):**
  - the horizon equals the product;
  - fold recomposition exists;
  - the joint now is the product of the per-axis now counts;
  - all axis maxima are reached together;
  - counter-rotation closes.
- **General (any prime axis):** the modular shadow is a pure dipole projection. On composite axes it is not (for example Q = 4: S+(2) = 1, exact unity).
- **Coupled triples:**
  - the horizon shrinks to the lcm while the dipole-chart rate stays the product, so the two horizon readings split;
  - there is **no joint now at all** (for (4,6,9), unity at 2 mod 4 forces even and unity at 3 mod 6 forces odd);
  - some counter-rotations are impossible.
- **Specific to 7, 13, 19:** nothing structural that (5,7,11) or (11,13,17) lacks. What it has is three odd prime axes, so each axis has a fractured now (no exact unity) and the joint now is 8 cells (2³), against 4 for (2,3,5), which has an even axis.

## 12.8 Open questions (tUrUq's call)
1. Does r7's backward rotation enter the rate (7/247) or only the phase (age-invisible)?
2. What does "fast" mean for r19: the rate f, a doubled map S+∘S+ (rate Q²), or something else?
3. Which perceiver is the bubble: three-axis (age at most ≈ 9.7, now = 8 cells, width ~4³/Q) or single-line Q = 1729 (age at most 432, width 4/Q)?
   Or is the single line the xy-shadow of the three-axis one (its now does sit inside the three-axis now)?
4. On a zero-residue axis the single line reads the next order, while the three-axis map reads 0. The author's notes single out zero-residue triples. What that means here is not assigned.
5. Combined age weights: plain, signal-weighted, or other. Any normalized mix keeps the round trip.
