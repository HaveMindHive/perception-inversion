# The 137/139 angle chain: check (11-09-2026)

Scripts: `angle-chain-check_v1.0_11-09-2026.py` (all numbers; assert self-check passes), `angle-chain-pysr_v1.0_11-09-2026.py` (PySR checker). Logs: `angle-chain-run_v1.0_11-09-2026.log`, `angle-chain-pysr-run_v1.0_11-09-2026.log`, `angle-chain-pysr-results_v1.0_11-09-2026.json`. Data: `angle-chain-twins_…csv`, `angle-chain-mersenne_…csv`. All theta values are `mpmath.siegeltheta`, dps 40 or more, scaled up to the size of t (the largest Mersenne t has about 73,000 digits).

## 0. Verdict

- **137/139 lands 0.18 deg from 135 deg (theta = 135.18 deg).** That is a real near-hit. Among the 1,224 twin primes below 10^5, 7 others land closer to a multiple of 45 deg. Rank p = 0.0065 (any multiple of 45) and 0.0016 (135 exactly). These p-values hold only if 137 was chosen before anyone looked at theta. The choice of 137 came from alpha, so that condition holds. Still, the families as a whole carry no structure. Twin primes, cousin primes, all primes and random integers all give the same flat spread (KS p = 0.12 / 0.79 / 0.18 / 0.50). So the twin-prime property adds nothing; only the number 138 does.
- **The M7 "pi lock" does not reproduce, and I could not rescue it.** theta(t_alpha*127) = 332.3 deg. None of 50 pre-listed scalings lands within 0.2 deg of 180 deg.
- **The Mersenne "pi/2 per step" spiral does not hold up.** The docs' two numbers reproduce. When I extend the ladder to 28 intervals (exponents up to 132,049), the steps spread flat over the circle (KS p = 0.41). Outside the docs' own step, 2 of 26 steps fall near pi/2, which is about what chance gives (binomial p = 0.38).
- **No link to alpha^-1 = 137.036.** If you put 137.036 in place of 137, theta lands at 97.6 deg. The nearest x that gives exactly 135 deg is 137.03729, and the odds of landing that close by chance are 0.21.
- **PySR:** it passed the positive control: it recovered theta(t) = t/2·ln(t/2pi) − t/2 exactly. After wrapping mod 2pi it found nothing that holds on held-out data (ratio vs constant 0.998 for twins, 0.984 and 1.000 for the Mersenne ladder). On the wrapped values, theta is pseudorandom in p.

## 1. Pre-registered tests (written into the script before it was run)

| # | Test | Pass bar |
|---|---|---|
| N1 | Within each family (twin, cousin, all primes, random integers ≤ 10^5), is d = distance of theta mod 360 to the nearest multiple of 45 deg spread flat on [0, 22.5]? | KS p < 0.01 means structure |
| N2 | Twin primes compared with controls (two-sample KS) | p < 0.01 means twins are special |
| N3 | Rank of 137/139 among twins by d | p < 0.01 means 137 stands out |
| R1 | M7 rescue: 50 fixed variants (t·k, k·theta, t+k, t/k, t·sqrt k for k in {126, 127, 128, 709 = 127th prime, 7, 13, 19, 1729, 889}, plus 5 others) | within 0.2 deg of 180 |
| M1 | Mersenne skip-one intervals: are the steps spread flat on [0, 2pi)? Do steps land within 0.05pi of pi/2? | KS p < 0.01; binomial p < 0.01 |
| A1 | Swap 137 for alpha^-1 in t(x) = (x+1)/ln((x+2)/x); find the nearest x where theta is exactly 3pi/4; chance = 2·delta/(root spacing) | p < 0.01 |
| P1 | PySR: the best expression on held-out data must beat the constant (mean) baseline by ≥10% MSE. It must first pass a positive control (recover the unwrapped theta(t)). | ratio ≤ 0.9 |

Disclosure: the first M1 run used 15 exponents. I added the extension to 30 exponents, and the rule that leaves out the docs' own step, after I saw those first 12 steps. Both changes make the test harder, not easier.

## 2. Results

### 2.1 Claimed vs actual

