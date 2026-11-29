# Inverted Perception Model

**Perception is not the world inverted; perceiving is the inversion.** A two-mirror model of perception, built from Mostafa Abdelkader's Geocosmos (1983) and tUrUq's asymmetric mirror number line F(n) = n/(Q-n). [1 = -1]

Started 10-21-2026. Parent work: [`perception-inversion-framework`](https://github.com/HaveMindMedia/perception-inversion-framework) (PIF, perception as sphere inversion, Aug 2026). This repo is the two-mirror construction and the local-c results that came out of it.

## The model in brief
1. **Abdelkader's Geocosmos is one mirror.** A single inversion, rR = a², measured from the observer, is exactly the converging side of the mirror line, d' = Q·S⁻(d). One mirror swaps and flips, but it never moves.
2. **The fold is two mirrors.** S⁺(n) = n/(Q-n) is exactly two Geocosmos inversions composed. The spheres sit around the dipole 0 and Q-1, with ratios Q^∓1/4. Two mirrors produce flow, at rates Q and 1/Q. The gap straddling unity at Q/2 gives Q·gap → 4, the 4/Q thickness of now (order matters: the mirror around Q-1 first; see errata).
3. **Synchrony convention (withdrawn as a claim about c, see the review).** Earlier passes said c is local to each perceiver. Outbound light runs on the converging side and inbound light on the diverging side. That gives out = cQ/(Q+d) and in = cQ/(Q-d), and the round trip is exactly 2d/c, so every instrument reads the textbook. Perceived lag is d(Q-d)/(cQ). The now is a bowl, T = t + d²/(cQ). Perceivers at d and Q-d share the now exactly.
4. **Light past the horizon (third way).** On the closed circle S = d/(Q-d), the quarter points are perceiver 0, unity +1, singularity ∞ and infinite distance −1. Perceived age is (Q/2c)·sin φ/(1+sin φ). Past Q its sign flips. Structural folds converge on −1.

Q is free throughout. 1729 is one useful frame over a fold range, not a magic number. Scope is **light only**; sound is not modelled (tUrUq's own open research).

## Structure
- **`FINAL-REPORT_v3.0_10-21-2026.md`: start here.** Third pass after the review: the perceiver's bubble, spheres and the moon, the focus snapshot, the moon behind the atmosphere, pre-registered tests, decisions.
- `model/spatial-perception-restart_v1.0_10-21-2026.md`: **current work.** Spatial model back on the original question (after the review).
- **`REVIEW-root-errors_v1.0_10-21-2026.md`: READ FIRST. Four root errors found 10-21-2026. The local-c / shared-now results are a chosen synchrony convention, not derived; Q's units are undefined. See the review before trusting sections 5-19.**
- `FINAL-REPORT_v2.0_10-21-2026.md`: second pass (record; read the review first): proven paradoxes, solutions (dipole perceiver, exact RAMTORQ closure, three-axis closure), discoveries, decisions.
- `FINAL-REPORT_v1.0_10-21-2026.md`: first-pass report (record).
- `model/sections/`: section 10 windings/helix, 11 shared perception, 12 three axes (r7/r13/r19), 13 audit + origin-sphere ρ, 14 PIF and literature map, 15 local-c fork + dipole perceiver, 16 three-axis closure, 17 offset + four-mirror helix, 18 PIF reconciliation + paradox catalog, 19 discovery hunt.
- `model/two-mirror-perception-model_v1.0_10-21-2026.md`: the model, sections 1-9, each with its check script.
- `scripts/`: every claim checked numerically or exactly. Run any of them with `python3`; all pass.
  - `verify-geocosmos-equations`: Abdelkader eqs. 1-16, plus sizes recomputed from the scans.
  - `fold-vs-inversion-check`, `fold-two-mirror-model-check`: fold = two inversions.
  - `local-c-check`, `local-c-derivation`: local c, the bowl now, the shared now.
  - `three-point-timing`: three unequal distances timed out.
  - `past-Q-extension`, `third-way-circle`: light past Q.
  - `perception-inversion-test1-fit`: an early perceived-distance fit, kept as a record (not the direction of the work).
- `source-notes/`: the rebuilt equation map of Abdelkader (1983) and the original research brief.
  The paper itself (Speculations in Science and Technology 6(1):81-89) is not included.
- `tests-and-records/`: Test 1 pre-registration and results (record only).

## Open
- See FINAL-REPORT v3.0 section F (decisions for tUrUq).
- What the dipole ends, the mirror side, and the negative age past Q mean. Polarity is tUrUq's call.

## Framework note
Authored in Epoch Geometry. Standard-model results are used as raw material, not as an authority this work is graded against. Internal arithmetic that doesn't close is treated as a real issue to fix.
