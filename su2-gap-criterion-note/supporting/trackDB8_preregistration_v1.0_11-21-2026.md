# trackDB8 pre-registration: does Delta4(8) switch on at the 8-box deconfinement? (v1.0, 11-21-2026)

Written before any 16^4 run. Found post-hoc in trackDB: the integrand dP(n vs 2n) = <P>_{n^4} - <P>_{(2n)^4} peaks at the n-box deconfinement coupling (n = 4: peak 2.3, known beta_c(N_t=4) = 2.299). Known beta_c(N_t=8) for SU(2) Wilson: about 2.51.
Runs: 8^4 (30k sweeps) and 16^4 (6k sweeps), beta = 2.2, 2.3, 2.35, 2.4, 2.45, 2.5, 2.55, 2.6, 2.7. Existing 8^4 rows from trackDB are not reused (fresh seeds, same code).

## Checks (all must pass)
1. The largest dP(8 vs 16) on the grid sits at beta in [2.45, 2.60].
2. Below the switch-on: dP(8 vs 16) at every beta <= 2.35 is less than 1/5 of the peak value.
3. Order: the n = 8 peak coupling is above the n = 4 peak (2.3).
Reported in full, pass or fail.
