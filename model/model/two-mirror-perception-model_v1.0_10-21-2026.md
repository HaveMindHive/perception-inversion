# Two-Mirror Perception Model v1.0 (10-21-2026)
Built from Abdelkader's Geocosmos (1983) and tUrUq's asymmetric mirror number line.
Every structural claim below is checked exactly in `fold-two-mirror-model-check_v1.0_10-21-2026.py`
(Q = 7, 13, 19, 30, 91, 1729, 2001; Q is free, 1729 is one frame).

## 1. What Abdelkader built: one mirror
The Geocosmos is a single inversion, rR = a².
- It swaps inside and outside and reverses sense (handedness flips).
- Applied twice, it gives back where you started. It does not move.
- Measured from the observer, it gives d' = a·d/(a+d).
**That is exactly the converging side of the mirror line: d' = Q·S⁻(d) with a = Q.**
So the Geocosmos is half of the asymmetric mirror line: the S⁻ side, which converges to a horizon.
It has no S⁺ side, the one that diverges to the singularity at Q. That is why it can only
re-describe a static picture, and why it can never be tested: one mirror has no motion.

## 2. The rebuild: two mirrors
- S⁺(n) = n/(Q-n) is S⁻ point-reflected: S⁺(n) = -S⁻(-n).
- **S⁺ is exactly two Geocosmos inversions composed.** The two spheres belong to the family
  around the dipole points 0 and Q-1, with ratios Q^(-1/4) and Q^(+1/4). Their ratio is √Q,
  which is what sets the flow rate Q.
- One mirror reverses sense. Two mirrors restore sense and produce **flow**: a steady motion
  from one fixed point to the other.
- Fixed points: 0 and Q-1, the two [1=-1] positions.
  At one end every step divides by Q (multiplier 1/Q). At the other every step multiplies by Q
  (multiplier Q). The product is 1. (Same ×/÷ pairing as operator/witness; tUrUq assigns which end is which.)
- The mirror plane between the two spheres is at (Q-1)/2, the middle of the line.
  For odd Q the two positions straddling it are separated by 4Q/(Q²-1), so Q·gap → 4:
  **the 4/Q thickness of now falls out of the two-mirror construction.**
  For even Q the middle is exact unity (S⁺(Q/2) = 1).

## 3. The perception reading (slots for tUrUq to assign)
- **Perceiver** = a dipole: two fixed points, 0 and Q-1, plus the two mirror-spheres between them.
  Q is the perceiver's own horizon. It is local, and each perceiver has their own.
- **Perceiving** = the composed map, the flow between the dipole ends, not either mirror alone.
  The world isn't inverted. The inversion is the perceiving: physicality passed through two
  mirrors and arriving as flow.
- **The now** = the mirror plane between the spheres, with width 4/Q.
- **Bubble** = the region between the two spheres.
- **Abdelkader's origin-sphere ρ** (his fix for a pole that can't be physical) = the pole at Q
  inflated to finite size. In the model this is the place to put bubble width or resolution.
  Not built yet.
- OPEN, tUrUq's call: which dipole end is past and which is future; whether r7/r13/r19 are three
  such two-mirror pairs (one per axis, each with its own Q); what ρ is in perception.

## 4. What this predicts (to be defined before testing)
- Single-mirror effects (pure reversal, no flow) vs two-mirror effects (flow, a rate of Q per step)
  should be distinguishable in any perception data that has direction.
- Two perceivers = two dipoles. Composing their maps gives a third map, whose type depends on
  how the spheres sit: overlapping, touching, or separate. This is the next thing to build:
  **what shared perception is in this model.**

## 5. Local c (added 10-21-2026, check: `local-c-check_v1.0_10-21-2026.py`)
tUrUq: two people watching the same distant event share the now; best explained by each person experiencing c themselves; c may not be constant over distance.
- **c is already local in Abdelkader's equations.** Coordinate light speed is c·(r/a)², which equals c exactly on the perceiver's own sphere and nowhere else. Every perceiver measures c where they stand. Away from them it runs slow inside their sphere and fast outside it.
- **One mirror cannot move the now.** Under a single inversion, path length and light speed shrink by the same factor, so travel time is unchanged (39.000000 vs 39.000000). Simultaneity has to come from the second mirror, the flow.
- **Only the closed loop is fixed.** Any split of inbound and outbound light speed with the same round trip fits every measurement. The textbook equal split gives two perceivers at 3 and 11 different lags. A per-perceiver split with inbound light instantaneous gives both lag 0: each sees the event in their own now, and no round-trip comparison between them ever disagrees.
- **Same structure as the two-mirror flow.** Going forward through the two mirrors and back is the identity (closed loop fixed), while the two directions run at Q and 1/Q (one-way legs asymmetric).
- **Limit:** because only closed loops are measurable, no measurement can prove per-perceiver c. By the same fact, no measurement can rule it out.
- **What the model can add:** derive each perceiver's inbound/outbound split from their own Q and the two-mirror geometry, instead of choosing it by hand. Then local c is a consequence of how perceiving is built, not a convention. NEXT BUILD.

