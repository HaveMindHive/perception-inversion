# trackDB RESULT: the box-doubling number Delta4 on real SU(2) (v1.0, 11-21-2026)

Pre-registration: trackDB_preregistration_v1.0_11-21-2026.md (written before any Delta4 was computed). Scripts: trackDB_box-doubling (runs), trackDB_analyze (analysis). Data: trackDB_runs_v1.0_11-21-2026.csv; table: trackDB_analyze-output_v1.0_11-21-2026.txt.
Runs: 2^4 and 4^4 at 200k sweeps, 8^4 at 30k, 16 couplings beta 0.2-2.6.

## Pre-registered checks: all PASS
1. Sign (reflection positivity, code check): Delta4 >= -2 sigma at every beta, n = 2 and 4. PASS.
2. Shrinks with the box (Delta4(4) < Delta4(2) wherever both are resolved): PASS (beta 2.1-2.6).
3. Rate m_eff = ln[8 Delta4(2)/Delta4(4)]/2 within x2 of a*m0: 1.93 vs 1.44 (2.2), 1.51 vs 1.22 (2.3), 1.32 vs 0.94 (2.4), 1.25 vs 0.70 (2.5). PASS, but the ratio climbs (1.3 -> 1.8): at these small boxes m_eff is not yet the glueball mass.
4. Squaring Delta4(4)/Delta4(2)^2: 0.0008-0.009 (proved bound: 512, trackDR4).

## Table (Delta4 cumulative from beta = 0)
| beta | Delta4(2) | Delta4(4) |
|---|---|---|
| 1.0 | 1.56 ± 0.07 | 0.11 ± 0.35 |
| 1.6 | 13.8 ± 0.1 | 0.00 ± 0.47 |
| 2.0 | 43.6 ± 0.1 | 0.33 ± 0.61 |
| 2.2 | 60.2 ± 0.2 | 10.2 ± 0.7 |
| 2.3 | 65.6 ± 0.2 | 25.5 ± 0.8 |
| 2.4 | 69.5 ± 0.2 | 39.7 ± 0.8 |
| 2.5 | 72.6 ± 0.2 | 47.8 ± 0.8 |
| 2.6 | 75.3 ± 0.2 | 52.7 ± 0.8 |

## The structure found (post-hoc, not pre-registered) [observed, strong]
Delta4(n) switches on where the n-box itself deconfines.
- The integrand dP(n vs 2n) is a sharp peak: for n = 2 it peaks at beta 2.0, for n = 4 at beta 2.3.
- The known SU(2) deconfinement couplings for time extent N_t are 1.88 (N_t = 2) and 2.299 (N_t = 4). The n = 4 peak sits on 2.299 exactly.
- Below its own transition the n = 4 box has Delta4 consistent with zero (|Delta4(4)| < 0.6 at 1 sigma for beta <= 2.0). Above it, Delta4 jumps to tens.
- Reading: Delta4(n) is small exactly while an n-box is still confined (side longer than 1/T_c). The gap criterion "Delta4 small at one box" is then "one box size is confined", which is the center-twist / vortex statement (Layer A, trackLA).

## Limits
- Monte Carlo cannot certify Delta4 <= 2^-10: the error at n = 4 is about 0.5, 500x too big; at n = 8 the prefactor 6(2n)^4 is 16x larger again. The criterion has to be met by proof; the simulation shows where it can hold.
- n = 3 not run (odd sides break this update scheme).

## Next (pre-register before running)
Prediction from the switch-on: Delta4(8) (8^4 vs 16^4) stays near zero below beta ~2.45 and switches on at the N_t = 8 deconfinement coupling, about 2.51. A pass ties the gap number to box confinement at a second size.
