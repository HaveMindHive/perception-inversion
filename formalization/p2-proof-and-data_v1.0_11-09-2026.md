# P2, the gaze loop: proof and data (11-09-2026)

Script: `p2-proof-and-data_v1.0_11-09-2026.py` (runs clean, all asserts pass). Log: `p2-proof-and-data-run_v1.0_11-09-2026.log`. Every number here comes from that run.

## 0. Verdict

- **The number.** 21.71° is 360·(1 − cos 20°) = 21.7106565°. It is the enclosed solid angle of a 20° cap. The model writes it five ways (4π sin²(θ/2), 4π(ℓ/Q)², 4π(1 − Ω_P), 4πF/(1 + F), 4πn/Q), and they are all the same number. Q drops out. **[checked]**, **[structure]**.
- **What it is in eye science.** A chain of "minimal re-charts" (turn the gaze straight to the next point, no twist about the line of sight) is parallel transport on the sphere of gaze directions. Its loop residual is the classic Helmholtz torsion that a closed eye path would pick up. **Listing's law exists to cancel it**: under Listing's law eye orientation depends on gaze direction only, so any closed loop returns the eye exactly (0 torsion). The "false torsion" of Listing's law at a tertiary position is the same leak taken over one right triangle, 2·atan(tan(a/2)·tan(e/2)). **[checked]** for the math, **[cited]** for the physiology.
- **Data.** The pre-registered eye-torsion kill fired. On a 20° circle (Ferman, Collewijn and Van den Berg 1987), the clockwise vs counterclockwise torsion split is 1.79 ± 0.61°, which is 4.1% of the 43.4° the model predicts after one loop. Torsion did not grow from cycle to cycle. Elliptic pursuit (Hess and Thomassen 2014) gives the same answer: about 0.8° of torsion where the model predicts 5.5° to 16.3°. **The leak does not show up as accumulated eye or scene rotation.** The perception arm has no direct data, and the indirect data point the same way.
- **What survives, and it is theory-specific in reading only.** The mirror line is Listing's own coordinate, exactly: with n/Q = sin²(ρ/2), F(n) = tan²(ρ/2) = |Listing rotation vector|², and Ω_P = cos²(ρ/2) = q₀², the squared scalar part of the eye's rotation quaternion. **[checked]**, exact (sympy).

## 1. Pre-registered tests (fixed before any literature search; the text is also in the script header)

- Prediction (sphere reading): head-fixed gaze traced once around a circle of angular radius θ comes back with the frame turned by 2π(1 − cos θ) about the start direction.
- KILL (eye): measured net torsion after one closed loop below 25% of 2π(1 − cos θ), or no growth from loop to loop.
- KILL (perception): no perceived tilt of at least 25% of the prediction after a loop.
- ALIVE: 50% or more of the prediction, scaling with 2π(1 − cos θ). Between 25% and 50%: inconclusive.
- Hyperbolic reading (round 3): magnitude 2π(cosh r − 1), opposite sense, with the same thresholds.

## 2. Results

| # | Check | Result |
|---|---|---|
| 1 | Five spellings of P2 at Q = 7, 13, 1729, 2001.5 | All equal 21.7106565° to 10⁻³⁰; Q-free |
| 2 | Chain of minimal re-charts around a counterclockwise circle (1500 steps) | Net twist 1.3699°, 5.4692°, 21.7106°, 84.224°, 297.487° at 5°, 10°, 20°, 40°, 80°, equal to 2π(1 − cos r) (mod 360°), turned the same way the loop goes |
| 3 | Listing's law (orientation = minimal turn from the primary direction) | Closed loop returns orientation exactly; 0 net torsion at any size |
| 4 | Fick-gimbal vs Listing orientation at a tertiary position (a, e) | Difference = 2·atan(tan(a/2)tan(e/2)) = spherical excess of the right triangle, to 10⁻²⁵; (14°, 14°) gives 1.727° |
| 5 | Mirror line vs Listing coordinates | F = tan²(ρ/2), Ω_P = cos²(ρ/2), exact |
| 6 | Hyperbolic reading, r = 20° as rapidity 0.349 | 22.156°, opposite sense (0.445° more than the round value) |
| 7a | Ferman 1987, Table 4: torsion at 4 tertiary points on a 20° circle, CW vs CCW, 4 conditions (16 pairs) | CCW − CW = 1.787 ± 0.609° (the thesis states 1.79 ± 0.61°, so the transcription matches). Model: 43.42° after one loop, growing per loop. 4.1%: **KILL**. Torsion repeated from cycle to cycle. |
| 7b | Hess and Thomassen 2014: elliptic pursuit 20° × {15°, 10°, 5°}, torsion amplitude about 0.6 to 0.8° | Model per loop 16.32°, 10.90°, 5.45°. Measured is 4.9%, 7.3% and 14.7% of that: **KILL** |

Notes. The Ferman CW/CCW split is a steady offset, which the thesis puts down to orbital viscous drag. It is not a residual that grows. The Table 4 values were taken from an OCR of the scanned thesis. The column assignment was set by the thesis's own statement that CCW is always more positive, and the pooled mean and SD reproduce its stated 1.79 ± 0.61.

