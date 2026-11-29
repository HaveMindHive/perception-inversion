# P1 re-examined: what we called dead, read as hyperbolic turns (v1.0, 11-09-2026)

tUrUq, round 3: "dead is maybe you not percieving my interpretation correctly. lets see what we are calling dead i think hyperbolic turns in a tetrahelical representation like my shadow helix."

Script: `pif-p1-reexamined_v1.0_11-09-2026.py` (runs clean, all asserts pass). Log: `pif-p1-reexamined-run_v1.0_11-09-2026.log`. Data: the same corpus file as the 11-09 test, `~/HaveMindHive/seeing-q-distance-data_v2.0_10-30-2026.csv`, same averaging.

Labels: [checked] = a script here verifies it. [structure] = true for any power law or any inversion, not evidence for the theory. [reading] = interpretation. [cited] = known result used, not re-proved.

## 0. Verdict

**P1 changes meaning. It does not stay dead, and it does not revive with a Q.**

- The "plain power law" that beat the model is not a competitor. It is exactly the hyperbolic-turn form: a squeeze turn of the log-log plane whose exponent n is a fold value. [checked, structure]
- Read that way, the hyperbolic-turn form beats every single-sphere chart we tested before, on all 20 usable series, by 82 to 132 AIC points at equal parameter count. [checked]
- What did not show up is a finite Q. Adding a finite Q to the hyperbolic turn (three ways, one per polarity) does not beat the plain turn under the pre-stated rule. These data do not reach Q. That matches his round-3 words "i dont know if q is something we can measure". [checked]
- Honest limit: any power law is a squeeze turn. Standard psychophysics already describes distance judgements with power laws [cited]. So the data now agree with his reading, but they do not yet single it out. Section 6 gives a test that could.

## 1. What P1 tested, and what "dead" meant

- **Data:** 25 series from 12 studies, 0.4 m to 4.8 km, each with at least 3 distinct distances. Per series, ln(perceived) was averaged at each physical distance.
- **Quantity:** the local log-slope s = Δ ln d' / Δ ln D between neighbouring distances (149 slopes).
- **Model forms:** circular d' = c·Q·tan(D/Q) (slope at least 1, rising); hyperbolic d' = c·Q·tanh(D/Q) (slope at most 1, falling); two-sided (below 1 near, above 1 far).
- **"Dead" numerically:** circular dead because the pooled Spearman(slope, ln D) was −0.200 (needed > 0). Hyperbolic dead because 22 of 25 series had mean slope > 1. Two-sided dead because the near median slope was 1.138 (needed < 1). Post-hoc, a two-parameter power law had the lowest error in 8 of 8 far series.

## 2. Assumptions we imposed that are not his

1. **Hyperbolic meant only tanh.** We tied "hyperbolic" to compressive (slope falling below 1) and "circular" to expansive. In his reading a hyperbolic turn has a direction: it can expand or compress. The sign is the sign of the rapidity, not the sign of a curvature.
2. **A turn had to show as a changing slope.** The old test had no slot for "constant slope that is not 1". A pure hyperbolic turn in log-log has exactly that shape. So the one shape his reading predicts was scored as a failure of all three options.
3. **One perceiver with a hole on the axis.** We used the single-observer chart, not the two-observer pair pencil F_AB = |XA|²/|XB|².
4. **Polarity fixed as finite substrate to infinite perceived chart** (tan and fold pole laws). The bubble polarity and the "held together" option were not fitted.
5. **Q mixed between radius and diameter.** tan(D/Q) puts its pole at πQ/2 (Q as a radius); the fold pole sits at Q (Q as a diameter). In a free fit this is only a relabel, so it did not change the verdict. It would matter if Q were fixed in advance.
6. **Q assumed measurable and the same law for every method.** Blind walking and spoken estimates were pooled.

## 3. His interpretation, worked out

**3a. The power law is a hyperbolic turn [checked, structure].** Put x = ln D, y = ln d'. Seeing distance as it is gives the line y = x. A squeeze turn (u, v) → (e^φ u, e^(−φ) v) about a point on that line turns it into a line of slope n = e^(−2φ). So d' = k·D^n is the identity turned by rapidity φ = −½ ln n about the pivot D* = k^(1/(1−n)), where perceived equals physical.

**3b. The exponent is a fold value [checked].**
- n = σ/(1 − σ) with σ = n/(1 + n). Balance n = 1 sits at σ = 1/2.
- The fold line itself is F = e^(2η) with tanh η = 2σ − 1. Its fixed points σ = 0 and σ = 1 are tanh = −1 and +1: his ±1.
- Swapping perceived and physical (the inverse law) sends n → 1/n. That is the mirror σ → 1 − σ.
- Two perception steps in a row multiply exponents, so rapidities add. With v = (n − 1)/(n + 1) this is the tanh composition rule (v1 + v2)/(1 + v1·v2).

**3c. The pair pencil [checked].** On the line through both observers, F_AB = F(x)². A turn on F_AB is the same family as a turn on F; the square is absorbed. Then one thing that matters: a Möbius hyperbolic turn that fixes both observers only multiplies F_AB by λ². It moves the level, never the exponent. So the exponent n is a turn of the rapidity plane (log-log), not a Möbius turn of the chart. Both are hyperbolic turns, at two levels.

**3d. Q as diameter and radius [structure, reading].** In the pair picture the two observers stand Q apart (diameter) and their shared mirror, the balance, sits at Q/2 (radius). Both are present at once, the way the critical line σ = 1/2 sits inside the strip of width 1. A free fit cannot tell them apart, so "both" costs nothing in the data.