## 6. Local c DERIVED (10-21-2026, check: `local-c-derivation_v1.0_10-21-2026.py`, all pass at Q = 7, 30, 1729)
**Postulate (the one choice made):** outbound light runs on the converging side of the mirror line (S⁻, Abdelkader's mirror), and inbound light runs on the diverging side (S⁺, the fold). Each leg's speed factor is that side's local log-slope.
- Average one-way speeds over a leg of length d: **out = cQ/(Q+d), in = cQ/(Q-d)**.
- **Round trip = 2d/c exactly**, because (Q+d) + (Q-d) = 2Q. The two sides of the mirror line are a measurement-safe pair with no adjustment needed. Every round-trip experiment ever done is reproduced.
- Split e(d) = (Q-d)/2Q: textbook 1/2 at the perceiver, 0 at the horizon Q.
- **Perceived lag = d(Q-d)/(cQ)**, always less than the textbook d/c. For d << Q it is the textbook value. The departure grows as d approaches Q: ordinary at short range, strange at scales comparable to the perceiver's Q.
- **The now is a bowl:** T = t + d²/(cQ), centred on the perceiver with curvature 1/(cQ). The textbook now is flat (infinite Q).
- Local one-way speeds along the path: in = cQ/(Q-2r), out = cQ/(Q+2r), and the local round trip is c at every point. **Inbound light becomes instantaneous at r = Q/2, the mirror plane.** The perceiver's own chart is clean out to the mirror plane; past it lies the other side of the mirror.
- **Lag is symmetric about the mirror plane: lag(d) = lag(Q-d).** Two perceivers at d and Q-d from an event share the same now exactly. In the run: d = 14 and 16 at Q = 30 both give 7.467 (textbook gives 14 vs 16). Lag is maximal and flat at Q/2 (Q/4c, half the textbook value), so nearby perceivers there share the now to first order. Events at the horizon (d -> Q) are perceived with lag -> 0.
- **c is local:** same event, same distance 10, Q = 30 vs Q = 60 gives lags 6.667 vs 8.333. Each perceiver's Q sets their own c.
- Swapping the postulate (inbound on S⁻) makes lag larger than textbook, and the shared now disappears. tUrUq's shared-now claim selects inbound = fold side.

**Where it could be seen working:** instruments only measure round trips, which the model leaves untouched. Perception assigns its own time to distant events without a round trip. Studies of audio-visual simultaneity at distance (whether perceived sync shifts with the source's distance) are exactly where a perceiver's own synchrony shows. Recalled, not yet checked: Sugita & Suzuki 2003 (Nature) reported compensation, and later studies disputed it. The model predicts the shape of that shift: d(Q-d)/Q, which is distance-symmetric about Q/2.

## 7. Three unequal distances timed out (10-21-2026, `three-point-timing_v1.0_10-21-2026.py`, Q=30, c=1)
- **A. One event, three perceivers at 5, 12, 24.** Arrival times are 5, 12, 24 in both pictures; instruments see no difference.
  Perceived age (lag): textbook 5 / 12 / 24, model 4.17 / 7.20 / 4.80. **The perceivers' disagreement shrinks to 16% of textbook.**
  The perceiver at 24 is past the mirror plane, and their lag equals that of someone at 6. [ERRATUM: incoming light is NOT instant at the source end there; the local inbound speed is -5/3 c. Instant happens only at exactly Q/2. See Errata.]
- **B. One perceiver, three flashes simultaneous in the textbook frame.** They are judged to have happened at 0.83 / 4.8 / 19.2: the farther, the later.
  What this perceiver calls "all at once" is curved: t = -d²/(cQ).
- **C. Perceived age vs distance** rises to Q/2 (age Q/4) and falls to zero at Q. **The middle distance looks most past; near and far both look present.**
- **D. Sound: WITHDRAWN (tUrUq, 10-21-2026).** Q is not applied to sound. Sound has not been figured out yet: it needs a physical medium to resonate, but "sound" is the sensory experience of whatever sound actually is, not the vibration itself. The audio-visual distance studies are not a test of Q. The sound calculation in the script is kept only as a record.
- **OPEN:** the model is a light/perception model. Cosmic distances lie far beyond any Q, so the line has to continue past Q through the structural folds at 2Q-1, 3Q-1 ([[asymmetric-mirror-axial]]). NEXT theory piece.

## 8. Light past the horizon Q (10-21-2026, `past-Q-extension_v1.0_10-21-2026.py`, rules from RAMTORQ v2.0 sections 6-7)
- **Naive |Q-d| continuation is rejected.** It breaks the round trip (240 vs 120 at d = 2Q).
- **R1, orders:** each order spans Q, and perceived age restarts at every singularity kQ: age = u(Q-u)/(cQ), with u = d mod Q.
  - Exactly now at every kQ.
  - Almost now (0.967 at Q = 30) at every structural fold kQ-1.
  - Never older than Q/4c at any distance.
- **R2, cylinder:** -n and 2Q-1-n are one point. A source at 2Q-1 is identified with the perceiver's own position (age 0).
  - Past Q the ray is on the mirror side. The age formula used there, n²/(c(Q+n)), is my construction and needs tUrUq's check.
  - Ages stay below about Q/2c.
- **Both readings:** the perceived age of light is bounded by about Q/c at ANY distance. At 3x10^10 units, textbook age is 3x10^10 and model age is 3.8 (R1) or 6.5 (R2).
  The far universe is never perceived as billions of years old; perceived age cycles with distance.
  All round trips stay 2d/c, so instruments still read the textbook.
- **OPEN, tUrUq's call:** which continuation is the construction, orders (R1) or the closed cylinder (R2)? And what age rule applies on the mirror side?

## 9. Third way: the circle (10-21-2026, `third-way-circle_v1.0_10-21-2026.py`)
tUrUq: "I don't know about R1 or R2. Maybe something in between or both? Reality is not a binary; there would have to be a third way."
- **Construction:** read every distance through its fold value S = d/(Q-d) and place S on a closed circle (angle phi = 2·arctan S). Nothing is added; this is the line's own closure through its singularity.
- **Four quarter points:** perceiver (S = 0), unity/now at Q/2 (S = +1), singularity at Q (S = infinity), and **infinite distance at S = -1**. Infinite distance does not run off; it lands exactly opposite unity. +1 and -1 sit on one circle.
- **Perceived age on the circle:** age = (Q/2c)·sin phi / (1 + sin phi). This is exact and identical to d(Q-d)/(cQ) in the first order.
- **Structural folds kQ-1** become a sequence S -> -k/(k-1) (-2, -3/2, -4/3, -5/4 ...) that closes on the infinity point -1. This mirrors S- converging to +1 on the other side.
- **Relation to R1/R2:** like R2 it closes, but through infinity at -1, not at 2Q-1. It has R1's fold series, but as a convergence onto -1, not as restarts. Both features are present and neither reading holds as it was.
- **Past the singularity the age flips sign:** -7.2 at 1.2Q, -60 at 2Q, -600 at 5Q. The light is placed ahead of now, and increasingly so toward the infinity point. This is perception-space only; instrument round trips stay 2d/c. Polarity and meaning are tUrUq's call (forward peripheral?).
- **Open:** windings. Repeating the two-mirror passage goes around the circle again, giving a helix (cylinder + orders). Abdelkader himself has the Sun on a slightly conical helix in G.

## Errata from the internal audit (section 13, 10-21-2026)
Confirmed by rerunning the audit script and by hand:
1. **Section 2.** The two-inversion composition is order-dependent: the circle around Q-1 (ratio Q^+1/4) first, then the one around 0 (Q^-1/4). The reverse order gives the inverse map Qz/(1+z). Only the ratio √Q is fixed; the ±1/4 pair is a symmetric gauge choice. The two mirror radii are EQUAL; √Q is the ratio of their positions, not their sizes (section 14).
2. **Section 2.** The 4/Q gap straddles Q/2 (the unity point). It does not sit at (Q-1)/2.
3. **Sections 6-7.** The bowl now is a valid synchrony only out to r < Q/2. Beyond that the local inbound speed cQ/(Q-2r) is negative: light runs backward in the perceiver's chart. The 7A claim "instant at the source end" for the perceiver at 24 was wrong (it is -5/3 c), and the script had hidden it by printing inf. Script fixed.
4. **"Share the now."** Equal age (lag) is exact for d and Q-d. The times the two perceivers assign to the event still differ (98/15 vs 128/15 at Q=30). Which "shared now" is meant, equal age or equal assigned time, is tUrUq's call.
5. **Section 8, R2.** The mirror-side age formula n²/(c(Q+n)) is arbitrary: it carries a factor n/Q with no source and jumps at w = Q. WITHDRAWN.
6. **Section 9.** The circle re-parameterizes the age; it adds no new age law (age is still d(Q-d)/(cQ)). Past Q the inbound time is negative, so the round trip closes only by construction, and section 8's own 0 <= L test fails. The quarter-point structure (0, +1, ∞, -1) stands. The perception reading of negative age past Q is a choice, not a derived result.
7. **verify-geocosmos (16).** The check was tautological. It is replaced by a real derivative test, which passes.
8. **Alternative model surfaced by the audit (literal postulate).** Reading "speed = log-slope" at every point (instead of as leg averages) gives a second exact model: lag = d/c - d²/(2cQ). It is valid all the way to Q, with incoming light instant at Q, but has no d <-> Q-d symmetry. This literal-local reading held flat past Q (age rises to Q/2c and stays there) is the only admissible bounded continuation found. tUrUq to choose between the leg-average model (shared-now symmetry, chart to Q/2) and the literal-local model (chart to Q).
