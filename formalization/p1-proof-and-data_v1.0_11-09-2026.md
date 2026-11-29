# P1 proof and data: chained perception as added rapidities (v1.0, 11-09-2026)

Script: `p1-proof-and-data_v1.0_11-09-2026.py` (exit 0, all asserts pass, /opt/miniconda3/bin/python3).
Log: `p1-proof-and-data-run_v1.0_11-09-2026.log`. Criteria: `p1-preregistration_v1.0_11-09-2026.txt`, written before any literature number was fetched.

Labels: [checked] = verified by the script here. [structure] = true for any power law or any composition, not evidence for the theory. [reading] = interpretation. [cited] = literature value, typed in by hand from the source named.

## 0. Verdict

1. **What the kill test tests is generic.** If exponents multiply under chaining, that is the chain rule in log coordinates. It holds for every power-law composition, and locally for every composition [checked, structure]. Standard psychophysics already relies on it in cross-modal matching, where the matched exponent equals the ratio of the two exponents [cited]. So passing the test would not single out the turn reading.
2. **The fold reading is a relabel of the exponent.** σ = n/(1+n), v = 2σ − 1 = tanh η, and η = ½ ln n are all one-to-one with n. Any statement made only about exponents reads the same in both languages [checked]. With Q → ∞ the hyperbolic turn and the Stevens power law are the same family, with the same group law.
3. **What the fold adds that a plain power law does not.** (a) The **mirror closure**: perceive, then do the inverse task, and you get back the identity (σ_E + σ_inverse = 1). (b) **Shared-Q closure**: turns written as F(d′/Q) = c·F(D/Q)^n with one shared Q form a group, and in a chain the in-between percept drops out of the local exponent: s = n₁n₂(Q − d″)/(Q − D) [checked]. Chains with mixed Q values, and chains of log-quadratic steps, leave their family [checked]. (b) is specific to the fold. (a) is forced by the fold but is also shared by any single-invertible-transform model.
4. **Data.**
   - Chained re-perception (memory psychophysics), 39 cases [cited]: product rule n_c = n², pre-stated family verdict **MIXED, not decided**. Median |δ| = 0.089, 22/39 single cases pass, δ < 0 in 72%.
   - The sharp subset (n > 1) goes against it. A second turn predicts that memory expands further. Memory compressed in 12 of 13 cases, and the product rule passed in only 1 of 13.
   - Mirror test (estimation vs production): **fails** in every case found (|μ| = 0.15 to 0.69). This is the known regression effect.
   - Q: still not reached by any chained dataset.

## 1. Pre-registered tests (verbatim summary of the criteria file)

- δ = ln n_c − (ln n₁ + ln n₂). A single case passes if |δ| ≤ 0.10 (no study reported a usable SE). Family PASS: median |δ| ≤ 0.10 AND ≥ 2/3 of cases pass. KILL: median |δ| > 0.20, or ≥ 80% of cases share a sign with median |δ| > 0.10. Anything else: mixed.
- Rivals for memory designs: R1 second turn (n_c = n²) vs R0 stored percept (n_c = n). Count which is closer.
- Mirror test: μ = ln n_E − ln n_P (both fitted stimulus → response). Pass if |μ| ≤ 0.10.
- Cross-modal transitivity: same δ. **Not run.** The tables (Stevens 1959/1960 handgrip, Stevens 1966, Stevens & Marks 1965/1980, Mashhour & Hosman) sit behind publisher bot checks. I did not get around those. Only qualitative statements are used [cited]: the transitivity holds once the regression effect is corrected (reanalysis of Mashhour & Hosman), and commutativity of chained loudness/brightness productions held in 33/40 subject tests (Ellermeier, Kattner & Raum 2021, PMC8460511).

## 2. Results [checked arithmetic on cited numbers]

Source for the memory table: Hubbard 1994, *Psychological Research* 56:237-250, Tables 1-3 and text (Moyer 1978; Kerst & Howard 1978; Bradley & Vido 1984; Algom, Wolf & Bergman 1985; Da Silva et al. 1987 ×2; Kerst, Howard & Gugerty 1987; Kemp 1988; Hubbard 1988). Plus Wiest & Bell 1985 (*Psych. Bull.* 98:457) meta-analysis of 70 distance studies: perceived 1.08, remembered 0.91, quoted via secondary sources.

| quantity | value |
|---|---|
| cases | 39 (21 from Hubbard 1988; its 7 delays share 3 perception exponents, so they are not independent) |
| median \|δ\| for n_c = n² | 0.089 |
| single passes | 22/39 (56%), below the 2/3 bar |
| δ < 0 | 72% |
| pre-stated family verdict | **MIXED, not decided** |
| R1 (n²) closer than R0 (n) | 25/39 |
| without Hubbard 1988 | median \|δ\| 0.103, 9/18 pass |
| free fit (secondary) | ln n_c = 1.11·ln n − 0.180. Slope near 1, not 2: memory looks like the percept times a fixed shrink (≈ 0.84), not a second turn |
| **n > 1 subset (secondary, the sharp one)** | 13 cases. The second turn predicts n_c > n; observed in 1/13 (Kerst & Howard 1978: 1.04 → 1.10). Product rule passes 1/13 |
| n < 1 subset | product rule passes 21/26. Here a shrinking memory and a second compressive turn predict the same direction, so this agreement is not specific |
| distance-only | 15 cases, 10 pass. Most of the passes are Hubbard 1988 with n = 0.98, where n and n² differ by 0.02 and cannot be told apart |
| Wiest & Bell (distance meta) | δ = −0.248 (fail). n² = 1.166 predicted vs 0.91 observed |

