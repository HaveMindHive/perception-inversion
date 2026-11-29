# P3, the moon law: proof and data

v1.0, 11-09-2026. Script: `p3-proof-and-data_v1.0_11-09-2026.py` (all asserts pass, /opt/miniconda3/bin/python3). Log: `p3-proof-and-data_v1.0_11-09-2026-run.log`. Pre-registration, written before any new data were gathered: `p3-preregistration_v1.0_11-09-2026.txt`. Every number below comes from that script.

## 0. Verdict

- **What P3 actually predicts.** The pure stereographic chart (observer at the zenith, hole at the nadir, horizon on the balance) has no free parameter and predicts the zenith moon at exactly **1/2** of the horizon moon. The "0.847" is not a prediction of the chart. It is a fitted value of the one free parameter r = F at the horizon, fitted on Holway and Boring data from 2.4 to 55 degrees (not 0 to 30 as the whitepaper says), with no normalization at the lowest point. Re-run gives r = 0.8466. [checked]
- **New proof.** Allowing the hole to sit anywhere on the vertical axis gives exactly the one-parameter law S(e)/S(0) = 1/(1 + r sin e), and every member is a pair swap of zenith and nadir from Theorem 6.3, with r = (k⁴ − 1)/(k⁴ + 1). So **r ≤ 1 and the zenith ratio is at least 1/2**. The balance (r = 1) is the strongest illusion the family allows. [checked]
- **Data.** The bound holds (no measured zenith ratio is below 0.5). P3 as written fails: fitting r on the 0 to 31 degree data gives r = 0.971 and a zenith prediction of 0.507, while the two measured zenith values are 0.615 and 0.746. The balance value 1/2 also fails. On the registered shape test the flattened dome beats the moon law by 15.6 AIC. That result is driven by one subject (EGB), whose curve falls below the whole family. Without that subject the moon law wins by 4.2. With r unbounded the two are tied (1.9).

## 1. Pre-registered tests (copied from the pre-registration file)

- T1 shape: moon family B vs flattened dome D, one parameter each, pooled AIC. Moon law favoured at dAIC ≥ +2, dome favoured at ≤ −2.
- T2 bound: any measured size ratio at 80 to 90 degrees below 0.45 kills the axial family.
- T3 P3 proper: r fitted on 0 to 30 degree data predicts the zenith ratio 1/(1 + r). Pass within ±0.05 of every measured zenith value, fail outside ±0.10.
- T4 balance: zenith 0.50 ± 0.05.

## 2. Proof (Part 1 of the script)

Sky sphere of directions at one observer, radius 1 (Q = 2), direction at elevation e is X = (cos e, 0, sin e). Perceived size S is taken as the magnification of the chart inversion at X.

**1a. Stereographic chart.** Hole at the nadir, radius Q: magnification = Q²/|XH|² = 2/(1 + sin e) = 1 + F, with F = (1 − sin e)/(1 + sin e) and n/Q = sin²(θ/2), θ = 90° − e. At the horizon F = 1 (balance). So S(e)/S(0) = 1/(1 + sin e) and S(90)/S(0) = 1/2 exactly. No free parameter. [checked], sympy exact.

**1b. The hole moved along the vertical axis.** Put the inversion centre at z = −c, radius² = c² − 1. This inversion maps the sky sphere to itself and sends the zenith to the nadir (checked exactly), so it is a swap of the zenith-nadir pair. Then

  S(e)/S(0) = 1/(1 + r sin e), r = 2c/(1 + c²).

Since 1 − r = (c − 1)²/(1 + c²), **r ≤ 1, with equality only at c = 1**, the hole on the sphere (1a). Writing the centre as that of the sphere |XA| = k|XB| (A zenith, B nadir) gives r = (k⁴ − 1)/(k⁴ + 1): k = 1 (the mirror) gives r = 0 and no illusion; k → ∞ gives the stereographic chart and the 2:1 illusion. A hole inside the sphere (c → 1/c) gives the same law. [checked]

So the family has exactly **one** free parameter, r = F at the horizon, and a hard bound: the zenith moon is never smaller than half the horizon moon. [checked] for the algebra, [structure] for the family (any sphere), [reading] for the identification of r with where the shared now sits under the sky.

**1c. "True scale doesnt exist".** The inversion radius, the observer's unit (Proposition 7.1), cancels from S(e)/S(0) exactly. Only r reaches the data. In this reading his statement is why the absolute factor 2 of the old moon law cannot be observed and only the ratio can. [checked] for the cancellation, [reading] for the link.

**1d. Same law as before.** The 10-21 atmosphere law M = (a + h)/(a sin e + h) is this family with r = a/h, and it equals 1 + F with σ = (r/(1 + r))(1 − sin e), F(horizon) = r (BR2). [checked]

**1e. Two observers, shared focal point off the zenith.** If the shared focus P sits off the zenith by α in the moon's vertical plane (Theorem 7.4 chart), size goes as 2/(1 + cos φ) with φ the angle from P. The smallest moon is then at elevation 90° − α, not at the zenith (70° for α = 20°), and the curve depends on the moon's azimuth. The single-observer law is the special case P = zenith. Ω_P = 1 − (ℓ/Q)² changes the ratio law only through where P is. No data exist on azimuth dependence. [checked] for the geometry, [reading] for the application.

## 3. Data (Part 2)

