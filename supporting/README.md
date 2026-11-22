# Supporting files: 4D lattice SU(2) mass-gap criterion note (v1.0, 11-22-2026)

Author: Turaq Rayn-McLean (Have Mind Media).
Tools: Lean 4 (with Mathlib) for the formal proofs; Python 3 (NumPy, SciPy) for the simulations, certificates and checks.

These are the supporting files for the note "Measuring and mapping the 4D lattice SU(2) mass-gap criterion: box-doubling data, a weak-coupling audit, and routes that fail". Files named `trackXX_*` are working notes of the project, one per line of work. A trackXX name mentioned in a file but not present here (for example trackOM, trackSS, trackYM4) refers to an earlier working note that the note does not rely on; available on request.

Pre-registration files and pre-registration sections are reproduced verbatim, with their original dates and times. None of them needed a redaction.

## Map to the note

| Note section | Files |
|---|---|
| 2. Finite-volume criterion in 4D | `lean-gap-target/BoxDoubling.lean`, `BoxRecursion.lean`, `BoxRecursionSummable.lean`; `trackDR4_4d-finite-volume-criterion_v1.0_11-21-2026.md` (+ `trackDR4_gaussian-check_*.py` and its output); `PROOF_infinite-volume-gap_v1.0_11-22-2026.md` (torus eigenvalue ratios to a full OS gap in every periodic infinite-volume limit) |
| 3. Flux split and open lemma | `trackLA_layer-a_v1.0_11-21-2026.md` (Theorem 2, with credit to 't Hooft, Sessford and Bhattacharjee et al. at the start of Sec. 3) |
| 4. Measurements | `trackDB_*` (pre-registration, runs csv, run log, analysis script and output, RESULT); `trackDB8_*` (same for 8^4 vs 16^4); `trackLA_twist-*` (center-twist runs, csv, log, n = 4 analysis); `trackFG_su2-plaquette-heatbath_v1.0_11-21-2026.py` (the heatbath used by every simulation script) |
| 5. WP1, strong coupling | `trackSC_strong-coupling-anchor_v1.0_11-21-2026.md` together with `FIX_trackSC_v1.0_11-22-2026.md` (the corrected proof of Lemma 1.2 and the proof that the certificates cover the whole interval (0, beta_c]); `trackSC_bound-evaluator_*.py` and `trackSC_enumerate-closed-polymers_*.py` with outputs; `trackSC_fix-check_v1.0_11-22-2026.py` (numerical checks quoted in FIX_trackSC); `lean-gap-target/StrongCoupling.lean` |
| 5. WP2, weak-coupling edge | `trackWP2_edge-audit_v1.0_11-21-2026.md`; `lean-gap-target/JoinWindow.lean` (auxiliary; its 2^1600 is the stated Alpöge-Sussman edge, see the caveat in its docstring) |
| 6. Candidate mechanisms | `trackHO_*` (remnant global symmetry), `trackCV_*` (one-shot quotient curvature), `trackMS_*` (multiscale curvature), `trackAC_averaged-curvature_*` (stochastic localization: report with pre-registrations 0, 0b, 0c, 0d, 0e and script), `trackAC_review-AC1_v1.0_11-22-2026.md` (independent review) + `trackAC_review-AC1-check_v1.0_11-22-2026.py`, `trackAC_run4*` and `trackAC_run5*` (raw runs, analysis scripts and outputs, null check, plots) |
| 7. The author's framework | `READING-NOTES_v1.0_11-22-2026.md`: interpretive passages moved out of the working notes, so that the mathematical files carry none. Not part of any proof or measurement. |
| 8. Lean files | `lean-gap-target/` (below); `GapTarget.lean` and `LandauGap.lean` are auxiliary (spectral-measure lemmas); nothing in Sections 2-5 depends on them or on JoinWindow.lean. |

Runs 1-3 of trackAC and its top-direction diagnostic are not included (the verdict uses runs 4-5); available on request.

## Running the Python

Every script uses paths relative to its own folder; run from this folder, e.g. `python3 trackSC_fix-check_v1.0_11-22-2026.py`. Requires NumPy and SciPy. The long Monte Carlo runs (trackDB, trackDB8, trackAC run 4/5) take hours of CPU; their raw outputs are included so the analysis scripts can be rerun directly.

## Building the Lean

- Toolchain: `leanprover/lean4:v4.33.1` (file `lean-toolchain`).
- Mathlib pinned at commit `0df444a360eaa60ab8c11dca51a86af692955474` (`lakefile.toml`, `lake-manifest.json`), the same pin as the Alpöge-Sussman YM4 Lean repository.

```
cd lean-gap-target
# fetch the third-party Challenge.lean (not redistributed here):
curl -L -o Challenge.lean 'https://raw.githubusercontent.com/ethanwsussman/Yang--Mills-LLM-experiment/main/YM4%20Lean/Challenge.lean'
lake exe cache get   # downloads prebuilt Mathlib
lake build
```

Expected: all eight libraries build. The only `sorry` is in `Challenge.lean` (the open challenge statement, as published upstream). The theorems of this project use only the standard axioms `propext`, `Classical.choice`, `Quot.sound` (`#print axioms` is run at the end of BoxRecursionSummable.lean).

## Credit and license

- `lean-gap-target/Challenge.lean` is third-party: copied unchanged from the Alpöge-Sussman YM4 Lean repository, github.com/ethanwsussman/Yang--Mills-LLM-experiment (`YM4 Lean/Challenge.lean`, Nov 20 2026). All rights remain with its authors. The repository has no top-level license file (only the Lean comparator tool under `scripts/comparator/` is Apache 2.0). It is NOT included in this repository (no upstream license); fetch it with the command above so that `GapTarget.lean` and `JoinWindow.lean` build. (The Zenodo archive copy includes it unchanged, credited, for reproducibility.)
- `lean-gap-target/LandauGap.lean` ports the core argument of `landau_exp_summable` from L. Alpöge's RH Lean archive, as stated in its docstring.
- The finite-volume criterion, the threshold 2^-10 and the rate (log 2)/n are OpenAI's: "Sharp mass bounds for the two-dimensional O(4) model" (github.com/openai/math, entry 215), Prop. 2.2. The 4D version was formalized first, with better constants, by I. J. Sessford (github.com/Agience/entroptics-mass-gap, 9 Nov 2026).
- Electric-flux sectors: G. 't Hooft, Nucl. Phys. B 153 (1979) 141-160. The flux / zero-flux split of the doubling defect: Sessford (Lean, 9 Nov 2026) and D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, I. J. Sessford, S. Singha Roy (Zenodo 10.5281/zenodo.24196600, 13 Nov 2026).
- All other files: © 2026 Turaq Rayn-McLean. Shared for review of the note; please ask before redistribution.
