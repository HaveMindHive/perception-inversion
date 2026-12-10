# The two sides of the glueball parity mirror are not equal

**Turaq Rayn-McLean** (Jason W. Ray, writing as Turaq Rayn-McLean). ORCID 0009-0000-7694-8373. HAVE MIND MEDIA LLC.
Addendum to the SU(2) gap-criterion note (Zenodo 10.5281/zenodo.24450219). v1.0, 12-09-2026.

© 2026 HAVE MIND MEDIA LLC. All rights reserved. This addendum is not covered by the CC BY 4.0 license of the rest of this repository. It may not be used to train machine-learning systems.

## The result in one paragraph
Read each glueball together with its parity partner as one object (the author's **ViV**: a pair that reads asymmetric but is one thing under the mirror; its hinge is H = sqrt(M+ M-)). Then read the charge-conjugation sectors C=+ and C=- as the two sides of that object. The sides do not behave the same. On the C=+ side the P+ state is always the lighter. On the C=- side the order holds at spin 1 and turns around at spin 2, and at spin 2 the pair squeezes almost level. These predictions were written down and committed before the test data were opened, then passed on three SU(3) continuum spectra not used in the fit (two of them share authors), with no failures.

## The mirror law used as the yardstick
From the earlier work on the glueball spectrum (fit on Athenodorou-Teper 2021 SU(2) to SU(infinity) and Bennett et al. 2020 Sp(2N), C=+ pairs of spin 0 and 2 only):

  dM = 0.60 m0 sqrt(m0 / H),   with each pair an exact asymmetric mirror F(n) = n/(n+1) = sqrt(M_light / M_heavy),

where m0 is the lightest glueball and dM the mass step between partners. A large n means the two partners sit almost level.

## Step 1: what the two sides showed in the fit set (exploratory)
Same tables, now including the C=- pairs, which had never been used (`trackVV_viv-two-sides_output_v1.0_12-09-2026.txt`):
- C=+: P+ lighter in 56 of 56 pairs (all groups, spin 0 to 3, ground and excited).
- C=-, spin 1 (1+- with 1--): order kept in 8 of 8, step at or above the law.
- C=-, spin 2 (2+- with 2--): order flipped in 8 of 8 (2-- below 2+-), step squeezed to 0.43 to 0.85 of the law, n from 15 to 32.

This was found by looking, so it was treated as a lead and not claimed.

## Step 2: predictions fixed before the test
`trackVV_preregistration_v1.0_12-09-2026.md`, committed in the author's working repository at 2026-12-09 20:38:35 -0600 (commit acc51ba), before any test value was opened:
- V1: in C=+ parity pairs, P+ is lighter.
- V2: 1+- is lighter than 1--.
- V3: 2-- is lighter than 2+- (flipped).
- V4: the spin-2 C=- step is below 0.90 of the law (n of 12 or more).
- V5: the spin-1 C=- step is not below 0.90 of the law.
An order check whose two masses lie within one combined error counts as undecided.

## Step 3: the test (none of this data was in the fit)
Continuum-limit SU(3) spectra: Morningstar and Peardon 1999 and Chen et al. 2006 (Chen et al. 2006, Table VIII, which lists both), and Meyer 2005 (PhD thesis, Table 7.12, statistical errors only, since the second error is a common scale that cancels here). Script: `trackVV_held-out-test_v1.0_12-09-2026.py`; output: `trackVV_held-out-output_v1.0_12-09-2026.txt`.

| source | V1 | V2 | V3 (flip) | V4 (squeeze) | V5 |
|---|---|---|---|---|---|
| Morningstar-Peardon 1999 | 2/2 | pass | pass, 6.3 sigma | pass, n 38, 0.31 of law | pass, 1.28 |
| Chen 2006, E rep | 2/2 | pass | pass, 8.0 sigma | pass, n 32, 0.38 | pass, 1.16 |
| Chen 2006, T2 rep | 2/2 | pass | pass, 4.6 sigma | pass, n 41, 0.30 | pass, 1.16 |
| Meyer 2005 | 4/4 | pass | no 2+- listed | not testable | pass, 0.91 |

**0 failures, 0 undecided.**

## What this says
The parity mirror carries a second mirror inside it. C=+ and C=- are the two sides of the same -1, and they are not equal: at spin 2 the C=- side turns the pair around and folds the two masses nearly onto each other, while spin 1 does not. The mirror law alone did not have to give this. The paired reading did, and it held on data it never saw.

## Limits
- All three test spectra are SU(3). The pattern across SU(N) and Sp(2N) rests on the fit-set tables alone.
- That 2-- lies below 2+- is visible in the published spectra. The content here is the paired reading, the clean split by spin, and the size of the squeeze.
- The order checks are yes or no. V4 and V5 are the quantitative tests. Meyer's spin-1 value, 0.91, sits at the 0.90 line.
- Morningstar and Peardon are co-authors of Chen et al. 2006; those two spectra are separate simulations but share people and method. Meyer 2005 is independent of both.
- The pre-registration timestamp is from the author's private working repository and cannot be checked from this one.

## Seen but not predicted (to be fixed in advance next time)
Spin-3 C=- (3+- with 3--) keeps P+ lighter in all three test spectra and is not squeezed (n 6.6 to 12.9). So far the spin-2 squeeze stands alone.

## Sources
A. Athenodorou and M. Teper, JHEP 2021 (SU(N) spectra, fit set). E. Bennett et al., 2020 (Sp(2N) spectra, fit set). C. Morningstar and M. Peardon, Phys. Rev. D 60 (1999) 034509. Y. Chen et al., Phys. Rev. D 73 (2006) 014516. H. B. Meyer, Glueball Regge trajectories, DPhil thesis, Oxford, 2005.
