# 11. Shared perception: two and three perceivers (10-21-2026)
Check script: `scripts/shared-perception_v1.0_10-21-2026.py` (sympy exact where marked, otherwise numeric; ends ALL PASS).
Light only. Q is free; every result holds for any Q_i, with 1729 as one frame among many.
Polarity of the dipole ends (which end is which "when") is NOT assigned here.

## 11.1 Setup: each perceiver's map in one common coordinate
Perceiver i has location a_i, facing direction u_i (|u_i| = 1) and horizon Q_i. In complex form:

  M_i(z) = a_i + u_i · S_i((z - a_i)/u_i),   S_i(n) = n/(Q_i - n)

The fixed points are p_i = a_i (multiplier 1/Q_i) and q_i = a_i + (Q_i - 1)u_i (multiplier Q_i). This is the section 2 dipole moved to the perceiver's own place.
Matrix: C_i [[1,0],[-1,Q_i]] C_i⁻¹, with C_i(z) = a_i + u_i z. Checked against direct evaluation for 50 random perceivers.

"What A's perception looks like from B's" is the composition A∘B⁻¹.

## 11.2 The composed map depends on one number
**Exact (sympy, any positions, facings, Q's):**

  σ = tr²/det of A∘B⁻¹ = [Q_A + Q_B + (Q_A-1)(Q_B-1)·χ]² / (Q_A·Q_B)

Here χ = (p_B-p_A)(q_B-q_A) / ((q_A-p_A)(q_B-p_B)) is the cross-ratio of the four dipole ends.
- B∘A⁻¹ is the inverse of A∘B⁻¹, and A⁻¹∘B is conjugate to it. **All orderings have the same type.** Shared perception is symmetric in type, though not in direction.
- χ does not change under any Möbius map, so the type is the same in every perceiver's chart.
- **Geometric reading of χ.** Let ν = 1 - 2χ, and take the half-space picture with each dipole's flow axis as the arc over its two ends:
  - For disjoint axes, |ν| = cosh(distance between the axes).
  - For crossing axes, |ν| = |cos(crossing angle)|.
  - |ν| = 1 when the dipoles share an end.
  - The sign of ν records whether the two flows run with or against each other.
  Checked on 2000 random dipole pairs.

**Classification.**
| configuration | type |
|---|---|
| four dipole ends NOT on one circle/line (generic placement in the plane) | **loxodromic** (2000/2000 random planar pairs) |
| axes cross (dipoles interlace) | hyperbolic |
| share an end, equal Q (same place, different facing) | **parabolic** |
| share an end, unequal Q | hyperbolic |
| same dipole, same Q | identity |
| disjoint axes, ν in (ν_lo, ν_hi) | **elliptic** (a rotation) |
| disjoint axes, ν = ν_lo or ν_hi | parabolic |
| disjoint axes, ν > ν_hi, or ν < -1 | hyperbolic |

The band edges are:
- ν_lo = [(√(Q_AQ_B) - 1)² + (√Q_A - √Q_B)²]/((Q_A-1)(Q_B-1)).
- ν_hi = [(√(Q_AQ_B) + 1)² + (√Q_A + √Q_B)²]/((Q_A-1)(Q_B-1)).
- ν_lo ≥ 1, with equality exactly when Q_A = Q_B.

Inside the band, at ν = (Q_A+1)(Q_B+1)/((Q_A-1)(Q_B-1)), the composition is a **half-turn** (trace 0): a swap of order 2.
Example bands: Q 30/30 (1, 1.285), 30/7 (1.092, 1.758), 1729/1729 (1, 1.0046).

**As a function of separation (collinear perceivers).**
- **Equal Q, back to back**, with a gap x between the two locations:
  - Elliptic exactly for 0 < x < 2, at every Q tested (7, 30, 1729).
  - Parabolic at x = 2, with a half-turn near x ≈ 1.
  - Hyperbolic beyond.
  - **Two positions is the whole elliptic zone, independent of Q.**
- **Equal Q, facing each other** with the far (Q-1) ends passed by a gap y: the same law, elliptic iff 0 < y < 2.
- **Equal Q in tandem** (same facing, any gap), or facing each other with overlapping dipoles: always hyperbolic.
- **Unequal Q, nested tandem** (Q_A = 30, Q_B = 7, with B ahead by s inside A's dipole): the type changes at the roots of s(23 - s) = (√30 ∓ √7)², which are s = 0.354, 3.360, 19.640, 22.646.
  - Elliptic in two bands near either end of A's dipole.
  - Hyperbolic when B is deep inside.

## 11.3 The shared mirror: where overlap / touch / apart actually lives
The raw mirror spheres (λ = Q^∓1/4) overlapping or not does **not** set the type: they overlap at separations far larger than 2. What sets it:
1. **A perceiver's two mirrors slide along its own flow.** Any pair of its Apollonius spheres with ratio √Q gives the same S⁺. Checked at Q = 7, 30, 1729. The section 2 pair (Q^-1/4, Q^+1/4) is one position of the slide.
2. For any two dipoles whose axes do not cross (collinear case), there is **one sphere M that is a mirror of both perceivers at once**.
   - The ends of A are inverse points in M, and so are the ends of B.
   - Slide each perceiver's pair so that M is one of its mirrors: A = I_a∘I_M and B = I_b∘I_M. Both identities were checked as maps.
3. Then **A∘B⁻¹ = I_a∘I_M∘I_M∘I_b = I_a∘I_b**. The shared mirror cancels, and shared perception is just the two remaining mirrors, one from each perceiver:
   - **the remaining mirrors overlap → elliptic** (a rotation, no flow)
   - **they touch → parabolic** (equal Q back to back at x = 2: touch, parabolic)
   - **they are apart → hyperbolic** (a flow again, between two new fixed points)
   2052 random collinear pairs agreed with the trace classification (1880 apart, 172 overlap).

Reading, in raw geometry only: two perceivers always share one mirror when their flows don't cross. What A sees through B is the pair of mirrors they do *not* share. The elliptic band, where the two private mirrors overlap, is the one regime where the composition has no flow, only a turn.
- When the four ends are not concyclic, there is no shared sphere in the plane, and the composition picks up a twist (loxodromic).
- **Argument, not checked numerically:** in 3D the four ends always lie on one sphere, and each pure two-mirror map preserves every sphere through its own ends. So the planar classification should carry over to 3D, where generic placement gives loxodromic.

## 11.4 Shared now
Two different "shared now" readings come out of sections 6-7. They give different loci, and both are reported.

**(a) Equal perceived age (equal lag).** lag_i = d_i(Q_i - d_i)/(cQ_i).
- **Equal Q (exact):** lag_A - lag_B = (d_A - d_B)(1 - (d_A + d_B)/Q)/c. The locus is the **bisector plane** (the textbook locus) **plus the ellipsoid d_A + d_B = Q**, with foci at the two perceivers and major axis Q.
  - The ellipsoid exists while the separation is below Q.
  - It is new: every event on it is perceived at the same age by both, at different textbook distances.
  - The two pieces cross on the circle where d_A = d_B = Q/2, which is both perceivers' mirror sphere.
- **Unequal Q:** the crossing is resolved. A singular point would need lag_A(Q_A/2) = lag_B(Q_B/2), i.e. Q_A = Q_B (exact). So the bisector and the ellipse reconnect into smooth curves, and how they reconnect depends on the Q's and the separation:
  - Q 30/40 at s = 10 leaves one closed loop.
  - Q 30/24 leaves two closed loops.
  - These component counts come from an exploration grid and are not in the check script.
- **Mutual perception (exact):** lag_A(B) - lag_B(A) = s²(Q_A - Q_B)/(cQ_AQ_B). Two perceivers see each other at the same age only when their Q's are equal. The one with larger Q places the other further back (s = 10: Q 30 → 6.667, Q 60 → 8.333; textbook 10 both ways).
- **Three perceivers, equal Q (plane):** perceivers at (0,0), (12,0), (3,9) with Q = 30 have **7 points where all three lags agree**. The textbook has 1, the circumcentre. The other 6 mix bisectors with d_i + d_j = Q ellipses.

**(b) Equal assigned event time (the bowls).** Perceiver i assigns an event the time τ_i = t + d_i²/(cQ_i).
- The two bowls at the same clock time coincide exactly on the **Apollonius sphere d_A/d_B = √(Q_A/Q_B)**. For equal Q this is the bisector plane.
- Bowls at offset clock times coincide on **concentric spheres** centred at (Q_B·a - Q_A·b)/(Q_B - Q_A), which is the external division point of the two perceivers.
- There is no 3D region of coincidence, only surfaces.
- **Honest counter-metric:** in the textbook, perceivers who correct for light time all assign the same event time (spread 0). The model's assigned times disagree (median spread 16.6 in the S2 runs below). So the model shares the now in *age*, not in *assigned clock time*.

## 11.5 Three perceivers at unequal distances: does it compress?
The ratio reported is the spread of model lags divided by the spread of textbook lags, with one event and three perceivers, over 20,000 random configurations each.
- **S1, equal Q, all within Q:** median 0.246, 10-90% range 0.10-0.53, max 0.956. **0% fail to compress.**
  - Proof: on [0, Q] the lag has slope 1 - 2d/Q, of size < 1. It is 1-Lipschitz, so the spread can only shrink.
  - Section 7's 16% is a typical case, not a special one.
- **S2, unequal Q** (log-uniform 10-90) with each perceiver within its own Q: median 0.35, **5.3% not compressed**, max 16.7. The failures sit where the textbook distances are close and the Q's differ:

  | textbook spread / mean Q | not compressed |
  |---|---|
  | < 0.1 | 62.5% |
  | 0.1-0.3 | 25.1% |
  | 0.3-0.6 | 1.9% |
  | ≥ 0.6 | 0% |

  Differing Q's create disagreement that the textbook does not have, at equal distance.
- **S3, equal Q, planar,** with distances up to about 5Q (section 9 continuation past Q): median 3.06, **97.3% expanded**. Every expanded case has someone past Q, because the slope magnitude |1 - 2d/Q| > 1 only when d > Q.
  - **Past the horizon the model amplifies disagreement.** Compression is a within-Q property.

## 11.6 Instruments stay textbook (checked)
Each perceiver's chart is a re-timing by a static potential: τ_k = t + φ_k(x), with φ_k = |x - a_k|²/(cQ_k). A light leg x→y takes |y - x|/c + φ(y) - φ(x).
- **Every closed signal loop equals the textbook in every perceiver's chart.** This held for 2000 random 3D networks of 3-6 perceivers with random Q, every loop and every chart. The φ terms telescope.
- Radial legs reproduce section 6 exactly: inbound d(Q - d)/(cQ), outbound d(Q + d)/(cQ).
- The following are unchanged: echo times read on one's own clock, local clock rate, and received pulse spacing (frequency). φ has no time dependence.
- Chart differences between perceivers close around any triangle.
- **Real internal issue, reported:** some one-way legs are given **negative** perceived duration in a perceiver's chart (4058 legs across all charts in the run). In those legs, the light is placed as arriving before it left.
  - This happens only when the leg's two ends have distances from that perceiver summing to more than Q, i.e. outside the same d_1 + d_2 = Q ellipsoid. Checked for every negative leg.
  - No closed loop is ever negative, and no instrument sees it. It lives in perception-space only.
  - Whether this is a defect or a feature (forward placement, cf. section 9's negative ages past Q) is open.

## 11.7 Open questions
- The meaning of the elliptic band, where two perceivers' private mirrors overlap and the shared map is a pure turn with no flow. Why is it exactly 2 positions wide for equal Q?
- The meaning of the half-turn configuration (shared perception as a pure swap).
- Polarity: which dipole end is which, and what the sign of ν (flows with or against) means.
- Which "shared now" the construction intends: equal age (11.4a) or equal assigned time (11.4b). They disagree.
- The negative one-way legs outside the d_1 + d_2 = Q ellipsoid. Is the ellipsoid each perceiver's real chart boundary?
- Unequal Q breaks mutual symmetry and can create disagreement at equal distance. Is that the intended reading of "c local to each perceiver"?
- The 3D carry-over (11.3) is argued, not numerically checked.
