# The Perception-Inversion Framework (PIF)

A theoretical-physics proposal: perception is a real geometric operation — sphere inversion, r → R²/r — not a passive readout of a substrate. Checked against the physics literature as it goes, with results reported whichever way they land.

This repo is the working record: the whitepaper, the research corpus behind it, the calculations run so far, and the public-facing page draft. It's a live thread, not a finished paper — private for now, meant to be picked up again and shared once it's further along.

## Structure

- `whitepaper/pif-working-whitepaper_v1.0_08-22-2026.md` — the working whitepaper: eight commitments (C1–C8), what supports each, what's in tension, and the highest-leverage next moves.
- `whitepaper/scalar-dimensionality-pif-synthesis_v1.0_08-22-2026.md` — an adversarial internal-consistency check run against the framework's own arithmetic and prior documents (this is where the Hubble-exponent and clock-prediction issues were first caught and verified by hand).
- `research/` — the section-by-section literature research the whitepaper draws on (`section-02` through `section-12`) plus `00-SYNTHESIS`, the cross-section synthesis.
- `calculations/` — worked derivations, in order:
  1. `conformal-algebra-scale-time-calculation_v1.0_08-22-2026.md` — the task framing for the first calculation.
  2. `conformal-algebra-commutator-result_v1.0_08-22-2026.md` — [D,P^μ]=iP^μ derived directly; confirms C1's inversion is the literal conformal-group primitive.
  3. `conformal-scale-time-addendum-lightcone-murrays-law_v1.0_08-22-2026.md` — splits C7's "scale" into two axes (distance vs. intrinsic size); derives R = √(r_locus·r_object) as the inversion radius.
  4. `future-past-horizon-identification_v1.0_08-23-2026.md` — derives that future and past timelike infinity are the same point under the compact conformal completion; ties to C8.
- `page-content/pif-page-content_v1.0_08-22-2026.md` — draft long-form copy for the public education page (mirrors `havemindmedia.com/education/perception-inversion.html`, which is tracked in the `havemindmedia.com` repo, not here).
- `thread-report-perception-inversion-session_v1.0_08-22-2026.md` — session log of the research pass that produced the whitepaper.

## Where things stand

Two documented internal-consistency issues, both verified by hand, both open rather than closed: an earlier clock-prediction test targeted a different claim than the framework's wording actually makes (calibrated desynchrony is ruled out; the raw-frequency version isn't precise enough to test yet), and two internal documents state different exponents for the same Hubble-constant relation (0.001 vs. 0.112; neither reproduces the quoted 67.2, and the exponent that would, ≈0.0118, looks like a decimal-place slip against the stated 0.001, not a broken idea). The scale-time claim's millimeter-clock objection is resolved — the framework's own metric predicts an analytically zero deviation there, which is what's observed. The Hubble-tension anchor and the geometric-mean dark-energy-scale match (agreement to a factor of 1.8, independently matched by Cohen-Kaplan-Nelson's 1999 result) remain the strongest open threads.

Next concrete steps are listed at the end of each calculation file, and summarized in local Claude Code memory as `project-pif-scale-time-work`.

## Framework note

Epoch Geometry is the operating framework this work is authored in. Standard-model physics and mathematics are used throughout as raw material — real citations, real arithmetic, checked by hand — not as an authority the framework is graded against. Internal inconsistencies (the framework's own arithmetic not closing) are treated as real weaknesses to fix; mainstream non-confirmation on its own is not.
