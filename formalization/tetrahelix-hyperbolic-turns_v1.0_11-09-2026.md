# Tetrahelix and hyperbolic turns (v1.0, 11-09-2026)

tUrUq, 11-09-2026: "i think hyperbolic turns in a tetrahelical representation like my shadow helix."

Scripts (run 11-09-2026, both exit clean):
- `tetrahelix-hyperbolic-turns_v1.0_11-09-2026.py`: all checks, parts A to E (exact fractions and sympy where possible; numpy for the curved builds, tolerance 1e-9; mpmath 40 digits for the lens part). Log: `tetrahelix-hyperbolic-turns-run_v1.0_11-09-2026.log`, ends "ALL CHECKS PASSED".
- `tetrahelix-pysr_v1.0_11-09-2026.py`: PySR checker for the screw law. Log: `tetrahelix-pysr-run_v1.0_11-09-2026.log`; front: `tetrahelix-pysr-results_v1.0_11-09-2026.json`.

Labels: **[checked]** a script here verifies it and it says something about this theory's objects; **[structure]** true, but generic geometry (holds for any Q, any helix, any curvature); **[reading]** an interpretation; **[cited]** standard result, not re-proved.

Honesty note on order: the tests in section 1 were written before the runs. Three results (the one screw law in section 2.3, the 135 degree tetrahelix, the closing list) were found while exploring and then pinned down by asserts. They are marked "found, then checked".

---

## 0. Verdict

1. **The tetrahelix is one family across all three curvatures, with one screw law.** Stack regular tetrahedra face to face in round space, flat space or hyperbolic space. The screw that steps one cell has trace T = 2c/(2c+1), where c is cos(edge) in round space or cosh(edge) in hyperbolic space. Every turn of the screw follows from (1 + y1)(1 + y2) = −1. **[checked]** numerically to 1e-9. PySR recovered the law from the geometric data. The family itself is **[structure]**.

2. **Hyperbolic turns make the tetrahelix a loxodromic screw that never closes.** In hyperbolic space each cell step is a turn of 130.65° to 131.81° plus a stretch. As a Möbius map its multiplier is k = e^(ℓ + iα).
   - For the ideal hyperbolic tetrahelix: cos α = (1 − √13)/4 (α = 130.646°), cosh ℓ = (1 + √13)/4, and tr²/det = e^(iπ/3) exactly, which is the ideal tetrahedron's own shape. **[checked, exact]**
   - The flat Boerdijk-Coxeter helix sits between: 131.81°, also never closing. **[checked, exact]**

3. **135° is a circular-turn number, not a hyperbolic one.**
   - The tetrahelix twists by exactly 135° only in round space, with edge a quarter turn. That is the 8-vertex ring of the 16-cell. It closes after 8 steps as the lens space L(8,3), and its born vertex four cells on is the antipode, −v. **[checked]**
   - Every hyperbolic tetrahelix twists by less than the flat 131.81°.
   - 3/8 turn (135°) is a best rational approximation of the flat twist. That is the honest link between 131.81 and 135. **[checked]**
   - The 135.18° Riemann-Siegel reading is not tied to any tetrahelix. **[null]**

4. **The fold line is already a hyperbolic turn.** F(n) = n/(Q−n) is not circular. It is a boost with velocity t = (Q−1)/(Q+1) and rapidity ln(Q)/2. For odd Q that velocity is exactly the void fraction m/(m+1): **3/4 at Q = 7**, 864/865 at Q = 1729.
   - The mirror F → 1/F is a half-turn about the same axis.
   - Boost then mirror is a screw with multiplier **−Q**. **[checked, exact, all Q]** This is generic in Q **[structure]**. It corrects the brief, which listed F as circular.

5. **Shadow helix test: null as stated.** A mod-4 shadow S = (A+B) mod 4 of two tetrahelix strands does not reproduce a third strand.
   - Agreement is 1/4, the chance level, in all three encodings tried.
   - The exact relation between strands is an arithmetic one, A + C = 2B in phase, and it is true of any helix. **[structure]**
   - The strand index (n mod 3) carries no information about r7, r13, r19. **[checked null]**