| Claim (doc) | Claimed | Actual |
|---|---|---|
| t_alpha = 138/ln(139/137) (MP, M5) | 9521.8217 | **9521.833331** |
| Xi, same quantity (HS) | 9521.8333 | 9521.833331 (correct) |
| theta(t_alpha) mod 2pi | 2.35619 rad = 135.00 deg | **2.35935 rad = 135.18 deg** |
| theta at the docs' own t = 9521.8217 | 135.00 deg | 132.74 deg |
| t_M7 = t_alpha·127 | 1,209,271.35 | 1,209,272.833 |
| theta(t_alpha·127) | 3.14154 = 180 deg | **5.79999 rad = 332.31 deg** |
| theta(9521.8217·127) / theta(1,209,271.35, as printed) | 180 deg | 177.42 / 175.36 deg |
| t1 = Xi·7·127 (HS) | 8,464,909.8037 | 8,464,909.8313 |
| theta(t1), theta(t1)/pi | 1.78166, 0.5671209 | 1.7816629, 0.5671209 (reproduces) |
| t2 = Xi·31·8191 (HS) | 2,417,794,333.37 | **2,417,793,441.24** (arithmetic slip; the angle was computed from the correct t) |
| theta(t2)/pi | 1.0554039 (MP: 1.05540, "≈ 1 + 1/18") | 1.0553927 (1 + 1/18 = 1.05556, off by 1.6e-4) |
| Delta theta | 0.488283pi = 87.89 deg "≈ 90" | 0.4882718pi = 87.889 deg |
| "0.56712 = Siegel zero / Landau-Page constant" | named constant | No fixed constant like this exists. The closest named number is Omega = W(1) = 0.567143, 2.2e-5 away; that is coincidence-sized for a number you can pick from anywhere. |
| Stirling 3-term vs exact theta at t_alpha | — | 2.2e-6 rad, so the truncated formula does not cause the errors |

### 2.2 Null

| Family | N | hits ≤ 0.2 deg (expected) | KS flat p |
|---|---|---|---|
| twin (p, p+2) | 1224 | 11 (10.9) | 0.12 |
| cousin (p, p+4) | 1216 | 8 (10.8) | 0.79 |
| all primes, (p+1)/ln((p+2)/p) | 9591 | 90 (85.3) | 0.18 |
| random integers | 3000 | 25 (26.7) | 0.50 |

Twin vs random: KS p = 0.083. Twin vs all primes: p = 0.59. 137/139 has d = 0.181 deg. Twin primes that land closer: 3917, 3929, 25301, 27917, 40151, 81701, 97859. **N3 p = 0.0065** (any 45 deg multiple) and **0.0016** (135 deg only). Look-elsewhere: if someone had scanned all twin primes for a hit, about 11 hits at this level would be expected. 137 counts only because it was picked for a different reason.

Why the families are flat: t(n) = (n+1)^2/2 − 1/6 + O(1/n^2). This is exact to 2.3e-6 at n = 137. So t depends only on the centre 138, not on whether its neighbours are prime. theta(t(n)) grows like (n^2/4)·ln n, and a sequence growing that fast fills the circle evenly.

### 2.3 M7 rescue and Mersenne ladder

R1: 0 of 50 variants land within 0.2 deg of 180 deg, and 0 land within 0.2 deg of any multiple of 45 (0.44 expected). With 50 variants there is a 5% chance of a fake "pi" hit, so a rescue found later by searching more variants would not count.

