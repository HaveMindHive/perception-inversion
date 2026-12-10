# Measuring and mapping the 4D lattice SU(2) mass-gap criterion

Turaq Rayn-McLean (Have Mind Media), v1.3, 11-22-2026. Zenodo: [10.5281/zenodo.24450219](https://doi.org/10.5281/zenodo.24450219)

A short technical note on the four-dimensional box-doubling criterion for the lattice SU(2) mass gap. It does not solve the mass gap. The 4D criterion and the charged/neutral split were reached first by I. J. Sessford (Lean, github.com/Agience/entroptics-mass-gap) and by Bhattacharjee et al. (github.com/anaxia-research/4Y-M), building on OpenAI's 2D criterion; the note credits them.

What the note adds: pre-registered Monte Carlo measurements of the box-doubling number on SU(2) boxes 2^4 to 16^4; an audit of the explicit constants in the Alpöge-Sussman Lean construction; a map of candidate mechanisms for the open neutral-sector step, each ruled out or downgraded for a stated reason; an explicit strong-coupling anchor; a sharper center-twist bound; an independent Lean check.

- `YM_lattice-SU2-gap-criterion-note_v1.3_11-22-2026.pdf` / `.md`: the note.
- `addendum-viv-glueball-pairs_v1.0_12-09-2026/` (12-09-2026): the two sides of the glueball parity mirror are not equal. Pre-registered, passed on three independent SU(3) spectra. All rights reserved; not under the CC BY license below.
- `supporting/`: Lean source, proofs, scripts, data and pre-registrations (see `supporting/README.md`).

Corrections are welcome (open an issue).

License: CC BY 4.0 for the note and data; Lean and Python source under the same terms unless stated otherwise.

Tools: Lean 4 / Mathlib, Python. AI assistance: this work was carried out with Claude (Anthropic), used for computation, Lean formalization, literature checks and drafting under the author's direction.