6. **Lens spaces under a hyperbolic turn.** No closed lens survives. What survives is the circular shadow: the angular part still closes after p steps (1729 or 9) and keeps q³ ≡ −1. The full map never closes; after p steps it is a pure stretch e^(pℓ). This is literally "finite substrate, infinite chart": a finite address ring read off an infinite helix. **[checked]** for L(1729,12) and L(9,2); the construction is **[structure]**.
   - Among circular tetrahelices, only orders 5, 8 and 30 ever close (scan p ≤ 2000). Neither 9 nor 1729 is a tetrahelix closure. **[checked null]**

---

## 1. Pre-registered tests

| # | Test | Dead if |
|---|---|---|
| A1 | Flat helix v(n) = (r cos nθ, r sin nθ, nh), cos θ = −2/3, r² = 27/100, h² = 1/10: edges n→n+1, n+2, n+3 all length 1 (exact fractions) | any edge ≠ 1 |
| A2 | e^(iθ) is not a root of unity (minimal polynomial not monic) | min poly monic |
| A3 | 131.81° equals 135° or 135.18°, or appears in his scalar-shape family θ(n) = arccos(1/(2 sin(π/n))) at integer n | (reported either way) |
| B1 | Classify by tr²/det: re-chart (z+τ)/(1−τz), boost (z+t)/(1+tz), fold line n/(Q−n), S⁻ m/(Q+m), mirror 1/z | (inventory) |
| B2 | Boosts compose by tanh addition; fold line conjugates to a boost; screw = boost with a turn has tr² = 2 + 2cosh(ℓ + iα) | any sympy residual ≠ 0 |
| C1 | Tetrahelix in S³ and H³ by face reflections: the screw v(n) → v(n+1) is consistent along the chain; read its twist α and stretch ℓ; flat limit gives θ = 131.81° and ℓ/L → 1/√10 | inconsistent screw or wrong limit |
| C2 | Ideal hyperbolic tetrahelix on the Riemann sphere (vertices 0, 1, e^(iπ/3), ∞): screw is loxodromic | tr²/det real in [0, 4] |
| D1 | Strand class n mod 3 against fold coordinates (n mod 7, 13, 19) over 3·1729 vertices | (reported) |
| D3 | Shadow: quadrant labels of three strands; does C = (A+B) mod 4 hold for every cell? | agreement < 1 |
| D6 | Is the phase-sum of two strands itself a tetrahelix strand (same turn rate as some family)? | no family matches |
| E1 | Lens generator with one turn made hyperbolic: closes? what keeps order p? | (reported) |
| P | PySR on (c, trace) from the geometry: recovers 2c/(2c+1)? | loss > 1e-10 |

---

## 2. Results

### 2.1 The flat tetrahelix (Boerdijk-Coxeter), edge 1

| quantity | value | label |
|---|---|---|
| twist per cell θ | arccos(−2/3) = 131.8103148958° | [checked, exact] |
| rise per cell h | 1/√10 = 0.3162277660 | [checked, exact] |
| radius r | 3√3/10 = 0.5196152423 | [checked, exact] |
| rise per full turn | 0.8636804779 | [checked] |
| cos 2θ, cos 3θ | −1/9, 22/27 | [checked, exact] |

- **The born vertex.** v(n+4) is the mirror image of v(n) in the face (n+1, n+2, n+3). Each new cell is born by reflecting the old vertex through the shared face. **[checked]**
- **Never periodic.** e^(iθ) = (−2 + i√5)/3 has minimal polynomial 3x² + 4x + 3, which is not monic, so it is not a root of unity. The helix never closes. **[checked, exact]**
- **Three families of strands.** The edges (n, n+k) form k helices for k = 1, 2, 3. With the smallest turn per strand step:

| family | strands | turn per strand step | turn per vertex |
|---|---|---|---|
| k = 1 | 1 | +131.81° | +131.81° |
| k = 2 | 2 | −96.38° | −48.19° |
| k = 3 | 3 | +35.43° | +11.81° |

The k = 2 pair counter-rotates against the other two. **[structure]** The sign comes from taking the smallest representative of each turn.