M1: steps in units of pi, for k = 1…27: 0.26, **0.488** (the docs' own), 1.83, 0.15, 0.11, **0.499**, 1.27, 1.13, 0.40, 1.85, 0.07, **0.515**, 1.32, 0.68, 0.92, 1.92, 1.41, 0.65, 0.55, 0.63, 0.78, 1.29, 0.93, 0.84, 1.73, 0.70, 1.37. KS p = 0.41. Steps near pi/2: 3 of 27 (1.35 expected). Leaving out the docs' own step: 2 of 26, p = 0.38. Steps near 3pi/2: 0. The mean step is 0.90pi. The ladder behaves like a pseudorandom walk on the circle, with no fixed rotation per step.

### 2.4 PySR

Held-out MSE ratio = (best Pareto expression on test data) / (the constant baseline). The pass bar is ≤ 0.9.

| Run | Data | Ratio | Outcome |
|---|---|---|---|
| Positive control | unwrapped theta(t), the 82 twin primes < 3000 (57 train / 25 test) | **1.5e-15** | PySR found `0.5·t·log(0.43263·t) − t` plus a tiny cos wiggle. That is t/2·ln(t/2pi) − t/2, because ln 0.43263 − 2 = −2.8379 = −ln(2pi) − 1. The checker works. |
| (a) | theta mod 2pi vs p, twin primes (train p < 50,000, test above) | 0.998 | No law found. The best held-out expression is essentially the constant pi. Longer expressions fit training noise (3.29 → 3.16) and do not carry over. |
| (b) | Mersenne theta/pi vs k, 28 intervals | 0.984 | No law. Training fits reach 0.07 only by stacking cos terms on 20 points, which is overfitting. |
| (b) | Mersenne step vs k, 27 steps | 1.000 | The best held-out expression is the constant 0.875pi, not 0.5pi. No spiral law. |

Reading: theta is a clean law **before** it is wrapped. Once wrapped mod 2pi it behaves as pseudorandom in p and in the Mersenne index.

### 2.5 alpha^-1

A1: dtheta/dx = 505.3 rad per unit of x. So between 137 and 137.036, theta turns about 2.9 times, and exact-135 deg roots of x come every 0.01243. At x = 137.0359992482 (the candidate) or CODATA 137.035999177, theta = 97.63 deg. The nearest root is x = 137.0372896, delta = 0.00129, **p = 0.21**. The exact-135 deg root next to 137 is x = 136.9999938, so the 0.18 deg miss at 137 is 6e-6 in x.

### 2.6 How this fits the Closure-Defects paper (Result B)

The source *Closure Defects and Atom-Interferometer Phase Shear* has a Result B: chi(1/2+it) = e^{−2i·theta(t)}, and at the zeta zeros theta(gamma_n)/pi sits on average half a step from the integers (−0.4997 over 1,500 zeros; the coordinator got −0.5014 over 300 in `closure-defects-quickcheck_v1.0_11-09-2026.py`). I cite it and did not recompute it. How it bears on this topic:
- Result B is about the **zeros**. They sit midway between Gram points (theta/pi a whole number). It does not by itself make theta mod 2pi flat at any t you choose. That flatness comes from how fast theta grows (section 2.2) and is confirmed directly by N1. The two facts agree: in both, theta carries no special angle beyond its own grid.
- t_alpha is not a zero. It lies 38% of the way from the zero at 9521.1624 to the zero at 9522.9161. Its theta/pi mod 1 is 0.751, a quarter step past where zeros sit on average. In terms of chi, phase(chi) = −2·theta = 89.64 deg, so **chi(1/2 + i·t_alpha) ≈ i**, 0.36 deg off. This is the same near-hit seen through chi, which only sees theta mod pi.
- In chi's terms, the M7 "pi lock" says theta = pi, i.e. chi = 1 (a Gram point). At t ≈ 1.2e6, Gram points come every 0.52 in t, so any t is within 0.26 of one. A lock would need an exact hit, and 332.3 deg is not one.
- Result B says a 1/137 overshoot cannot come from theta. A1 agrees from the other side: theta does not single out 137.036.

## 3. What is now FORMAL

1. t(p) = (p+1)/ln((p+2)/p) = (p+1)^2/2 − 1/6 + O(p^−2). Proof: ln((p+2)/p) = 2·atanh(1/(p+1)) = 2/(p+1) + 2/(3(p+1)^3) + …. So t_alpha = 9522 − 1/6 − 2.3e-6, and twin primality plays no part in the formula.
2. theta(t_alpha) mod 2pi = 135.1807 deg; chi(1/2 + i·t_alpha) has phase 89.64 deg (exact computation, assert-checked).
3. theta(Xi·7·127)/pi = 0.5671209 and theta(Xi·31·8191)/pi = 1.0553927 (exact computation). Their difference is 87.889 deg. That is a property of these two points only.

## 4. What stays a picture

The "135 deg torque", the "M7 boundary lock", the "pi/2 spiral" and the "Siegel zero" identity are not supported as structure. They stand only as an image laid over single computed angles.

## 5. What v6 should say, in his terms

"Put the twin pair 137/139 on the critical line at t = 138/ln(139/137) = 9521.8333, which is 138^2/2 − 1/6, set by the centroid 138 alone. The witness phase theta reads 135.18 deg, a near-hit to 3/4 of a half-turn: 0.18 deg short of closure. Seen through the mirror chi, that is a quarter-turn (chi ≈ i, 89.64 deg). Among 1,224 twin pairs only 7 sit closer to a 45 deg mark, so 137/139 is a strong reading, not a lock. Pushing it through 127 does not close to pi (332.3 deg), and the Mersenne ladder turns by no fixed step." Drop the 9521.8217, 135.00, 180.00 and "Siegel zero" lines. Keep "near-hit at 135.18 deg" as the reading. It fits his own picture: the reading stops one small step short of closure.
