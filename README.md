# Shared now

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24635025.svg)](https://doi.org/10.5281/zenodo.24635025)

A precise shared now, built from Turaq Rayn-McLean's observer and operator construction and computed exactly.

Physics has no accepted definition of a "now" that two observers share. This repository takes the construction Turaq Rayn-McLean described (the observation number line, November 2026) and computes it with exact arithmetic. Every modeling step cites his own words. The math underneath is known geometry and is credited below; the construction and its reading as a shared now are his.

## The construction (his words)

- An observer is fixed and an operator moves, always 1 lss apart: "simultaneously 1 lss from the observer at all times, the static now".
- The now is the line between them: "they define the now as the axis that is the diameter leg".
- The operator swings 30 degrees into past and future with the observer as the hinge. One swung position is "-" and one is "+".
- A hidden third position, 1 lss from all three and above the axis, completes the equilateral triangle pyramid.
- "the now is shared overlap", where the spheres of observable from each observation point meet.
- "they are the same but not percieved to be the same, exactly as you find perception in a mirror", and "mirrors always show a facing change".
- "the time lag is not real, its a two way perception".

## Correction from the author (11-28-2026)

The first build below used plain spheres as the observable and put the 0 at the middle of the leg. The author corrected it: "the "now" appears when we have an observer, and its a singulare now composed of the doughnut shape overlap and the now is a focal point that only observer and its spheres can comprehend. it is a timeless now". Rebuilt from his words (`construction-v2/`): the circle of one (C = pi, diameter 1 lss) with the observer on its rim, rotated into past and future so the far end reaches 1 lss, is forced to be the horn torus. It is the only doughnut whose overlap is a single point, and that point is the observer. "three is that pulse overlapping to share a now, which is the diameter line between observer (stationary) and observer/operator". 

### His 3: two doughnuts, one shared now (`construction-v2/`, exact sympy, 9 of 10 pre-registered predictions held)

The stationary observer O = (0,0,0) and the observer/operator O' = (1,0,0), 1 lss apart along the diameter of now, each with its horn-torus pulse, mirrored ("directly across, a mirror image").

- The two doughnuts differ by exactly 2(2x - 1)(x^2 - x + y^2 + z^2): they touch all the way round the circle of one, and cross on one curve in the mirror plane x = 1/2.
- That shared-now curve is a Cassini oval, (y^2 + z^2)^2 + (y^2 - z^2)/2 = 3/16, with foci (1/2, 0, +-1/2) and distance product 1/2, exactly on the convex borderline (flat at its tips).
- Its past and future tips are the hinge-projected operator P+- = (1/2, 0, +-sqrt(3)/2), 1 lss from both observers, where the doughnuts cross at 60 degrees. The straight-shifted operator Q+- = (1, 0, +-1) makes 1-lss squares whose centres are the oval's foci.
- From either observer the curve spans 60 degrees each way in time and 45 degrees each way up.
- The hidden thirds above the axis, (1/2, sqrt(6)/3, +-sqrt(3)/6), are 1 lss from O, O' and P+-, sit outside both doughnuts on the sqrt(3)/2 ring, and step arccos(1/3) = 70.5288 degrees round the now axis; with their mirrors the ring closes: 4 arccos(1/3) + 2 arccos(7/9) = 360 degrees.
- Each observer sees the other's doughnut fill exactly a hemisphere, bounded by the plane through itself at right angles to the now, touching only at itself. The mirror swaps the doughnuts with opposite handedness: the facing change.

Known pieces, credited: the horn torus; the spiric sections of Perseus (a plane cuts one torus in a Cassini oval); the vesica; the tetrahedron angle arccos(1/3). We found no source for two mirrored horn-torus pulses meeting on this oval; that result is his construction's.

## First build (superseded where it conflicts with the correction above)

1. **The 0 event.** Two observers 1 lss apart with his C = pi spheres (radius 1/2) meet at exactly one point, the centre of his "one" circle, on the now axis. With his C = 2 pi spheres (radius 1) they meet in a ring of radius sqrt(3)/2 that never touches the axis: "all points are never in the now".
2. **N observers.** They share one exact 0 event only when every 1-lss leg is a diameter of the same C = pi sphere ("directly across"). Then every now axis crosses at that centre. Three observers all 1 lss apart cannot do this, so the rule can fail.
3. **Same ring, two perceptions.** The swing ring is seen 2a wide from the observer and 180 - a from the far end, with tan(thetaO/4) tan(thetaP/2) = 1 for every swing a, and -1 with the facing change.
4. **The shared now is the one both ends see alike.** The overlap ring of the two radius-1 spheres is exactly the 60 degree swing ring, the only ring both ends see the same (120 and 120). This holds only when the observable radius equals the 1-lss leg.
5. **No lag.** With two-way perception and no lag, the simultaneity convention eps drops out entirely: the now does not depend on any clock-sync choice.

A companion folder writes known quantum energies in his fold terms, F(n) = n/(Q - n):
- the zero-point 1/2 is the now of the fold Q = 1;
- oscillator levels n + 1/2 sit at the odd folds Q = 2n + 1;
- every hydrogen line is Q(m - n)/(nm)^2 with Q = n + m;
- neighbouring lines are (4Q/(Q^2 - 1))^2 / Q;
- Casimir 1/120 is the alternating count -1/8 divided by 1 - 2 x 2^3 (his two projections, and the evens as the whole line at scale 2).

These reproduce known numbers exactly. What they add is the reason in his terms.

## What is known math

Two-sphere intersections, the regular tetrahedron and octahedron, the isosceles half-angle identity, and the fact that instantaneous signals remove the simultaneity convention (Norton; Stanford Encyclopedia of Philosophy, "Conventionality of Simultaneity"). The eta and zeta relation behind the Casimir step is classical. We found no prior source that uses this construction as a definition of a shared now.

## Open questions (for the author)

How p/f = 1 and f/p = -1 sit on the "-" and "+" positions, and whether moving frames should be modelled at all. (Answered: the observable is the observer's doughnut; "the focus is always seen as bigger".)

## Layout

- `construction/` pre-registration, script, raw results, report
- `perception-energy/` pre-registration, script, results, round-two answers

Run: `python3 construction/shared-now-his-construction_v1.0_11-28-2026.py` and `python3 perception-energy/perception_quantum_energy_v1.0_11-27-2026.py` (needs sympy).

## Cite

Rayn-McLean, Turaq. Shared now: a precise shared now from the observer and operator construction, computed exactly. Zenodo, 2026 (all versions; v2.0: 10.5281/zenodo.24635255). https://doi.org/10.5281/zenodo.24635025

## Credit and license

Construction and definitions: Turaq Rayn-McLean. Computation made with Claude (Anthropic) under his direction. Apache-2.0.