**3e. Polarity, three finite-Q forms, each nesting to the plain turn as Q → ∞ [checked].**
- HT-a: perceived is the infinite chart. ln d' = a + n·ln(D/(Q − D)). Expands toward a pole at Q.
- HT-b: physical is the chart, perceived is the finite substrate (the bubble side). d' = e^a·D^n / (1 + e^a·D^n/Q). Saturates at Q.
- HT-c: both ends finite, the turn lives in the infinite chart. F(d'/Q) = e^a·Q^(n−1)·F(D/Q)^n. This is the "held together" option and was named primary before the fit.

**3f. Tetrahelix [reading].** A tetrahelix step is a screw: a twist plus a climb. Distance-magnitude data can only see the climb, which is the hyperbolic part. The twist is invisible in these data. His airplane notes say "climb by κ per step toward Ro (past, expansion), descend by κ per step toward Wush (future, contraction)", with equilibrium at the crossroads. In this fit that is n > 1, n < 1, and n = 1. Equal steps of κ per stage are equal steps of rapidity, which is exactly what a power law is. Two strands (ln D and ln d') with a third built from them (the turn between them) matches the shadow-helix pattern, but that link is a picture only.

## 4. Pre-stated criteria (fixed in the script header before the first run)

- **H1 (algebra):** every identity in section 3 holds in sympy. Dead on any failure.
- **H2 (2 parameters each):** the hyperbolic-turn form beats each single-sphere chart (tan, fold pole, tanh) by pooled ΔAIC ≥ 10. Not a fresh test: power had already won 8/8 far series. Extending it to all series is new.
- **H3 (Q seen):** HT-c beats the plain turn by pooled ΔAIC ≥ 2 after its extra parameter per series, AND beats a generic three-parameter log-quadratic (equal count) by ΔAIC ≥ 2. Otherwise Q is not reached and P1 becomes "exponent only".
- Primary set: series with at least 4 distances (20 series, 159 points). One common error size in log space.

## 5. Results [checked]

| model (params per series) | pooled SSE | AIC | BIC |
|---|---|---|---|
| hyperbolic turn = power (2) | 4.417 | −489.8 | −367.0 |
| circular tan (2) | 8.434 | −386.9 | −264.2 |
| fold pole (2) | 7.384 | −408.1 | −285.3 |
| tanh (2) | 10.100 | −358.3 | −235.5 |
| log-quadratic, generic (3) | 1.311 | −642.9 | −458.8 |
| HT-a, perceived = chart (3) | 4.403 | −450.3 | −266.2 |
| HT-b, bubble (3) | 1.830 | −589.9 | −405.7 |
| HT-c, held together (3) | 3.780 | −474.5 | −290.4 |

- **H1: holds.** All identities pass.
- **H2: passes.** The turn beats tan by 102.8, fold pole by 81.7, tanh by 131.5 AIC points. It has the lowest error in 18 of 20 series.
- **H3: fails.** HT-c is worse than the plain turn by 15.2 AIC (76.6 BIC) and worse than the generic curve by 168.4. Where HT-c picks a finite Q, it sits at 1.0 to 3.7 times the farthest target in the scene, five times exactly on the edge. That is the fit chasing the scene's edge, the same thing seen on 11-09.
- **HT-b (bubble polarity), reported, not primary:** it beats the plain turn by 100.1 AIC but loses to the generic curve by 53.0. Sensitivity check, not pre-stated: drop the 7 pictorial (screen) Houck series and HT-b loses to the plain turn by 12.9, and the generic curve also loses (by 6.8). The bending lives in the pictorial data.

**Exponents as fold values [checked numbers, reading of meaning]:**
- Blind walking (5 series): median n = 1.036, σ = 0.509. Sits on the balance.
- Spoken estimates (20 series): median n = 1.217, σ = 0.549, rapidity ½ ln n ≈ 0.098. On the expansive (mirror) side.
- The pivot D* (where perceived = physical) ranges from under 1 m to 2 km with no common value. It is not a stable Q.

## 6. What this means, and what would test it properly

- **P1 as written (round chart bends at long range): stays dead.** Nothing above rescues the tan chart.
- **P1 in his meaning (perception is a hyperbolic turn): the data are consistent.** Perceived distance is a constant-rapidity turn of physical distance. The turn's direction depends on how you report: walking sits on the balance, speaking turns toward expansion.
- **Q: not seen.** No finite-Q form earns its extra parameter. Either Q lies beyond 4.8 km for these scenes, or Q is not something a distance judgement can measure, as he said.
- **A test that is specific to his reading (kill test first):** if hyperbolic turns compose, two perception steps in a row must add rapidities, n_total = n1·n2. Kill: in a design where people estimate distance, then reproduce a remembered or reported distance, the chained exponent differs from n1·n2 beyond its error. A Möbius (single-chart) model predicts no such rule. Note: a version of this product rule is already known in cross-modal matching [cited, from recall, verify before use], so the new content would be the fold reading of n (σ = n/(1+n), balance at walking), not the rule alone.
- **For Q:** one scene, one method, per-observer data out to several km. The 10-30 field protocol can carry it if the distance list is widened.

## 7. Files

- `pif-p1-reexamined_v1.0_11-09-2026.py`: algebra checks (sympy), refits, asserts (reproduces the 11-09 power-law errors exactly).
- `pif-p1-reexamined-run_v1.0_11-09-2026.log`: full output, including per-series n, σ, v, D*.
- Fits cross-checked against a global optimizer (differential evolution) on three series; matched to 5 decimals.
