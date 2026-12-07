# Perception Inversion Theory

Turaq Rayn-McLean

## Statement

Perception Inversion Theory holds that the world is as observed and that perception is an inversion of it. Physics is read outward from the incident of observation (IO). Time is an axis of perception, not a primitive. Zoom is the displacement of the incident of perception (IP) toward the incident of observation. These are the theory's postulates **[theory]**.

The theory is formalized in one geometric model: the asymmetric mirror line. Every result in the model carries one of four labels:
- **[proven]**: a theorem of the model;
- **[geometry]**: true of any inversion and any Q;
- **[theory]**: the author's position;
- **[standard model]**: the standard account or published data.

The standard account is retained as a restricted case.

## Contents

| Path | Content |
|---|---|
| `WHITEPAPER_v2.2_11-09-2026.md` | The formal statement: postulates, definitions, theorems, labels, withdrawn claims (§17), proposed tests (§24), current data (§25), verification table (Appendix A). |
| `lean/` | Lean 4 / Mathlib formalization. 105 theorems, kernel-checked, no `sorry`, axioms `propext`, `Classical.choice`, `Quot.sound` only. |
| `formalization/` | Exact-arithmetic verification scripts and per-claim notes cited by the whitepaper. `earlier-versions/` holds whitepaper versions 1.0 to 2.1 unchanged. |

## The model

**Definition (the asymmetric mirror line).** For a fold size Q and a step 0 <= n < Q,

    F(n) = n / (Q - n).

The observer stands at n = 0, the hole at n = Q. The construction is the author's (March 2026).

### Proven results

Each result below is proved in `lean/PerceptionInversion.lean`; the theorem name is given.

1. **Mirror.** F(Q - n) = 1/F(n) (`prop_4_1_mirror`).
2. **Balance.** F(n) = 1 if and only if 2n = Q (`prop_4_2_balance`).
3. **Void.** For odd Q no whole step is the balance (`prop_4_2_void`). For Q = 2m + 1 the two steps either side multiply to 1 (`prop_4_2_product`), and their gap is exactly 4Q/(Q² - 1) (`prop_4_2_gap`).
4. **Fixed points.** F(n) = n if and only if n = 0 or n = Q - 1 (`prop_4_3_fixed`).
5. **Inversion identity.** (F + 1)(Q - n) = Q (`prop_4_4_inversion`).
   - Classical source: the product law of inversion in a circle, and Thales' theorem for an opposite pair.
   - Departure: the product is read as the perceiver's chart, with the observer and the hole as the two poles.
6. **Stereographic identification.** Take a sphere of diameter Q with the hole at its top. The point at height n, projected from the hole to distance d, satisfies (d/Q)² = F(n) (`thm_5_1_stereographic`). The chart's scale is Ω = 1/(1 + F) (`thm_5_1_scale`).
   - Classical source: stereographic projection.
   - Departure: the projection is identified with perception along the observer-hole axis. The same map yields the focus law 2/(1 + cos θ), the moon law 2/(1 + sin e) and the bubble law d' = a·d/(a + d) (whitepaper §5).
