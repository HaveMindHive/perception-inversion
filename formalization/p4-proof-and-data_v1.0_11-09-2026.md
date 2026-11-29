# P4: phase steps on wrapping loops, proof and published data (v1.0, 11-09-2026)

Script: `p4-proof-and-data_v1.0_11-09-2026.py` (runs clean with /opt/miniconda3/bin/python3, ends ALL PASS). Log: `p4-proof-and-data-run_v1.0_11-09-2026.log`. Every number below comes from that run.

Labels: **[checked]** verified by the script. **[structure]** true for any p or Q, so it is the frame, not evidence. **[reading]** an interpretation. **[cited]** an external number used as given.

## 0. Verdict

1. **What the model forces.** A loop's phase is a continuous part (enclosed curvature) plus a topological part. Only the topological part is quantized, in steps of 360°·gcd(k,p)/p, and only as a residue mod 360°, never in the phase itself. Contractible loops carry no step at all. **[checked, structure]**
2. **What is theory-specific.** Steps of 360/p on a loop with a Z_p fundamental group are generic quantum mechanics (any flat U(1) bundle). P4's own content is narrower: (a) the vessel is L(9,2), L(8,q), L(1729,12) or L(13832,5199); (b) the atom's phase couples to it through a nonzero sector k; (c) a lab loop can wrap it. None of (a) to (c) is derived yet.
3. **Data.** Two published residuals qualify under the rule set before the data were read. Both sit at lattice point 0, within 0.42σ. That is ordinary agreement, not a step. With 2 points (fewer than the pre-stated 5), every option is **UNTESTABLE** with published data. No kill and no support.
4. **The deeper limit.** If the vessel is physical 3-space, Planck's topology limit means no lab loop can wrap it: lab arms fall 24.6 to 27.2 orders of magnitude short **[cited]**. Then P4 predicts exactly what standard interferometry predicts (zero topological phase). P4 can only be tested if the vessel is something other than the space light moves through, such as the perceiver's own space. In that case a coupling map from address step to atom phase must be written first.
5. **New internal result.** The model's own leak, 4πn/Q at integer heights (Theorem 5.4), steps by 360/Q mod 360° for odd Q and by **720/Q for even Q**. For A and C, the leak lattice is the same as the lens lattice (40°; 0.20821°). For B and D it is twice the lens step (90°, not 45°; 0.052053°, not 0.026027°). **[checked]** This is the odd/even split again: the odd loops agree with themselves, and the even loops do not.

## 1. Pre-registered tests (written before any residual was read)

- Steps tested: s = 40°, 45°, 360/1729° and 360/13832°. The lattice is anchored at 0, since a contractible loop gets no topological phase.
- A datum is a published residual d = measured minus *a priori* predicted phase, with a stated 1σ uncertainty u and no fitted offset.
- A point is informative for step s only if the expected mean resultant under the lattice hypothesis, exp(−½(2πu/s)²), is at least 0.5. That means u ≤ 0.1874·s.
- Test: Rayleigh test on θ_i = 2π d_i / s, using Zar's p-value.
- **Support:** at least 5 informative points, p < 0.01, a mean angle within s/8 of 0, **and** at least one residual on a *nonzero* lattice point (|d| > 3u). Clustering at 0 alone is generic agreement.
- **Kill:** at least 5 informative points, and some |d| > 3u lies more than s/4 from every lattice point.
- Anything else is UNTESTABLE or INCONCLUSIVE.

## 2. The proof

**T1 (flat holonomy is a root of unity).** On M = S³/Z_p, a flat U(1) connection has a holonomy h that maps π₁ = Z_p into U(1). Because g^p = 1, h(g)^p = 1, so h(g) = e^{2πik/p}. A loop in class g^j picks up 2πjk/p mod 2π. The steps actually seen are multiples of 360°·gcd(k,p)/p. **[checked]** exactly for every k when p < 20, and **[structure]** in general.