- **Near-closures.** The continued fraction of θ/2π is [0; 2, 1, 2, 1, 2, 1, 1, 2, 1]. Its convergent denominators are 1, 2, 3, **8**, 11, **30**, 41, 71, 183, 254. None is 7, 13, 19 or 1729. **[checked null]**
- **131.81 versus 135 and 135.18.**
  - 135° is 3.19° away and 135.18° is 3.37° away; cos 135° = −0.7071 against cos θ = −2/3. They are not equal. **[checked]**
  - The real link: 3/8 turn (135°) is a convergent of θ/2π, so 135° is the best "closes after 8" approximation to the flat twist. **[checked]** Section 2.4 shows where 3/8 turns into an exact closure.
  - His scalar-shape family does not contain 131.81° or its supplement 48.19°: arccos(2/3) would need n = 3.704. **[checked null]**

### 2.2 Circular, hyperbolic, screw: the inventory (sympy, symbolic Q)

| map | tr²/det | kind | fixed points |
|---|---|---|---|
| re-chart z → (z+τ)/(1−τz) | 4/(1+τ²) | elliptic: a **circular** turn | ±i |
| boost z → (z+t)/(1+tz) | 4/(1−t²) > 4 | **hyperbolic** turn | ±1 |
| fold line n → n/(Q−n) | (Q+1)²/Q > 4 | **hyperbolic** | 0 and Q−1 |
| S⁻: m → m/(Q+m) | (Q+1)²/Q | hyperbolic | 0 and 1−Q |
| mirror F → 1/F | 0 | elliptic half-turn | ±1 |
| boost then mirror | −(Q−1)²/Q < 0 | **loxodromic** (a screw), multiplier −Q | ±1 |

All rows are **[checked, exact]**.

- **Boosts compose by tanh addition.** (t1 + t2)/(1 + t1·t2). **[checked]**
- **The fold line is a boost.** Change coordinates by w = 1 − 2n/(Q−1). This sends the attracting point 0 to +1 and the [1 = −1] cell Q−1 to −1. In the new coordinate n/(Q−n) becomes exactly the boost with **t = (Q−1)/(Q+1)**, rapidity artanh(t) = **ln(Q)/2**. **[checked, sympy, all Q]**
- **For odd Q = 2m+1, t = m/(m+1) = F(m)**, the fraction just below the void. At Q = 7 it is 3/4; at Q = 1729 it is 864/865. For even Q, t is never a value of the line. **[checked, Q = 2..400]** This holds for every odd Q, so it is **[structure]** of the fold line.
  - **[reading]** The doc's "3/4 makes a 3/4·π torque" read 3/4 as an angle. As a hyperbolic turn, 3/4 is a velocity: the speed of the Q = 7 fold line.
- **The mirror and the boost share an axis.** The mirror commutes with the boost (both fix ±1). Composing them gives a screw with multiplier k = −Q: stretch ln Q plus a half-turn. **[checked]**
  - **[reading]** [1 = −1] at the level of the map: the screw's multiplier is minus the fold size.
- **A general screw.** The loxodromic diag(e^(λ/2), e^(−λ/2)) with λ = ℓ + iα has tr² = 2 + 2cosh(ℓ + iα). **[checked]** It is circular when ℓ = 0, a pure hyperbolic turn when α = 0, and a screw otherwise.

### 2.3 The tetrahelix in all three curvatures (found, then checked)

Regular tetrahedra of edge L are stacked face to face in round space S³ or hyperbolic space H³, using the linear models in R⁴ and R^(3,1). Each new vertex is the reflection of the old one in the shared face. The screw M maps cell n to cell n+1 and is consistent along the whole chain (relative error < 1e-6).

**One law for all curvatures [checked numerically, 13 edge lengths, error < 1e-9]:**
- The screw's trace is T = 2c/(2c+1), with c = cos L in round space and c = cosh L in hyperbolic space.
- Its characteristic polynomial is x⁴ − T(x³ + x² + x) + 1.
- So y = x + 1/x solves y² − T·y − (2+T) = 0, which is the same as **(1 + y1)(1 + y2) = −1**.
- In round space both roots are turns, y = 2cos. In hyperbolic space one root is a stretch (2cosh ℓ) and one is a turn (2cos α).
- Fold-line form of the same law: **T/(1−T) = 2c**, so T = S⁻(2c) at Q = 1. **[checked]** The resemblance to S⁻ is **[reading]**.