## 3. What is now formal

**Theorem P2.1 (the gaze-loop law).** For a closed gaze path γ on the sphere of directions, a chain of minimal re-charts (Theorem 5.3, Remark 5.6) returns the frame turned about the start direction by the enclosed solid angle Ω(γ). For a circle of angular radius θ:

  Ω = 2π(1 − cos θ) = 4π sin²(θ/2) = 4π(1 − Ω_P) = 4πF/(1 + F), with n/Q = sin²(θ/2).

*Proof.* The re-chart chain is parallel transport (no turn about the line of sight at any step). By Gauss-Bonnet on the unit sphere, the transport holonomy around γ equals the enclosed area. For the cap, the area is 2π(1 − cos θ). The other forms are Theorem 7.4 (Ω_P = cos²(θ/2)) and Theorem 5.4. ∎ **[checked]** (checks 1, 2), **[structure]**: true on any round sphere.

**Which part is generic and which is theory-specific.**
- Generic: the value, its chart independence (the conformal factor of the stereographic chart cancels in curvature, Theorem 5.4), and its Q independence (Proposition 7.1). The stereographic chart adds **no factor**. "Observer distance" enters only as ℓ/Q = sin(θ/2), which is the loop's angle under another name. **[structure]**
- Classical: this is Helmholtz's torsion for an eye turning about axes perpendicular to its current line of sight, and Listing's law removes it. The false torsion of Listing's law is the same holonomy taken over one triangle (check 4). **[cited]**, **[checked]**
- Theory-specific: only the **dynamical choice** that a focus shift is a minimal re-chart from the *current* focus (parallel transport) and not from a fixed primary (Listing). That choice is what P2 tested, and the data choose Listing.
- Also theory-specific: the hyperbolic reading flips the sense and gives 22.16°, so the two curvature signs could be told apart by sign. With no residual measured, neither is supported.

**Proposition P2.2 (the mirror line is Listing's coordinate).** If the primary gaze is the observer O and the straight-back direction is the hole H, a gaze at eccentricity ρ sits at n/Q = sin²(ρ/2), and

  F(n) = tan²(ρ/2) = |r|², with r = tan(ρ/2)·axis, the Listing (Rodrigues) rotation vector,
  Ω_P = 1/(1 + F) = cos²(ρ/2) = q₀².

Listing's plane in rotation-vector coordinates is the D4 stereographic chart (scaled by Q/2). **[checked]** (check 5), **[structure]**. Calling this "perception uses the fold chart" is a **[reading]**.

## 4. What stays a picture

- That focus shifts "transport the frame" in perception. The eye does not do it, and no perceptual study found shows a loop residual near 21.71°. Nakayama and Balliet (1977) show that the brain compensates Listing's position-dependent tilt when it judges the vertical. That compensation is a function of position, not of path. **[cited]**
- The physical substrate leak 4π(ℓ/Q)² for a loop of physical size ℓ. It is untouched by this test and stays as small as Section 14 says unless Q is small.

## 5. What a v6 doc should say instead, in tUrUq's terms

- Retire P2 as written ("a gaze loop leaves a 21.71° tilt"). The eye and the seen scene come back square, measured to within a couple of degrees, and nothing builds up over loops.
- Replace it with: **the leak is real geometry, and the perceiver closes it.** Each gaze position has one orientation, set from a fixed home (Listing's law). That is the map redrawing itself so the leak does not pile up (his Aug 14 words: "the leak is the map redrawing itself"). The leak still shows, small and fixed by position, as Listing's false torsion: the triangle law 2·atan(tan(a/2)tan(e/2)), 1.73° at (14°, 14°). **[reading]** for the identification; the math is **[checked]**.
- Add P2.2 as a bridge: the asymmetric mirror line F = n/(Q − n) is the squared Listing rotation vector, exactly. Eye science already uses his chart to keep gaze from twisting. **[structure]**: it is generic sphere geometry, not evidence that Q is 1729.

## Sources [cited]

- Ferman L., Collewijn H., Van den Berg A.V. (1987). A direct test of Listing's law II: human ocular torsion measured under dynamic conditions. Vision Res 27:939 to 951. Table 4 and text read from the Ferman thesis, Erasmus University: https://repub.eur.nl/pub/40248/
- Hess B.J.M., Thomassen J.S. (2014). Kinematics of visually-guided eye movements. PLoS One. https://pmc.ncbi.nlm.nih.gov/articles/PMC3994052/
- Haslwanter T. et al. (1991). Smooth pursuit eye movements obey Listing's law in the monkey. Exp Brain Res 87:470 to 472.
- Tweed D. et al. (1992). Three-dimensional properties of human pursuit eye movements. Vision Res 32:1225 to 1238 (abstract level only).
- Nakayama K., Balliet R. (1977). Listing's law, eye position sense, and perception of the vertical. Vision Res 17:453 to 457.
- Listing's law, path independence: https://en.wikipedia.org/wiki/Listing%27s_law