| Loop | Base step | Steps a sector can show |
|---|---|---|
| A L(9,2) | 40° | 120° (order 3) or 40° (order 9) |
| B L(8,q) | 45° | 180°, 90°, 45° |
| C L(1729,12) | 0.208213° | 360/7 = 51.43°, 360/13 = 27.69°, 360/19 = 18.95°, 360/91, 360/133, 360/247, 360/1729 |
| D L(13832,5199) | 0.026027° | 31 divisor orders, finest 360/13832 |

For C, the coarser steps a sector can show are the three fold axes and their products (7, 13, 19, 91, 133, 247). A Z_1729 sector carried by only one axis would show 51.43°, 27.69° or 18.95° steps, not 0.208° **[checked, structure]**.

**T2 (Gauss–Bonnet alone gives no step below 360°).** In the Euclidean theorem the right-hand side is 2πχ. That is a whole number of turns, so it vanishes mod 360°. In the Lorentzian version (Swan–Hogan, rapidity angles) the right-hand side is 0. So the angle sum never forces a step finer than a full turn, whichever angle type the fold uses. A step below 360° has to come from torsion in π₁ (T1) or from discrete addresses (T3). **[checked]**

**T3 (the model's own leak).** leak(n) = 4πn/Q. On integer n, the set of values mod 360° is the multiples of 360·gcd(2,Q)/Q. **[checked]** exactly for Q = 3 to 399.
- Q = 9: 40°. Q = 1729: 0.208213°. These match the lens step.
- Q = 8: 90°. Q = 13832: 0.052053°. These are twice the lens step.

**T4 (where the quantization lives).** phase(γ) = ∫_Σ F + 2πjk/p. Two loops in the same class differ by a continuous curvature term. Only the residue left after removing the curvature part sits on the lattice. **[checked]** numerically. So an experiment must predict the continuous phase absolutely and then test the leftover mod s.

**T5 (wrapping).** On a round L(p,1) of radius R, the shortest loop that wraps is 2πR/p. A 0.25 m arm wraps only if R ≤ 0.358 m (A), 0.318 m (B), 68.8 m (C) or 550 m (D). A 100 m arm (MAGIS scale) wraps only if R ≤ 143 m, 127 m, 27.5 km or 220 km. If that were physical space, light would show repeated copies of the lab at those distances. Planck 2015 XVIII puts the inscribed radius of any compact domain above 0.94·χ_rec ≈ 4.0×10²⁶ m **[cited]**.

**What generic interferometry already predicts.** Phase is continuous in the fields: Aharonov–Bohm phase scales with flux, gravitational phase with m∫Φdt/ħ, and shear with the enclosed curvature (Swan–Hogan). Only the phase mod 2π is read per fringe, and it is unwrapped by scanning. Any Z_p loop structure gives steps of 360/p in its sectors. The parts specific to P4 are the value of p, a nonzero sector k, and a physical loop that wraps.

## 3. Data

Sources searched: Swan & Hogan 2025 (arXiv 2508.21331), Overstreet et al. 2022 (Science 375, 226) and its follow-up arXiv 2209.02214, Asenbaum et al. 2017 (PRL 118, 183602) and 2020 (PRL 125, 191101), Rosi et al. 2014 (Nature 510, 518), and Panda, Müller et al. 2024 (Nature 631; arXiv 2310.01344).

| Source | Residual (deg) | u (deg) | Qualifies? |
|---|---|---|---|
| Panda 2024: a_mass − a_calc = −1.9 ± 6.3 nm/s², φ = m·a·Δz·τ/ħ (Δz = 4.2 µm, τ = 2.3 s) | −0.00220 | 0.00730 | yes **[cited]** |
| Asenbaum 2020: η = 1.6 ± 3.8 ×10⁻¹², prediction 0; 8 mrad ↔ 1.4×10⁻¹¹ g (conversion cross-checked against n·k·g·T²) | +0.05238 | 0.12596 | yes **[cited]** |
| Asenbaum 2017: 1.0 rad brick phase "in agreement" | residual shown only in a figure | | no |
| Overstreet 2022 / 2209.02214: reduced χ² = 1.1 | points shown only in Fig. 2 | | no |
| Rosi 2014 | G is the fitted quantity, so the residual is 0 by construction | | no |
| Swan & Hogan 2025 | theory only; no data | | no |
| Müller-group α (recoil) | phase fitted to the recoil frequency | | no |

Results under the pre-stated rules **[checked]**:

| Step | Largest informative u | Informative points | At 0 | Nonzero hits | Rayleigh | Verdict |
|---|---|---|---|---|---|---|
| 40° (A) | 7.50° | 2 | 2 | 0 | p = 0.135 | UNTESTABLE |
| 45° (B) | 8.43° | 2 | 2 | 0 | p = 0.135 | UNTESTABLE |
| 0.208213° (C) | 0.0390° | 1 (Panda) | 1 | 0 | p = 0.466 | UNTESTABLE |
| 0.026027° (D) | 0.00488° | 0 | n/a | n/a | n/a | UNTESTABLE |

For 40° and 45°, the data are easily fine enough, but every point sits at 0. Every loop in these experiments is contractible, so the model's own reading gives 0 here. A coarse lattice cannot be told apart from ordinary agreement unless some loop wraps. For D, even the best published residual is not fine enough.

## 4. The experiment that would test it

1. **Choose the vessel's physical home first.** If it is physical space, P4 cannot be tested in a lab (T5), and its lab prediction equals the standard one. If it is the perceiver's space (one per perceiver), write the map from an address step to an atom phase before measuring. This is the open item that blocks P4.
2. **Geometry.** Use loops that wrap something, with matched enclosed curvature, run in pairs of different winding j. A ring-trap (toroidal) atom Sagnac interferometer gives non-contractible loops in the apparatus. Subtract the Sagnac term (Ω·A) and the gravity phase predicted *a priori*, then test the leftover mod s.
3. **Precision per point** (pre-stated rule u ≤ 0.1874·s):

| Loop | Max u per point | N needed at 1 mrad | N needed at 0.1 mrad |
|---|---|---|---|
| A, 40° | 130.8 mrad | 5 | 5 |
| B, 45° | 147.2 mrad | 5 | 5 |
| C, 0.20821° | 0.681 mrad | about 92 | 5 |
| D, 0.026027° | 0.0851 mrad | not reachable | about 32 |

4. **Reading the outcome.** Support means at least one leftover |d| > 3u that sits on a nonzero step of 360m/p, with Rayleigh p < 0.01 over N ≥ 5. Kill means a leftover |d| > 3u that sits more than s/4 off every step. One caution: a ring-trap loop wraps the apparatus, not space. A positive result would show a Z_p structure in the atom-light system, and tying that to the vessel still needs step 1.

## 5. What is formal, what stays a picture

- **Formal:** T1 to T4 (quantization is in the residue; step 360·gcd(k,p)/p; Gauss–Bonnet adds nothing below a full turn; the leak lattice is 360/Q for odd Q and 720/Q for even Q).
- **Picture:** that atom phase couples to the vessel at all; which sector k; the vessel's size and where it lives.
- **For the v2.x paper:** change the P4 row from "steps of 360°/p only" to "residues after the curvature phase lie on multiples of 360°·gcd(k,p)/p, only for loops that wrap". Add the T3 note: for even loops, the model's leak steps by twice the lens step.

## 6. In his terms

"A loop's phase has two parts. The curvature it holds is smooth, and that part is the same in any theory. The loop's own count around the vessel is stepped: 40° on the 9-loop, 45° on the 8-loop, and on the 1729-loop the steps can show up as 51.4°, 27.7° or 18.9° when only one fold axis carries the sector. Every lab measurement so far lands on the zero step, because no lab loop goes around the vessel. If the vessel is the space light moves through, no lab can reach around it. If the vessel is each perceiver's own, we first have to say how a perceiver's step turns an atom's phase. And the fold line's own leak agrees with the 9 and 1729 loops but steps twice as coarse on the 8 loops: the odd loops are consistent with themselves." **[reading]**
