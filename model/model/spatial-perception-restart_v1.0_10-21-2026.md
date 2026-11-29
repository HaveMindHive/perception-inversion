# Spatial perception as inversion: restart (10-21-2026)
After the root-error review. Back on tUrUq's question: **perceiving is the inversion; each person's perceived world is a Geocosmos-style map of the physical one.**
Check script: `scripts/spatial-perception_v1.0_10-21-2026.py` (ALL PASS).
Every check can fail. Two checks in this file's first version did fail or could not fail, and both were fixed in the open:
- a grid test too coarse for its own tolerance, replaced by an exact symbolic test;
- a power-law "test" that divided a number by itself, removed and stated as a definition.

## Setup (Abdelkader's geometry, perceiver's bubble in place of the Earth)
- The bubble is a sphere of radius **a**, a physical length.
- The perceiver stands on the bubble.
- Physical point P maps to P' = a²P/|P|².
- **Proposed meaning of a: the perceived horizon.** It is the distance everything infinitely far is perceived at (result 3).
- In fold units Q = a² by the verified identity (F+1)(Q-n) = Q. **This still needs tUrUq's unit choice.**

## Results (exact)
1. **Perceived distance** d' = a·d/|CP|. Along the bubble's normal this is a·d/(a+d).
2. **Near the perceiver the map is a mirror.** A ray's image leaves the perceiver along the mirror of the physical ray across the tangent plane: a virtual image, the scene placed "behind the glass".
3. **Finite horizon.** Everything infinitely far is perceived at distance a, in every direction.
4. **Direction dependence: the one prediction specific to inversion.** At equal physical distance, objects along the normal are perceived nearer than objects off to the side by the factor (a+d)/√(a²+d²). That factor peaks at **exactly √2 at d = a** and returns to 1 both near and far. An isotropic law (power law or any f(d)) has none of this by definition.

## A choice the model cannot make for itself: how perceived position is read
| | Reading A: the perceived scene IS the image P' | Reading B: physical direction, distance \|P'-O\| |
|---|---|---|
| Shapes of small objects | preserved (depth/width = 1) | depth compressed by a/(a+d) |
| Far field | every direction converges to ONE point, the centre | a dome of radius a around the perceiver |
| Experience match | does not match a sky seen in all directions | matches a finite sky dome |

Reading B matches everyday experience of a finite dome; reading A is the purer "perception IS the inversion".

## Not counted as evidence (genericness checks)
- Size-distance invariance holds by construction under reading B, for any law.
- Depth compression growing with distance separates inversion from a power law, but **not** from other saturating laws.
- The direction effect vanishes at infinity, so this model as it stands does **not** explain the moon illusion. That would need a non-spherical bubble.

## Decisions for tUrUq
1. **Reading A or B?** What is perceived: the image itself, or the image's distance along the line of sight?
2. **Orientation:** does the bubble's normal point up (like Abdelkader's observer on the Earth) or along the gaze?
3. **What a is physically:** the perceived horizon (proposed)? Its unit fixes Q = a².

## Pre-registered tests (only after 1-3 are decided)
- **Direction dependence.** Perceived distance at equal physical distance differs between the normal and the side by (a+d)/√(a²+d²), peaking at √2 at d = a. Dead if no direction dependence of that shape is found, or if it peaks somewhere a single a cannot fit.
- **Depth compression (reading B).** Depth/width = a/(a+d) with the same a as the distance law. Dead if the ratio is constant with distance, or needs a different a.

## Update: spheres, lensing and the moon (10-21-2026, `scripts/sphere-inversion-moon_v1.0_10-21-2026.py`, ALL PASS)
tUrUq:
- "We perceive spheres... both spheres and inverted... our round eyes and brains only can do spherical. Lensing effects would be inversions for perceived moon size. The effect is just seen as opposite."
- "The bubble always faces and heads to the center of focus."