| Series | Source | Elevations | Notes |
|---|---|---|---|
| HB_EGB, HB_AHH, HB_LMH | Holway and Boring 1940, digitized 10-30 from Borghuis 1999 Fig 9 (from Higashiyama 1992) | 2.4 to 55 | ±0.02 digitizing [cited] |
| RU_VR | Rudrauf et al. 2020, J Theor Biol, arXiv:1809.04414 Fig 3b, environment On, group mean, 6 participants | 10 to 70 (ref 10) | digitized here from the figure, area converted to diameter by square root, ±0.01 [cited] |
| KG_1962 | King and Gruber 1962, Science 135:1125, afterimages | 0, 45, 90 | numbers via a secondary summary, original not seen [cited] |
| Zenith only | Rock and Kaufman 1962, Science 136:1023 | 0, 90 | zenith 1/1.34 = 0.746, quoted in arXiv:2306.13656 [cited] |

Searched but no per-elevation size numbers reachable: Kaufman and Kaufman 2000 PNAS (horizon vs 45 degrees, distance tasks only), Ross and Plug 2002 book (not openly available), Suzuki 1991, Carbon 2015, Baird and Wagner 1982, Reimann, Miller and Neuberger. Higashiyama's table of moon size vs elevation (Ritsumeikan review PDF, Table 1) is model output from his visual-angle power law, not data, so it was not used. Sky-dome bisector values were not needed: the dome flatness is fitted.

**T1 shape** (per-series fit, r in [0, 1], dome k ≥ 1):

| Series | n | r | RSS B | k (dome) | RSS D |
|---|---|---|---|---|---|
| HB_EGB | 12 | 1.000 (free 1.325) | 0.0681 | 2.463 | 0.0326 |
| HB_AHH | 10 | 0.920 | 0.0051 | 1.986 | 0.0068 |
| HB_LMH | 12 | 0.668 | 0.0291 | 1.717 | 0.0318 |
| RU_VR | 7 | 0.125 | 0.00016 | 1.125 | 0.00016 |
| KG_1962 | 3 | 0.661 | 0.0004 | 1.677 | 0.0008 |

Pooled n = 44: dAIC = AIC_D − AIC_B = **−15.57, dome favoured** (registered result). Not registered, reported for honesty: with r unbounded dAIC = +1.88 (no decision); without EGB, n = 32, dAIC = +4.16 (moon law favoured). The moon law fits 4 of 5 series better or equally; it loses on EGB because EGB's curve falls further than the family allows (5 EGB points sit more than 0.05 below the r = 1 curve, at 23 to 50 degrees). [checked]

**T2 bound:** measured zenith ratios 0.615 and 0.746, both above 0.5. **Holds.** The Plug and Ross review range (elevated moon 0.50 to 0.67, no elevation given) also sits inside. Dome-derived ratios of 0.28 to 0.42 from the 10-30 report are model output, not size measurements, and do not count by the pre-registration. Verbal estimate studies with ratios above 2 would break the bound if they hold at the zenith; none with a stated elevation was found. [checked]

**T3 P3 proper:** r on HB data at 31 degrees and below, normalized at 2.4 degrees: r = 0.971 (bootstrap 95% 0.831 to 1.126). Predicted zenith 0.507 (0.470 to 0.546). The 10-30 value gives 0.5414. Measured: King and Gruber 0.615 (+0.108), Rock and Kaufman 0.746 (+0.239). **Fail.** Caveat: the low-elevation data and the zenith data come from different studies, methods and stimuli (seated matching vs afterimage vs artificial moon). A same-observer curve to 90 degrees does not exist in what was reachable. [checked]

**T4 balance:** 0.615 and 0.746 vs 0.50 ± 0.05. **Fail.** [checked]

## 4. What is now formal

- Theorem (moon family). Within inversions that keep the sky sphere and swap zenith and nadir, perceived size relative to the horizon is 1/(1 + r sin e) with r = (k⁴ − 1)/(k⁴ + 1) ∈ [0, 1]. The stereographic chart is the edge r = 1. Proof in 1b, exact.
- Corollary (bound). Zenith/horizon ≥ 1/2 for every member. Data so far respect it.
- Corollary (unit). The observer's unit never enters a ratio; only r is observable.

## 5. What stays a picture

- That perceived moon size is the chart magnification at all.
- That r is "where the shared now sits under the sky".
- The off-zenith shared focus (1e): a prediction of azimuth dependence with no data.

## 6. What a v6 doc should say instead

"The moon law has one free number, the horizon value F_h. Its whole elevation curve is 1/(1 + F_h sin e), and the geometry caps F_h at 1, so the zenith moon is never less than half the horizon moon. The balance (F_h = 1) is the strongest moon illusion the fold allows, not the typical one. The real sky sits inside the cap: measured zenith moons are 0.6 to 0.75 of the horizon moon, so F_h runs about 0.3 to 0.65 there, while Holway and Boring's low-sky data sit near F_h = 1. One fixed F_h does not carry the low sky to the zenith, so P3 as written did not reproduce. The cap is the part that holds and stays at risk: one clean measurement of the zenith moon below half the horizon moon ends it." Replace "F = 0.847 from 0 to 30 degree data" with "F_h = 0.847 from 2.4 to 55 degree data; 0.971 from data at or below 31 degrees".

Next data that would decide it: the same-observer rising-moon matching run already laid out in the 10-30 report (section 6), with an added azimuth check for 1e.
