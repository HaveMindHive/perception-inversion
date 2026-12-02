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
- "they are the same but not perceived to be the same, exactly as you find perception in a mirror", and "mirrors always show a facing change".
- "the time lag is not real, it's a two-way perception".

## Correction from the author (11-28-2026)

The first build below used plain spheres as the observable and put the 0 at the middle of the leg. The author corrected it: "the "now" appears when we have an observer, and it's a singular now composed of the doughnut-shaped overlap and the now is a focal point that only observer and its spheres can comprehend. it is a timeless now". Rebuilt from his words (`construction-v2/`): the circle of one (C = pi, diameter 1 lss) with the observer on its rim, rotated into past and future so the far end reaches 1 lss, is forced to be the horn torus. It is the only doughnut whose overlap is a single point, and that point is the observer. "three is that pulse overlapping to share a now, which is the diameter line between observer (stationary) and observer/operator". 

### His 3: one shared system (`construction-v3/`, exact sympy)

The author's correction: "it's a shared system, not two individual systems overlapping. It's shared reality, not concurrent individual realities". An earlier version here gave each observer its own doughnut and reported where they crossed; that was a misbuild and is withdrawn.

One circle of one (diameter 1 lss) holds both observers at the two ends of its diameter: the stationary observer O and the observer/operator O'. One doughnut, the circle turned about the tangent at O:

- O is the doughnut's single focal point (its timeless now); O' sits on its outer reach, 1 lss away. The shared now is the diameter line O to O'.
- The operator's past and future path is that outer reach: every swung position stays 1 lss from O.
- At the 60 degree swing the projected operator P+- = (1/2, 0, +-sqrt(3)/2) is 1 lss from both observers; P+ and P- are sqrt(3) apart, 120 degrees at O.
- The hidden third above the axis, (1/2, sqrt(6)/3, sqrt(3)/6), is 1 lss from O, O' and P+, outside the doughnut.

### Machine-checked (`lean/`, Lean 4 + Mathlib)

Every result below is a theorem in `lean/SharedNow_v1.1_11-28-2026.lean`, checked by the Lean kernel with only the standard axioms (propext, Classical.choice, Quot.sound): no sorry, no native_decide, nothing assumed.

- `doughnut_focal`: the iris plane cuts the one doughnut into the past and future circles of one, touching only at the observer, the focal point.
- `operator_path`: every swung position of the observer/operator is on the doughnut, 1 lss from the observer.
- `silent_positions`: the two C = 2 pi reach circles cross exactly at the past and future positions, on the doughnut and 1 lss from both observers.
- `hidden_third`: the hidden observer is 1 lss from the observer, the observer/operator and the future position, outside the doughnut.
- `tick`: the right-handed turn about the now line ("time is the right handed ness") fixes both observers and carries the hidden observer onto the silent observer.
- `tick_never_returns`, `silent_only_tick`: over all of time, forward and back, the silent observer is the only tick on the doughnut.
- `mirror_is_time_reversal`: the mirror sends tick k to tick -k and leaves the silent observer fixed.
- `focus_past`: "the focus is the past": from the past, the future (sqrt 3) and the hidden observer (sqrt 2) are outside the perception sphere; both observers sit at exactly 1.
- `any_scale`: all of it holds at every size L > 0 ("it can be scaled to anything").

The tick is proved as the turn itself, applied k times; it is not separately tied to the textbook cosine formula, which the result does not need.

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
- `lean/` the machine-checked formalization and its axiom report

Run: `python3 construction/shared-now-his-construction_v1.0_11-28-2026.py` and `python3 perception-energy/perception_quantum_energy_v1.0_11-27-2026.py` (needs sympy).

## Cite

Rayn-McLean, Turaq. Shared now: a precise shared now from the observer and operator construction, computed exactly. Zenodo, 2026 (all versions; v4.0: 10.5281/zenodo.24638272). https://doi.org/10.5281/zenodo.24635025

## Credit and license

Construction and definitions: Turaq Rayn-McLean. Computation made with Claude (Anthropic) under his direction. Apache-2.0.