**Flat limit.** c = 1 gives T = 2/3 and roots y = 2 (pure translation) and y = −4/3. Then (1 + 2)(1 + 2cos θ) = −1, which gives cos θ = −2/3. This derives the Boerdijk-Coxeter twist in one line. **[checked]** Also ℓ/L → 1/√10 = h as L → 0. **[checked]**

| space | edge | twist α | other root | label |
|---|---|---|---|---|
| H³ ideal | ∞ | **130.6463°** | stretch ℓ = 0.543535 | [checked, exact] |
| H³ | 2 | 131.0308° | ℓ = 0.438759 | [checked] |
| H³ | 1 | 131.4786° | ℓ = 0.281824 | [checked] |
| flat | any | **131.8103°** | translation | [checked, exact] |
| S³, 600-cell | 36° | **132°** | 12° | [checked] |
| S³, 16-cell | 90° | **135°** | 45° | [checked] |
| S³, 5-cell | 104.48° | **144°** | 72° | [checked] |

**The ideal hyperbolic tetrahelix is exact.**
- Vertices sit on the sphere at infinity at 0, 1, e^(iπ/3) and ∞. The born vertex is 3/2 + i√3/2.
- The screw is g = [[e^(iπ/3) − 2, 1], [−e^(−iπ/3), 1]].
- **tr²/det = e^(iπ/3)**, the shape of the regular ideal tetrahedron itself.
- cosh ℓ = (1 + √13)/4 and cos α = (1 − √13)/4.
- Multiplier k = e^(ℓ + iα) = −1.121744 + 1.306622i, with |k| = e^ℓ = 1.722084. **[checked, exact]**
- The √13 is the discriminant T² + 4T + 8 at T = 1. It is forced by the geometry and not chosen, so it is **[structure]**, not a fold-axis signal. |k| = 1.722 is not 1.729. **[null]**

**What hyperbolic turns do to the twist.** They lower it, from 131.81° (flat) down to 130.65° (ideal). They never reach 135° or 120°. **[checked]**

### 2.4 Closing tetrahelices (circular turns only)

A round-space tetrahelix closes after p steps only when both turns are whole fractions of a turn: (1 + 2cos(2πa/p))(1 + 2cos(2πb/p)) = −1. A scan of every p ≤ 2000 with a free action (a, b prime to p) finds **only p = 5, 8, 30**. **[checked]**

| closure | double rotation | lens space | note |
|---|---|---|---|
| 5-cell | 72°, 144° | L(5,2) | [checked] |
| 16-cell | 45°, **135°** | **L(8,3)** | four steps = −identity: the born vertex v(n+4) = −v(n) [checked] |
| 600-cell | 12°, 132° | L(30,11) | Boerdijk-Coxeter ring of 30 [cited, checked] |
| (second 30-ring) | 84°, 156° (7/30, 13/30) | L(30,19) ≅ L(30,11) up to orientation | edge 108°; 7, 13, 19 here are just units mod 30 [structure, not a fold signal] |

- **9 and 1729 never close.** No round tetrahelix closes after 9 or 1729 steps. So L(9,2) and L(1729,12) are not tetrahelix rings. **[checked null]**
- **The 16-cell ring and the octal cycle.** The 8 vertices of the 16-cell ring match the 8 slots of the octal cycle, and "the born vertex is the antipode" is the L(8,q) property found in the two-observer report (observer = own antipode at k = 4). **[checked]** for the geometry; **[reading]** for the match to the octal slots.

### 2.5 Strands, fold axes, and the shadow

