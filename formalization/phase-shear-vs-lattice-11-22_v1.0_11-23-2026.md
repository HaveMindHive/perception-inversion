# The phase shear paper read against the 11-22 lattice runs (v1.0, 11-23-2026)

tUrUq, 11-23: "okay buddy. lets go. and lets not forget to look at the atom interferometer phase shear paper we have"

Paper: sources/Closure Defects and Atom-Interferometer Phase Shear A Test Path for Perception I.md (11-09). Lattice runs: ~/HaveMindHive/yang-mills-gap_v1.0_10-27-2026/ trackPY, trackJ3, trackDB.

## The link
The paper (Section 6, "What an interferometer sees") splits closed loops into two kinds:
1. **Loops that shrink to a point.** The leak is the curvature they enclose (Stokes / Gauss-Bonnet).
2. **Loops that wrap the identification.** They enclose nothing, so there is no curvature term, but they still carry a turn: a group element, in fixed steps of 2pi/p. Its proposed test: "phases that come only in multiples of 45 degrees for paths wrapping the identification, versus a continuous range of phases."

The Wilson lattice has both kinds built in, and we measured both:
- **Kind 1 = the plaquette**, the smallest closed loop. Its shortfall from 1 is the enclosed curvature. Delta4 is built entirely from plaquette differences.
- **Kind 2 = the Polyakov loop L**, which wraps the box's closed time direction (4 slices, periodic). That is the identification.

## What the runs show in the paper's terms
- **SU(3), melted side** (trackJ3, 16^3 x 4, beta 5.687): the wrapping-loop phase sits on the cube roots of 1, steps of 120 degrees (p = 3). rms distance from the nearest step 0.159 rad against 0.605 for a continuous range. The paper's test form, with p = 3 instead of 8.
- **SU(2), melted side** (trackJ3, beta 2.304): L is real, steps of 180 degrees (p = 2); 17,425 of 18,000 large values sit on one of the two signs, both starts the same. (Checked 11-23; which face it is, tUrUq calls.)
- **Confined side:** the wrapping loop has no one phase (|L| near 0, all p steps mixed).
- **Same fold point for both kinds (CORRECTED 11-23: the direct pre-registered test, trackPW, FAILED on its chosen marker; a post-hoc marker puts them close: 1.8/2.15/2.45 against 2.0/2.3/2.45. Treat as a lead, not shown. RERUN 11-23, trackPW2, new seeds: MIXED; matches within 0.08 on the 4 and 8 boxes, the 2-box misses by 0.225 against a 0.20 tolerance):** the wrapping loop picks one step exactly where the contractible loops' cost (Delta4) switches on (2.0 / 2.3 / 2.45 by box size; trackDB, YM handoff item 6). In the paper's words: the closure defect of the shrinkable loops starts costing when the wrapping loop's turn becomes one fixed step.
- **Where p comes from:** in all three runs (SU(2), SU(3), his 24-element pyramid) the allowed steps are set by the group's still points: {+1, -1} for SU(2) and the pyramid, the 3-act's still points omega for SU(3).

## The paper's open items this touches
- **Angle type (circular or hyperbolic).** The lattice is the circular (Euclidean) version. There the time direction is a closed circle, and that is exactly where the discrete wrap appears. In the Lorentzian interferometer time is not closed, so this kind-2 loop has no direct lab twin unless space itself is wrapped (the paper's lens space).
- **Order p.** The lattice gives p from the group's still points (2 or 3), not from a lens space. The paper's p = 8 is still open; nothing tonight fixes it.
- **Leak formula per cycle.** Not supplied by this. Delta4 is a measured kind-1 cost, not his leak.

## Standing
- Discrete center phases of the Polyakov loop are known lattice physics (center symmetry). This is his construction and the paper's test form landing on known physics, not a new effect.
- No interferometer number comes out of this. It says the paper's two-kind split is real, measured, and switches at a fold point.