Mirror test:

| pair [cited] | μ | round-trip σ | verdict |
|---|---|---|---|
| loudness ME 0.60 / MP 0.70 (Stevens & Greenbaum 1966; Stevens & Guirao 1962; cross-study) | −0.154 | 0.462 | FAIL |
| loudness ME 0.60 / MP 0.81 (Hellman 1981) | −0.300 | 0.426 | FAIL |
| regression ceiling, MP/ME "factors reaching two or more" (Stevens & Greenbaum 1966) | −0.693 | 0.333 | FAIL |

In fold terms: the round trip does not land on the balance σ = ½. It lands on the compressive side every time. [reading] Note: the standard fix in psychophysics is to take the geometric mean of the ME and MP exponents. That is exactly the arithmetic mean of the two rapidities, so the standard fix already treats estimation and production as two turns placed symmetrically about the true one [structure].

## 3. What is now FORMAL

- **A1** [structure] For any monotone differentiable f₁, f₂: s_{f₂∘f₁}(D) = s_{f₂}(f₁(D))·s_{f₁}(D), where s = d ln f / d ln D. Proof: the chain rule. Exponent multiplication is therefore generic.
- **A2** [structure] Power laws are closed under chaining (exponent n₁n₂) and under inversion (exponent 1/n).
- **A3** [structure] Scale covariance f(λD) = g(λ)f(D) forces f = C·D^a. Proof: differentiate at λ = 1 to get D·f′ = g′(1)·f, then solve. A chain with constant exponents can only be made of power laws.
- **A4** [checked] σ = n/(1+n): chaining gives σ = σ₁σ₂/(σ₁σ₂ + (1−σ₁)(1−σ₂)), inversion gives σ → 1 − σ, and v = tanh η adds like a boost. All of these are bijective relabels of n.
- **A5** [structure] Two-stage rival (sensation β, response stage m, measured n = βm). Re-perception with one response stage gives n_c = β²m, so δ = −ln m. A compressive response stage (m < 1) predicts δ > 0. The data have δ < 0 in 72% of cases, so this rival fits worse than the turn reading. A noise-attenuation (regression) account predicts δ < 0, growing with delay, and fits the sign. The delay trend is mixed: the immediate-delay cases have median |δ| 0.127 and the delayed cases 0.084 (secondary).
- **A6** [checked, the fold-specific theorem] Let F_Q(x) = x/(Q − x) and let a turn be F_Q(d′) = c·F_Q(D)^n. With a shared Q these turns form a group: the chain has exponent n₁n₂, constant c₂c₁^{n₂}, and the same Q. Each turn has an inverse in the family, and the local exponent of a chain is s = n₁n₂(Q − d″)/(Q − D): the intermediate percept d′ drops out. Proof: F_Q∘F_Q⁻¹ = id, plus closure of x ↦ c·x^n. Checked in sympy, and numerically to 40 digits at Q = 10 and Q = 1729.
- **A7** [checked] With different Q per step the chain is no longer a single-Q turn (best single-Q residual SSE 0.00213). Log-quadratic steps compose to a degree-4 polynomial in ln D. Closure under chaining at finite Q is the property a plain power law (Q = ∞ only) and a generic curved fit do not have.

## 4. What stays a picture

- Calling memory "a second turn". The sharp n > 1 subset says memory behaves more like a fixed shrink than a repeated turn. The turn reading survives only where n < 1, and there it cannot be told apart from a shrink.
- σ_walk ≈ ½ as the balance (P1R). A relabel of n ≈ 1; it carries no extra test.
- Two-observer pair consistency F_AB·F_BC = F_AC and F_BA = 1/F_AB: exact, but it telescopes for any ratio [structure].

## 5. What a v6 doc should say instead, in tUrUq's terms

- "Chained perception multiplies exponents" is true of every power law and is no evidence for the fold. The kill rule in Section 16 should not be presented as specific.
- The fold-specific claim is **A6**: when two perceptions share one focal point (one Q), they chain into a single turn with the same Q, and the middle step drops out. When the focal points differ, the chain bends away from any single turn. To test it, you must first reach Q: one scene, one method, a chained task (estimate, then reproduce or re-estimate from memory), with distances out to where curvature shows. No dataset found here reaches Q.
- The mirror closure (perceive, then invert, and land on balance) does not hold in the published estimation/production data. The regression effect pushes the round trip to σ ≈ 0.33 to 0.46. Either the inverse task is not the mirror of the perceiving task, or the mirror is broken by noise. This is a dead result to report plainly, as information.
- Memory data: mixed under the pre-stated rule. Against a second turn where n > 1 (12 of 13 cases compress).

## 6. Sources [cited]

- Hubbard, T. L. (1994). Memory psychophysics. *Psychological Research*, 56, 237-250 (open PDF, sites.usp.br/psicofisica). Tables 1-3 hold all memory numbers used.
- Wiest, W. M., & Bell, B. (1985). *Psychological Bulletin*, 98, 457-470. Values 1.08 / 0.91 taken from secondary quotation, not the original.
- Stevens, S. S., & Greenbaum, H. B. (1966). Regression effect in psychophysical judgment. *Perception & Psychophysics*, 1. Values via Frontiers in Psychology 2021, 12:635557.
- Ellermeier, Kattner & Raum (2021). Cross-modal commutativity of magnitude productions of loudness and brightness. PMC8460511.
- Not reached (publisher bot check): Kerst & Howard 1978 originals, the Stevens handgrip and cross-modal tables, Teghtsoonian & Teghtsoonian 1978. If tUrUq can pull those PDFs, the cross-modal transitivity test can be run with the same script.