- **D1: strand class against fold axes.** The strand class n mod 3 is uncorrelated with the fold coordinates r7, r13, r19. Every (strand, r7), (strand, r13) and (strand, r19) pair occurs equally often over 3·1729 vertices, so the strand index carries no fold-axis information. **[checked null]**
- **D2: the three families as back, forward and fast [reading].** Per vertex, the families turn by α (k = 1), α − 180° (k = 2) and α − 120° (k = 3).
  - The k = 1 helix is fast and forward, k = 2 is backward, and k = 3 is slow and forward. This holds at every curvature tested, from the ideal hyperbolic case to the 5-cell. **[checked]**
  - Mapped onto his axes: r19 fast ↔ k = 1, r7 back ↔ k = 2, r13 forward ↔ k = 3. This mapping is my construction, a **[reading]**.
  - The families have 1, 2 and 3 strands, not 7, 13 and 19.
  - In the 16-cell the three rates are 135°, −45°, 15°, a ratio of 9 : −3 : 1. That is only a curiosity.
- **D3: the shadow test, S = (A+B) mod 4.** A, B, C are quadrant labels (0 to 3) of strand positions.

| encoding | C = (A+B) mod 4 | C = −(A+B) mod 4 | C = (2B−A) mod 4 |
|---|---|---|---|
| consecutive vertices, flat helix, 200 000 cells | 0.2500 | 0.2500 | 0.0709 |
| three k = 3 strands at one height (A, A+120°, A+240°), exact | 1/4 | 1/4 | 1/3 |
| vertex labels n mod 4 | 0.25 | | |

  **Null.** The mod-4 shadow of two strands matches a third strand only at the chance rate. **[checked]**
- **What is exact instead [structure, any helix].**
  - In continuous phase, consecutive vertices satisfy φ(n) + φ(n+2) = 2φ(n+1). Vertices n and n+2 lie on one k = 2 strand and n+1 lies on the other. So the phase-sum of a pair on one strand is twice the born vertex between them on the other strand. In his notation, S = A + B equals 2C as a phase.
  - Quantizing to quadrants breaks this, which is why the D3 rates are low.
  - Strand labels mod 3 satisfy C = −(A+B) mod 3, but only because 0 + 1 + 2 = 3, which is trivial.
- **D5: four labels per cell [structure].** With labels n mod 4, every tetrahedron holds 0, 1, 2, 3 exactly once, like A, T, G, C. The born vertex keeps the label of the vertex it mirrors. **[reading]** This is the closest tetrahelix analogue of a base-pair alphabet.
- **D6: is the shadow a strand?** The phase-sum of two k = 3 strands turns at 2(α − 120°) per vertex. That equals a family's rate only if α = 120° (or 60° or 240°). No tetrahelix in any curvature has that, since the range is 130.6° to 144°. **[checked null]**
- **Context.** The 09-04 corrections in the Shadow Helix white paper already explain the {0, 2} dominance of S by the encoding. Nothing here bears on the DNA data itself.

### 2.6 Lens spaces under a hyperbolic turn

A lens generator turns two circles by 2π/p and 2πq/p. Make one of the turns hyperbolic, a stretch ℓ > 0, and keep the turn 2πq/p. This gives a screw with multiplier k = e^(ℓ + 2πiq/p). **[checked, mpmath, for (1729, 12) and (9, 2), ℓ = 0.01, 0.5435, 1]**

- **The full map never closes.** |k^j| = e^(jℓ) > 1 for every j.
- **The angular shadow keeps order exactly p.** After p steps the screw is back on the same ray, scaled by e^(pℓ). The orbit is a helix that passes the same address once per turn and never meets itself.
- **q³ ≡ −1 (mod p) survives,** because it is arithmetic of the angular part: 12³ ≡ 1728 (mod 1729) and 2³ ≡ 8 (mod 9).
- **What is lost.** In L(p,q) the two circles can be swapped (L(p,q) ≅ L(p,q⁻¹)). Once one circle is a stretch it cannot be swapped with the turn. **[structure]**
- **The quotient [structure, cited].** The space divided by the screw is one open solid torus, not two glued into a closed lens. Its boundary at infinity is a torus with modulus (α + iℓ)/2π. That torus is the finite object; the helix through it is infinite.

---

## 3. What is now FORMAL

