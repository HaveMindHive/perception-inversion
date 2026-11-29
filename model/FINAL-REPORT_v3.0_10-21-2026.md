# Inverted Perception Model: Report v3.0 (10-21-2026)
Third pass. It covers everything after the root-error review (`REVIEW-root-errors_v1.0_10-21-2026.md`): the work went back to the original spatial question. Reports v1.0 and v2.0 stay as the record. Where they say c is local or the now is derived, read the review first.

Scripts behind every result in this report were rerun for this report: `spatial-perception`, `sphere-inversion-moon`, `focus-snapshot`, `moon-behind-atmosphere` all end ALL PASS.

## A. The question
tUrUq: perception itself is the inversion, not the Earth or the sky. Each perceiver's world is a Geocosmos-style map of the physical one. Round eyes and brains can only do spheres, so we perceive spheres both ways, as spheres and inverted.

## B. What was wrong before, and what stands
**Withdrawn** (details in the review):
- **"c is local"** came from misreading Abdelkader's coordinate speed c·(r/a)² as a physical speed. Measured with local rulers it is c everywhere.
- **"Derived" local c** was a chosen synchrony convention; its round-trip test could not fail.
- **Q** was used both as a length and as a length squared.
- Several **"discoveries"** were generic number theory.

**Stands:**
- the paper rebuild (eqs 1-16);
- the mirror-line algebra: fold = two inversions, fixed points 0 and Q-1, the 4/Q gap, offset = one Geocosmos step;
- the RAMTORQ closure.

## C. Results of this pass
### 1. The perceiver's bubble (spatial restart)
The perceiver stands on a bubble sphere of radius a. A physical point P is perceived at a²P/|P|².
- **Perceived distance** is d' = a·d/(a+d) straight out. Everything infinitely far is perceived at distance a: a finite horizon, the same in every direction.
- **Up close, the map is a mirror.** The scene is placed "behind the glass".
- **The one prediction only inversion makes: direction dependence.** At equal physical distance, things straight out along the bubble's axis are perceived nearer than things to the side. The factor is (a+d)/√(a²+d²): 1 up close, 1 far away, and **exactly √2 at d = a** (checked symbolically). A plain distance law cannot do this.
- **Two readings, not yet chosen:**
  - A: the perceived scene is the image itself. Shapes are kept, but every far direction collapses to one point.
  - B: the image's distance along the line of sight. This gives a finite sky dome, and depth is squashed by a/(a+d).

### 2. Spheres, inversion and the moon
- **Inverting a sphere onto a surface is stereographic projection.** It is conformal, so round things stay round.
- **Bubble axis pointing up:** perceived size is 2/(1+sin e) of the overhead size, where e is elevation. That gives **exactly 2× at the horizon, and the moon stays round.** A flat-perspective map also enlarges, but it stretches the moon. Enlargement plus roundness is what only inversion gives.
- **Bubble axis on focus** (tUrUq: "the bubble always faces and heads to the center of focus"): whatever you fixate sits at scale 1, so a fixated moon gives no illusion.

### 3. The focus snapshot
tUrUq: focus is a static-state, snapshot-only phenomenon; peripheral is possibility.

Model: each snapshot is the visual sphere inverted about the point directly behind the focus.
- **Scale at angle θ from focus is 2/(1+cos θ):** 1 at focus, 1.33 at 60°, 2 at 90°, 4 at 120°, unbounded directly behind.
- **The front hemisphere becomes a finite disc twice its own area (4π).** The back hemisphere fills the whole rest of the plane, without bound.
- Raw geometry, naming left to tUrUq: **focus is the one undistorted point, the periphery grows, and what lies behind is unbounded.**
- **A focus shift is a Mobius map between snapshots.** Cross-ratio is preserved to 4e-14. Flat perspective fails the same test (error 31), so the test has teeth. Changing focus is a jump between pictures, not motion inside one.

### 4. The moon is behind the atmosphere
tUrUq: the focus map should not make the moon illusion "because the moon is behind the atmosphere."

Model: the moon is seen on the sphere of the atmosphere. That sphere is h away overhead and about √(2Rh) away at the horizon. The bubble compresses that distance by d' = a·s/(a+s).
- **Control:** without the bubble's law, the horizon moon would be about **39×** the overhead moon. The dome alone is far off.
- **With the law:** M(e) = (a+h)/(a·sin e + h), and the horizon value is about 1 + a/h.
- **When the bubble reaches exactly to the sky overhead (a = h):** M(e) = 2/(1+sin e). That is **the same curve as result 2, reached by a different route.**

| elevation | horizon | 10° | 30° | 60° | overhead |
|---|---|---|---|---|---|
| perceived size (h = 8.5 km) | 1.95 | 1.70 | 1.33 | 1.07 | 1.00 |

- **On record:** two first claims failed. One was a 1% match for any atmosphere height; the other was a horizon value of 1.9-2.0 up to 100 km. At h = 100 km the horizon value is 1.84 and the curve is 3% off. Both claims were restated as depending on h, and the tolerance was not loosened.

## D. Honest limits
- **a = h is a choice.** It is natural but not derived. With a free, any horizon number fits, so **the test is the shape of the curve over elevation.**
- The physical meaning of a, and so of Q = a², still needs tUrUq's unit.
- Results 2 and 4 agree on one curve, but they share the inversion law, so the agreement is not independent evidence.
- "We head where we face (effective), we are trusting otherwise" is not yet in the math. Heading toward focus (motion) is not modelled; snapshots are static.

## E. Pre-registered tests (written before any data)
| model | dead if |
|---|---|
| bubble, direction dependence | no direction dependence of shape (a+d)/√(a²+d²), or a peak no single a fits |
| bubble, reading B | depth/width doesn't fall as a/(a+d) with the same a |
| focus snapshot | equal-size objects off focus aren't perceived enlarged by 2/(1+cos θ) |
| moon behind atmosphere | the illusion over elevation isn't (a+h)/(a·sin e + h) for any single a/h |
| ... with a = h | the horizon illusion is clearly below about 1.9, or the 30° value isn't about 1.33 |

## F. Decisions for tUrUq
1. **Reading A or B:** is what we perceive the image itself, or the image's distance along the line of sight?
2. **What a is:** the perceived horizon? the sky overhead (a = h)? Its unit fixes Q.
3. **Two spheres at once?** A body/ground sphere (axis up, which carries the moon), plus the gaze snapshot (axis on focus, which carries the periphery). Results 2-4 fit together that way.
4. **Next test:** pull published moon-illusion-by-elevation measurements and test the curve's shape against section E. Go or hold?
