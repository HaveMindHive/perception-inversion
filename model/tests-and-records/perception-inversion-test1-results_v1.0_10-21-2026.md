# Test 1 results: perception-as-inversion vs perceived distance (10-21-2026)
Pre-registration: `perception-inversion-test1-preregistration_v1.0_10-21-2026.md` (written before data).
Script: `perception-inversion-test1-fit_v1.0_10-21-2026.py`.

## Data
Norman et al. 2024, Sci Rep (PMC10853545). Equal-appearing intervals, outdoor, 17-176 m.
Perceived distance = i x 17 m by construction. Raw per-observer data are "on request" only.
- Observer KL: exact interval lengths printed in Fig. 2.
- Group mean (16 observers): mean placement errors read off the Fig. 3 bars (about ±0.5 m).
- Per-observer power exponents read off Fig. 4.
Rejected as too narrow to tell the models apart: OSF pnw73 (3.0-3.5 m), Twedt et al. (7-11 m).

## Fits (log-space least squares, AIC, 2 params each)
| Dataset | INV a·d/(a+d) | POW k·d^n | FOLD Q·d/(Q-d) | Verdict |
|---|---|---|---|---|
| KL (exact) | AIC -38.4, horizon a = 195 m | AIC -36.7, n = 0.76 | Q -> infinity (collapses to linear) | tie (dAIC 1.7 < 2) |
| Group mean | AIC -30.3, a = 287 m | **AIC -40.2**, n = 0.82 | Q -> infinity | POW wins by 10 |

## Pre-registered verdicts
- **INV as a privileged law: not supported on this data.** POW won the one decisive comparison, and the other was a tie.
- **FOLD: dead on this data.** Q ran to infinity in both, because both curves are compressive. FOLD can only expand.
- **Test 2** (a tracks perceiver scale): cannot run. Only one observer has raw data.

## Observed signatures (post-hoc, leads only, not evidence)
- **Local log-slope.** INV predicts it falls with distance and FOLD predicts it rises. KL is noisy (0.86, 0.77, 0.61, 0.90, 0.64), roughly falling. The group mean rises (0.75, 0.84, 0.85, 0.93, 0.91): a fold-shaped curve, but at a compressive level that pure FOLD cannot reach.
- **Fig. 4 split.** 11 of 16 observers compress (n < 0.98, inside the INV family). 4 of 16 expand (n > 1.02, only the FOLD family can do this): WB, AH, RJ, WS. One is linear (TJ). A single Mobius family c·A·d/(A+d) with A of either sign covers all 16, but so does the power law, so this alone decides nothing.
- **Averaging.** A group mean that mixes compressive and expansive observers is not itself either shape. Averaging could produce the rising group slope. The test needs per-observer raw data.

## Next
Request Norman's per-observer raw data (all 16 observers, 7 points each). Then rerun the fits per observer and run Test 2. Check whether the fitted sign of A sorts the same observers as Fig. 4.