1. **Flat tetrahelix.** Edges n → n+1, n+2, n+3 have length exactly 1 with cos θ = −2/3, r = 3√3/10, h = 1/√10. The born vertex is the face-mirror of the old one. e^(iθ) is not a root of unity, so the helix never closes. **[checked, exact]**
2. **The fold line is a hyperbolic boost.** After w = 1 − 2n/(Q−1), F(n) = n/(Q−n) is the boost with t = (Q−1)/(Q+1) and rapidity ln(Q)/2. For odd Q, t = m/(m+1), the void fraction (3/4 at Q = 7). The mirror is a half-turn on the same axis, and boost then mirror is a screw with multiplier −Q. **[checked, exact, symbolic Q]**
3. **One screw law in all curvatures.** The tetrahelix screw has characteristic polynomial x⁴ − T(x³ + x² + x) + 1 with T = 2c/(2c+1), so (1 + y1)(1 + y2) = −1 and T/(1−T) = 2c. **[checked numerically < 1e-9; PySR recovered c/(c + 0.5), loss 1.3e−15]** No symbolic proof was written; the law is pinned by 13 builds, three exact closures and the exact ideal case.
4. **The ideal hyperbolic tetrahelix.** Its screw has tr²/det = e^(iπ/3), cos α = (1 − √13)/4 and cosh ℓ = (1 + √13)/4. **[checked, exact]**
5. **135° is circular.** The twist is 135° exactly when the edge is a quarter turn of round space: the 16-cell ring, L(8,3), with g⁴ = −identity. **[checked]**
6. **Closures.** Round tetrahelices close only at p = 5, 8, 30 (p ≤ 2000), never at 9 or 1729. **[checked]**
7. **Lens spaces with a hyperbolic turn.** The angular order is p, the full map has infinite order, and q³ ≡ −1 is kept. **[checked]**

## 4. What stays a picture

- **Three families as r19 fast, r7 back, r13 forward.** The directions are real (D2), but the matching is mine **[reading]**, and the strand counts (1, 2, 3) do not match 7, 13, 19.
- **Shadow helix inside the tetrahelix.** The mod-4 shadow does not give a third strand (null). What does hold:
  - the "sum of two = twice the one between" phase rule, which is true of every helix;
  - each cell carries all four labels, like a base alphabet.
- **The fold line's 3/4 as a velocity.** The identity is exact **[checked]**; calling it "the torque" is **[reading]**.
- **√13 and |k| = 1.722.** Both are forced by the geometry; neither is a fold-axis or 1729 signal.
- **Finite substrate, infinite chart.** The angular shadow is finite and the screw is infinite **[checked]**. That this is his polarity is **[reading]**, and his own words in the brief hold both directions together.
- **P1 (the perceived-distance prediction).** It was not re-run here. This report concerns the turn, not the distance law, so whether hyperbolic turns change the P1 verdict is still open.

## 5. What a v6 doc could say (in tUrUq's terms)

"The turns are hyperbolic, and they live on a tetrahelix. Stack tetrahedra face to face: every new corner is the old corner mirrored through the shared face, so each cell is born from the one before. In flat space the stack turns 131.81 degrees per cell and never comes back to itself. Make the turns hyperbolic and each step becomes a screw, a turn plus a stretch. It still never closes. The turn drops toward 130.65 degrees and the stretch grows. One rule covers every case, round, flat or hyperbolic: (1 + y1)(1 + y2) = −1.

The fold line itself is already a hyperbolic turn. n/(Q − n) is a boost whose speed, for odd Q, is the fraction sitting at the edge of the void. For Q = 7 that speed is 3/4. Put the mirror on the same axis and you get a screw with multiplier minus Q.

135 degrees belongs to the round side. The tetrahelix turns exactly 135 degrees only when it lives on a round space with an 8-step ring, the 16-cell, which closes as L(8,3) and gives back each corner's opposite four steps later. On the hyperbolic side nothing closes. The finite ring survives only as the angle: the helix passes the same address every p steps, one turn further along, forever. That is the finite substrate read as an infinite chart.

The shadow helix is not a mod-4 sum of two tetrahelix strands; that test came out at chance. What the helix does give is that each cell holds all four labels, and that the sum of two neighbours on one strand is twice the corner between them on the other."
