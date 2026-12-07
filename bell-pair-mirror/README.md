# bell-pair-mirror

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24614712.svg)](https://doi.org/10.5281/zenodo.24614712)


Bell's theorem with every assumption named, kernel-checked in Lean 4, and a deterministic, local model built from Turaq Rayn-McLean's observer/operator geometry that reproduces the quantum singlet exactly, with no sign or weight put in by hand.

## Results (Lean 4 + Mathlib; no `sorry`, no `native_decide`; axioms `propext`, `Classical.choice`, `Quot.sound` only)

**`lean/BellCHSH_v1.0_11-27-2026.lean`**
- `bell_chsh`: a hidden-variable model that is a probability model, deterministic with outcomes ±1, measurable, local on each side, and **measurement independent** (the distribution of the hidden variable does not depend on the settings) has |CHSH| ≤ 2. Each assumption is a separate named hypothesis.
- `settingModel_corr`: drop measurement independence only. A deterministic, local model then reproduces **any** correlation table with |c| ≤ 1.
- `singletModel_corr`, `singletModel_chsh`, `singletModel_eq_quantum`: in particular the singlet, E(a,b) = −cos(a−b) at every pair of angles, equal to the quantum prediction, and CHSH = −2√2. `singletModel_not_MI`: by `bell_chsh` it cannot be measurement independent.
- `tsirelson`: Mathlib's `tsirelson_inequality`, reused.

**`lean/BellScaledPerception_v1.0_11-27-2026.lean`**: the observer/operator model.
- One observer; one operator seen at once at the past end and the future end of a unit leg; the shared now is a point X at distance D. The weight of the now is the past/future asymmetry of the **pair-mirror ratio** F = |XA|²/|XB|² (PIT whitepaper v2.2, D6), with F_AB · F_BA = 1 (`F_mul_swap`).
- `w_eq_F`, `w_eq_proj`: that asymmetry equals the linear projection weight exactly; the scale D cancels.
- Each station reads its own ordered ratio: A reads past/future (+1 facing), B reads future/past (−1 facing). `A_from_pf`, `B_from_fp`: each outcome is the sign of that reading. No sign is inserted by hand.
- `corr_eq`: E(a,b) = −cos(a−b) for **every** scale D > 0. `chsh_eq`: CHSH = −2√2. `marginalA`, `marginalB`: both marginals vanish (no signalling).

**`python/`**: the numerical runs with asserts, including the generic check: of the size laws r⁻¹, r⁻², r⁻³, r⁻⁴, exp(−r), only the squared-distance ratio r⁻² gives the singlet, and it does so at every scale. Using both legs gives 3.52, beyond the quantum bound.

**`notes/`**: the pre-registrations (written before computing; the notes record where a reading was not blind) and the full results.

## What is and is not claimed

- Bell's theorem stays true. The model keeps locality and determinism and gives up **measurement independence**; that is the assumption it drops, and it says so.
- **The model itself is known.** Degorre, Laplante and Roland, *Simulating quantum correlations as a distributed sampling problem*, Phys. Rev. A 72, 062314 (2005), arXiv:quant-ph/0507120, Theorem 4, use the same weight |a·λ| and outputs. Hall, Phys. Rev. Lett. 105, 250404 (2010) and Phys. Rev. A 84, 022102 (2011), give models that need less measurement dependence.
- **What is new here:** (1) the weight is not chosen; it is derived from the pair-mirror ratio of one operator's past and future images, and the scale cancels; (2) the singlet's minus sign comes from the two facings, past/future = 1 and future/past = −1; (3) the formal statements: Bell's bound with measurement independence as an explicit hypothesis, and the Lean proof that dropping it alone admits every correlation table. As far as we found (searches of Mathlib, Physlib and public Lean repositories, 11-27-2026), these last two were not in Lean before; Mathlib and other projects have the algebraic CHSH and Tsirelson bounds.

## Check it

The files need only `import Mathlib`. They were checked with Lean v4.37.0-rc1 and Mathlib commit 31ce06ea (the environment of leanprover-community/riemann-hypothesis); each compiles in seconds:

    lake env lean lean/BellCHSH_v1.0_11-27-2026.lean
    lake env lean lean/BellScaledPerception_v1.0_11-27-2026.lean

## Credits and licence

Theory and direction: Turaq Rayn-McLean (havemindmedia.com). Formalization and computation: Claude (Anthropic) under his direction. Apache-2.0.