- **Fact (checked):** mapping the visual sphere to a perceived surface by sphere inversion is stereographic projection. It is conformal, so the moon stays round.
- **Zenith-centred bubble** (axis up, like Abdelkader's observer): perceived size = 2/(1 + sin e) of the zenith size, where e is elevation. That gives **exactly 2× at the horizon, falling with elevation, moon perfectly round**. A non-inversion (gnomonic) map also enlarges, but stretches the moon; enlargement with roundness is what only inversion gives. The "both" (geometric-mean) version gives √2 at the horizon.
- **Focus-centred bubble (tUrUq's rule):** whatever is fixated always sits at scale 1. **A fixated moon is the same size at every elevation, so this mechanism gives NO moon illusion when you look at the moon.** Objects off focus are enlarged by 2/(1+cos θ): 1.07 at 30°, 1.33 at 60°, 2 at 90°.
- **Tension (for tUrUq):** the moon-size inversion works only with the bubble's axis up, while the stated rule points the axis at focus. Options:
  - two spheres act at once ("both"): a body/ground sphere (axis up) and the gaze bubble (axis on focus);
  - the illusion comes from the bubble *heading* toward focus (motion), which is not modelled yet;
  - the moon illusion is not this mechanism.
- **Bug found and fixed in the open:** the first run measured an azimuth step at the zenith, where it has zero length (0/0 = nan).
- **Pre-registered (before any data):**
  - Zenith version: dead if the illusion's elevation curve does not fall like 2/(1+sin e) or its square root.
  - Focus version: dead if objects of equal angular size away from focus are not perceived larger by 2/(1+cos θ).

## Update: the focus snapshot (10-21-2026, `scripts/focus-snapshot_v1.0_10-21-2026.py`, ALL PASS)
tUrUq: "Perception has a focus. We head in the direction we face when we do it effectively; we are 'trusting' when we do anything else. Peripheral is possibility. Focus can and does shift constantly, so it is a static-state phenomenon, only something that has meaning in a snapshot of time."

**Model:** each snapshot is the visual sphere inverted about the point directly opposite the focus. Nothing moves inside a snapshot.
- **Scale with angle from focus: 2/(1+cos θ).** It is 1 at the focus, 1.33 at 60°, 2 at 90°, 4 at 120°, about 15 at 150°, and unbounded directly behind (the inversion centre). The 179° row differs from the formula by 0.006% because of the finite step near the pole, inside the stated tolerance.
- **Area:** the front hemisphere becomes a finite disc of exactly 4π, twice its own area. The back hemisphere fills the whole rest of the plane, without bound.
  In tUrUq's terms, read as raw geometry with naming left to him: **focus is the one undistorted point; the periphery grows; what lies behind is unbounded.**
- **A focus shift is a Mobius map between snapshots.** Cross-ratio is preserved to 3.7e-14. The control, flat perspective, fails the same test (error 31), so the test is not vacuous. Snapshots are conformal pictures, and changing focus is a jump between them, not motion inside one.
- **Moon (consequence of this rule):** a fixated moon has the same scale at every elevation, so this snapshot map does not produce the moon illusion. Anything off focus is enlarged by 2/(1+cos θ).
- **Pre-registered:** dead if objects of equal angular size away from focus are not perceived as enlarged following 2/(1+cos θ). That is the one quantitative claim the snapshot model makes about seeing.

## Update: the moon is behind the atmosphere (10-21-2026, `scripts/moon-behind-atmosphere_v1.0_10-21-2026.py`)
tUrUq: the focus snapshot should not make the moon illusion "because the moon is behind the atmosphere."
- **Model:** the moon is perceived on the atmosphere's sphere (radius R+h), seen from the surface. Its distance is s(e): h overhead, about √(2Rh) at the horizon. The bubble's inversion law compresses that distance: d' = a·s/(a+s). Perceived size, relative to the zenith moon, is M(e) = d'(s(e))/d'(h).
- **Control:** without the inversion law the horizon/zenith ratio is √(2R/h), about 39 for h = 8.5 km. The flattened dome alone is not moon-illusion sized; the inversion law brings it down to the observed scale.
- **Family:** away from the horizon, M(e) = (a+h)/(a·sin e + h), and the horizon value is about 1 + a/h.
- **Special member a = h** (bubble horizon = the atmosphere's height overhead): M(e) = 2/(1+sin e). This is the same curve as the stereographic sphere inversion, reached by a different route.
  - For realistic h (8.5-20 km) the match holds within 1% above 10°, and the horizon value is 1.92-1.95.
- **Failed first claims (kept on record):** "within 1% for all h" and "horizon 1.9-2.0 up to 100 km" both FAILED at h = 100 km (3% off at 10-20°, horizon 1.84) because of Earth curvature. The claims are restated as h-dependent; the tolerance was not loosened.
- **Free choice, stated:** a = h is a choice. It is natural (the bubble reaches the sky overhead) but not derived. With a free, the horizon value fits anything, so **the test is the SHAPE of the elevation curve, not the horizon number.**
- **Pre-registered (before data):** dead if the illusion vs elevation is not of the form (a+h)/(a·sin e + h) for any single a/h. For a = h specifically, dead if the horizon illusion is clearly below about 1.9 or the 30° value is not about 1.33.