7. **Stepping.** Stepping n → n + 1 acts on F as a parabolic map, with trace²/det = 4 (`prop_4_8_step_map`, `prop_4_8_parabolic`).
8. **Zoom.** Zoom of power M divides the line: F(n') = F(n)/M (`z4_zoom_divides`).
   - It fixes IP = IO (n = 0) and the hole (n = Q) (`z4_fixed_zero`, `z4_fixed_hole`).
   - It is hyperbolic for M ≠ 1, with trace²/det = 4 + (M - 1)²/M (`z4_turn_class`, `z4_is_turn`).
   - As M → ∞ every point tends to IP = IO; as M → 0 every point tends to the hole (`t3_zoom_in_limit`, `t3_zoom_out_limit`).
   - Magnification M at distance d equals viewing from d/M (`z1_zoom_is_ip_moved`).
9. **One-way speed of light.** Split the round trip at ε: outbound speed c/(2ε), inbound speed c/(2(1 - ε)). The speed ratio is ε/(1 - ε) (`thm_20_1_ratio`), and the round trip is 2L/c for every ε (`thm_20_1_round_trip`). With ε = n/Q the ratio is F(n) (`thm_20_1_is_F`).
   - Classical source: Reichenbach's synchrony parameter. Einstein's convention ε = 1/2 is the balance F = 1.
   - Departure: the mirror line is the one-way speed ratio, and the observer's step fixes ε.
10. **Time for space.** With ε = sin²(θ/2), F = tan²(θ/2) (`thm_21_1_tan`). The incoming time stretched by 1 + F is the round trip T (`thm_21_1_conserved`).
11. **The pair.** F(n)·F(Q - n) = 1, and ln F(n) + ln F(Q - n) = 0 (`thm_23_3_pair`). The two-observer lag n(Q - n)/(cQ) = (Q/c)·F/(1 + F)² is the same from either end (`z6_lag`, `z6_symmetric`).
12. **Doppler form.** F(n) = (1 + β)/(1 - β) with β = 2n/Q - 1, and the stereographic distance d/Q is the Doppler factor (`doppler_form`, `map_distance_is_doppler`).
    - Classical source: the relativistic Doppler factor.
    - Departure: the balance n = Q/2 is rest, the two ends are ∓c, at every Q.
13. **Reading Q.** On a whole-step line the least nonzero ratio is F(1) = 1/(Q - 1), so Q = 1 + 1/F(1) (`prop_8_2_min`, `prop_8_2_read`).
14. **Two observers.** The map between two observers fixes only the event (`n2_fixed_point`). The event is their midpoint exactly when the turn is -1 (`n2_midpoint`).
15. **Mirror size.** A face on a plane mirror leaves a trace of exactly half its height at every distance (`mirror_half_size`).
    - Classical source: plane-mirror optics.
    - Departure: the trace is the bubble law at balance (whitepaper §5).
16. **Planck meeting.** A probe's own cycle ħ/(mc²) and its horizon 2Gm/c³ meet at √(ħG/c⁵) for every mass (`t4_planck_meeting`).

### Theory

These items are stated as the theory's position, not as theorems:
- the identification of the chart with perception;
- time as an axis of perception;
- zoom as the displacement of IP toward IO;
- the absence of a true scale (Postulate IX);
- the synced now as potential overlap;
- the physical meaning of Q.

The whitepaper states where each is put in exact form by a [geometry] result.

### Tests and data

- **Proposed tests:** the pie-slice room and recognition-gated sync (whitepaper §24).
- **Results against published data:** whitepaper §16 and §25. Negative results are reported as results.
- **Withdrawn claims:** listed in whitepaper §17.

## Companion formalizations (`lean/`)

- `MirrorCube.lean`: the fold coordinates (n mod 7, n mod 13, n mod 19) of every n in 0 to 1728. 10 theorems, decided by the kernel over all 1729 cases.
- `Degree7.lean`: a circle construction satisfying Ramanujan's Entry 19(xi), cos(2μ) = (2cos ν - 1)·√(4cos ν - 3). 14 theorems.
- `bell/BellCHSH_v1.0_11-27-2026.lean`: the CHSH inequality with each assumption stated as a separate hypothesis, and the correlation tables that remain once measurement independence is dropped (20 theorems). The Tsirelson bound is taken from Mathlib.
- `bell/BellScaledPerception_v1.0_11-27-2026.lean`: from the pair mirror ratio F = |XA|²/|XB|², the singlet correlation E(a, b) = -cos(a - b) and CHSH = -2√2 for every scale D > 0 (21 theorems). Both marginals are 0. The companion repository [bell-pair-mirror](https://github.com/HaveMindHive/bell-pair-mirror) states the relation to the Degorre-Laplante-Roland model.

## Verification

```
cd lean
lake exe cache get
lake build                                   # PerceptionInversion
lake env lean MirrorCube.lean
lake env lean Degree7.lean
lake env lean bell/BellCHSH_v1.0_11-27-2026.lean
lake env lean bell/BellScaledPerception_v1.0_11-27-2026.lean
```

Toolchain `leanprover/lean4:v4.36.0-rc2`, Mathlib `v4.36.0-rc2`. The scripts in `formalization/` run with Python 3 and use exact rational arithmetic where stated.

## Physics under the theory

Each folder was its own repository; its full history is kept here. The old repositories are archived and point here.

| Folder | Content |
|---|---|
| [`shared-now/`](shared-now/) | A precise shared now from Turaq Rayn-McLean's observer/operator construction, computed exactly |
| [`bell-pair-mirror/`](bell-pair-mirror/) | Bell's theorem with every assumption named, in Lean 4; the quantum singlet derived from an observer/operator pair mirror |
| [`su2-gap-criterion-note/`](su2-gap-criterion-note/) | Measuring and mapping the 4D lattice SU(2) mass-gap criterion: box-doubling data, a weak-coupling audit, and routes that fail (Zenodo 10.5281/zenodo.24450219) |
| [`su2-mk-curvature-drift/`](su2-mk-curvature-drift/) | Certified uniform drift for the 4D SU(2) Migdal-Kadanoff recursion: invariant cone, Dobrushin entry, U(1) contrast. Paper + interval-arithmetic certificates. |
| [`vortex-removed-glueball/`](vortex-removed-glueball/) | Glueball channels on center-vortex-removed SU(2) lattice ensembles: data note, data and code |
| [`openai-yang-mills-best-guess/`](openai-yang-mills-best-guess/) | My best guess as to how OpenAI's Yang-Mills existence proof works, from public sources only. Corrections welcome. |

## Web presentation

https://havemindmedia.com/physics/perception-inversion.html, with the Lean proofs at https://havemindmedia.com/physics/perception-inversion-proofs.html.

## License

Text: CC BY 4.0. Code and Lean: MIT. Credit: Turaq Rayn-McLean.
