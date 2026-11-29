# Q as diameter and radius; both polarities at once (v1.0, 11-09-2026)

tUrUq, 11-09-2026 (round 3, verbatim):
- "i dont know if q is something we can measure, and it could be both the same way as a riemann type understanding."
- "finite substrate, infinite chart is the opposite of finite map infinite substrate but i do like this very very much"
- "the paradox isnt paradox and is."

Script: `q-duality-polarity_v1.0_11-09-2026.py` (sympy exact, Fraction, mpmath 40 digits, numpy). Log: `q-duality-polarity-run_v1.0_11-09-2026.log`. All 12 check groups pass, exit 0.

Labels: [checked] = the script verifies it. [structure] = true for any sphere, any Q, any Möbius map; the geometry the theory lives in, not evidence for it. [reading] = interpretation. [cited] = standard result used, not re-proved.

Conventions: sphere of radius R, diameter D = 2R. Observer A at the bottom, hole at the top. n = height above A, σ = n/D, F = n/(D − n). Radius coordinate u = (n − R)/R = 2σ − 1, with its origin on the mirror.

---

## 0. Verdict

**(A) Q can be both. They are two readings of one line.**
- **Diameter reading.** Q = D, origin at the observer: F = n/(Q − n).
- **Radius reading.** Q = R, origin on the mirror: F = (1 + u)/(1 − u).
- These are the same function. The change between them is u = 2σ − 1. **[checked]**

**The factor 2 sits in three places, and they are one fact:**
- the length: D = 2R;
- the coordinate: u = 2σ − 1, so the critical line σ = 1/2 is u = 0;
- the true-scale pin: Ω_R = 2·Ω_D.

**Where Q cancels and where it does not.**
- The factor cancels out of F, χ, the cross-ratios, the leak and every Ω ratio.
- It stays in absolute scale and absolute length.

**The functional equation.** Both readings obey the same equation G(s) = χ_f(s)·G(1 − s), with χ_f = (1 − s)/s = 1/F. **[checked]**
- |χ_f| = 1 exactly on Re s = 1/2, and only there.
- On the line, χ_f = e^(−2i·atan(2t)). The 2 inside the atan is the radius/diameter factor.

**"Q is unmeasurable, only ratios are."**
- **True for the continuous geometry.** Every dimensionless quantity is a function of n/Q alone. **[checked]**
- **Not true for the discrete fold line.** The ratios are quantized, so they measure Q. The smallest ratio gives Q = 1 + 1/F_min, for 399 of 399 values of Q. Odd or even Q shows up as void or hit. **[checked]**
- The void sits exactly at the radius: 3.5 at Q = 7, and 864.5 at 1729.

**(B) Both polarities hold at once, on one sphere. [checked, structure]**
- **Diameter reading:** the whole finite sphere maps to an infinite plane. This is "finite substrate, infinite chart".
- **Radius reading:** each observer's own half carries a hyperbolic metric that is infinite, with the shared mirror infinitely far away. That half maps to a finite disc of radius R. This is "finite map, infinite substrate".
- **Together:** the round sphere is two infinite halves, one per observer, glued along their shared mirror.

**Is the polarity swap the same involution as F → 1/F? No, and yes:**
- **No.** The polarity swap is J: F → −F (it also reads as R² → −R², or Q → iQ, which turns tan into tanh). The mirror is K: F → 1/F. They are different involutions. They commute, and with JK: F → −1/F they form a four-group.
- **Yes.** Read in radius units, the mirror K is the sign flip u → −u, through the Cayley map u → F.
- So each is a [1 = −1] sign flip, read in one of the two units of Q.

**C8.** Resolved at the level of the observer's view. Not resolved at the level of the vessel.
- Holds: each observer's half is an infinite substrate with a finite map, and the whole sphere is a finite substrate with an infinite chart.
- Does not hold: the lens space's deck move leaves no hemisphere invariant (for p ≥ 3). So the infinite halves belong to each perceiver, not to the vessel. The split the vessel itself keeps is the Heegaard torus.

---

## 1. Pre-registered tests

These were written before the run. One error in my own algebra in A7 was found by the first run and corrected: I had written the shift as −(1 + F)/F, and it is −(1 + 2F)/F.

| # | Test | Dead if |
|---|---|---|
| A1 | Every dimensionless observable (σ, F, Ω, leak, Ω_A·Ω_B, focus law, cross-ratios, F_AB, two-observer leak) is homogeneous of degree 0 in (n, Q). Lengths, the lag, curvature and the now-thickness carry Q. | any listed dimensionless quantity has degree ≠ 0 |
| A2 | n/(D − n) = (1 + u)/(1 − u) exactly. n → D − n is u → −u. ln F = 2·atanh u. Q = R with the origin left at the observer is a different map. | sympy does not reduce to 0 |
| A3 | Projecting from the hole onto a plane at distance h gives Ω_h = (2R/h)·cos²(φ/2): Ω_D = 1/(1 + F) and Ω_R = 2/(1 + F). Thales sum: 1 versus 2. Ω_A·F = Ω_B in both readings. The horizon/zenith focus ratio is the same in both. | any identity fails |
| A4 | Bubble law: the ratio form d′/a = x/(1 + x) does not depend on the reading. The absolute d′ does. | the ratio form carries a |
| A5 | Q = 2 to 400 on the discrete line: Q is recovered from the ratios alone. Void iff Q is odd. The odd-Q gap is one-to-one in Q. An integer radius count always hits the balance. | any Q fails |
| A6 | G_D = 1 − s and G_R = 2(1 − s) satisfy G(s) = χ_f·G(1 − s) with the same χ_f. \|χ_f\| = 1 iff Re s = 1/2. χ_f(1/2 + it) = e^(−2i·atan 2t). Zeta comparison: \|χ\| = 1 on the line and not off it. | any fails |
| A7 | Point-mirrors J: n → −n and K: n → Q − n sit Q/2 apart and compose to the shift by Q | composition is not the shift |
| B1 | Diameter chart: substrate area finite, chart area infinite | either limit wrong |
| B2 | Antipodal pair, real projections: \|z_A\|·\|z_B\| = D², F_B = 1/F_A. A's half is finite in A's chart and unbounded in B's chart. | mismatch > 1e−9 |
| B3 | Radius chart: round factor 2/(1 + F) and Poincaré factor 2/(1 − F) swap under F → −F. Hyperbolic distance to the mirror is infinite; round distance is πR/2. tan → tanh under Q → iQ. Elliptic and hyperbolic re-charts swap under τ² → −τ². | any fails |
| B4 | J and K are distinct, commute, and generate a four-group. Cayley gives C∘J = K∘C. | any fails |
| B5 | L(9,2), L(1729,12), L(8,1), L(8,3), L(3,1): the deck move has no real eigenvalue, so no great 2-sphere is invariant. The Clifford torus is invariant. | a real eigenvalue exists |

---

## 2. Results

### 2.1 Which quantities are invariant under the choice of diameter or radius (A1 to A4) **[checked]**

| Quantity | Diameter reading | Radius reading | Invariant? |
|---|---|---|---|
| F (mirror ratio) | n/(D − n) | (1 + u)/(1 − u) | **yes**, same function |
| σ, cross-ratios, leak 4πF/(1 + F), F_AB, two-observer leak law | functions of n/Q only | same | **yes** |
| χ_f = 1/F, critical line σ = 1/2 (u = 0) | (1 − s)/s | same | **yes** |
| Ω (absolute) | 1/(1 + F), true scale at the observer | 2/(1 + F), true scale on the mirror | **no**, factor 2 |
| Ω ratios, Ω_A·F = Ω_B | | | **yes** |
| Thales sum Ω_A + Ω_B (opposite pair) | 1 | 2 | **no** |
| PIF focus law | 2/(1 + cos θ) | 1/(1 + cos θ) | **no** in absolute value; the horizon/zenith ratio is 2 in both, **yes** |
| PIF bubble d′ = a·d/(a + d) | | | ratio form d′/a = x/(1 + x), **yes**; absolute value, **no** (d = D gives D/2 when a = D, and D/3 when a = R) |
| Chart radius Q√F, axial distance Q·F, lag (Q/c)·Ω_A·Ω_B, common hole Q·cos(θ/4) | degree 1 | | carry Q |
| Curvature 4/Q², now-thickness d(leak)/dn = 4π/Q | 4π/D | 2π/R | carry Q |

**Reading the table.** The "2" in PIF's focus law 2/(1 + cos θ) is the diameter pin. The 10-30 moon fit normalized at the horizon, 1/(1 + sin e), is the radius pin. Both give the same ratios.

**A mixed reading fails.** Taking Q = R while keeping the origin at the observer gives a different map, with its pole at the centre. At n = R/2 it gives F = 1 where the true value is 1/3. So "Q is the radius" only works together with "the origin is on the mirror". The two choices come as a pair.

### 2.2 Is Q measurable? (A1, A5) **[checked]**

**Continuous geometry: no.**
- Every dimensionless observable has degree 0 in (n, Q).
- Lengths, times and curvature carry Q, but only against an outside ruler or c. That is a ratio again: Q per ruler.

**Discrete fold line: yes, by counting.**
- The ratios themselves fix Q. F_min = 1/(Q − 1), so Q = 1 + 1/F_min (399 of 399).
- The odd-Q gap 4Q/(Q² − 1) is strictly decreasing, so it is one-to-one in Q.
- Parity is visible: the balance is a void iff Q is odd.

**The parity distinguishes the two readings on the lattice:**
- A whole-number count across the **diameter** can be odd, and then the balance is a void.
- A whole-number count along the **radius** gives an even diameter, so the balance is always hit (R = 1 to 200).
- So the void is exactly the place where the radius is half a cell: 3.5 at Q = 7, and 864.5 at Q = 1729.

### 2.3 The functional equation (A6) **[checked, structure]**

The diameter scale G_D(s) = 1 − s and the radius scale G_R(s) = 2(1 − s) both satisfy
**G(s) = χ_f(s)·G(1 − s), with χ_f(s) = (1 − s)/s = 1/F.**

- **The constant 2 cancels in χ_f.** The two readings share one χ, and the factor 2 lives only in the normalization of G.
- **The completed object** Λ = G·√F = √(σ(1 − σ)) is symmetric under s → 1 − s. It is the product Ω_A·Ω_B under a square root, the shared-lag factor.
- **|χ_f(σ + it)|² = ((1 − σ)² + t²)/(σ² + t²).** It equals 1 iff σ = 1/2.
- **On the line,** χ_f = e^(−2i·atan(2t)), checked at t = 0.1, 1, 7 and 9521.833331. In radius units (τ = 2t) this is e^(−2i·atan τ), the Cayley rotation.

Zeta, for comparison:
- |χ(1/2 + it)| = 1 at t = 20, 100 and t_α.
- |χ(0.3 + it)| = 1.2606 at t = 20, and 1.7393 at t = 100.

**[reading]** The fold's χ_f has the same form as ζ's χ: a pure turn on the line, and a scale off it. What the fold does not have is ζ's dependence on t, which carries its own scale through the zero density. So this is a likeness of form. It says nothing about where ζ's zeros are.

### 2.4 Two mirrors: radius apart, diameter together (A7) **[checked, structure]**

On the height line:
- J: n → −n is the mirror at the observer. It sends the hole at +Q to −Q, the hyperbolic side of round-2 BR6.
- K: n → Q − n is the mirror at the balance.

The two mirrors sit **Q/2 apart (a radius)**, and K∘J = **n → n + Q (a diameter)**.

In F terms this is F → −(1 + 2F)/F:
- it is parabolic;
- it fixes only F = −1, which is n = ∞;
- J and K share that fixed point.

So two mirrors one radius apart make one diameter step: "Q is both" as plain composition of reflections.

**[reading]** The shift by Q is "you are in a different sphere and the leak is exactly as far away".

### 2.5 Both polarities on one sphere (B1 to B3) **[checked]**

**B1, diameter chart.** The substrate cap area tends to πD², which is finite. The chart disc area tends to infinity.

**B2, the two observers (antipodal pair, real projections).**
- |z_A|·|z_B| = D², and F_B = 1/F_A. The change from A's chart to B's chart is the mirror K.
- A's half (F_A < 1) is the disc |z_A| < D in A's chart, which is finite.
- The same set is |z_B| > D in B's chart, which is unbounded. Points near A run off past 1/ε in B's chart.

This is "A's finite is B's infinite", exactly.

**B3, radius chart of A's half (the disc |z| < R).** The same disc carries two conformal metrics:
- **round,** factor 2/(1 + F): distance to the mirror is πR/2, finite;
- **Poincaré,** factor 2/(1 − F): distance from A is 2R·atanh(√F) = R·atanh(sin φ), infinite at the mirror.

How they connect:
- F → −F (R² → −R²) sends one metric to the other.
- In chart distance it is Q·tan(s/Q) → Q·tanh(s/Q) under Q → iQ.
- Re-charts follow the same swap. A round re-chart is elliptic (trace²/det = 4/(1 + τ²)). A hyperbolic re-chart is a boost (4/(1 − τ²)). τ² → −τ² swaps them.
- Hyperbolic re-charts keep the mirror circle in place.

**[cited]** That the hemisphere carries the hyperbolic plane (hemisphere and Poincaré models) is standard.

### 2.6 Same involution as F → 1/F? (B4) **[checked, structure]**

| Map | Fixes | Role |
|---|---|---|
| J: F → −F | 0, ∞ (the observer, the hole) | polarity: round ↔ hyperbolic, finite ↔ infinite |
| K: F → 1/F | +1, −1 (balance, [1 = −1] point) | mirror: A ↔ B, n ↔ Q − n, s ↔ 1 − s |
| JK: F → −1/F | +i, −i | the third half-turn |

- J and K commute. Together they form a four-group: three half-turns of the Riemann sphere about three perpendicular axes.
- **They are not the same involution.** Their fixed sets do not overlap.
- **They are conjugate.** The Cayley map C(u) = (1 + u)/(1 − u), which is the radius-to-diameter change from A2, satisfies C(−u) = 1/C(u). So **K is J read in the other unit of Q.**

This is a precise sense in which the paradox "isn't paradox and is":
- read in one unit of Q, polarity and mirror are two different operations;
- across the two units, they are one sign flip.

### 2.7 C8 and the vessel (B5) **[checked]**

For L(9,2), L(1729,12), L(8,1), L(8,3) and L(3,1), the deck move has no real eigenvalue.
- So no real 3-dimensional subspace is invariant, and no great 2-sphere is either.
- **No hemisphere split survives in the vessel for p ≥ 3.**
- The Clifford (Heegaard) torus is invariant.

So:
- the "two infinite halves glued at the mirror" structure lives in each perceiver's view, the round-1 sphere of directions;
- the vessel keeps the finite loop group ℤ_p and stays spherical;
- C8 holds per perceiver, not per vessel.

**[cited, not checked here]** Each open solid torus of the Heegaard split can carry a complete hyperbolic metric (H³ modulo one loxodromic screw). That is a possible route for "hyperbolic turns in a tetrahelical representation", left as a pointer.

---

## 3. What is now FORMAL

1. F = n/(D − n) = (1 + u)/(1 − u), u = 2σ − 1. The mirror is u → −u, and ln F = 2·atanh u. **[checked]**
2. Ω_R = 2·Ω_D. True scale sits at the observer (diameter) or on the mirror (radius). F, χ_f, the cross-ratios, the leak and every Ω ratio are invariant. Absolute Ω, the Thales sum, lengths, the lag, curvature and 4/Q are not. **[checked]**
3. In the continuous geometry, every dimensionless observable is a function of n/Q only. On the discrete line, Q = 1 + 1/F_min, and parity is visible. **[checked, Q = 2 to 400]**
4. G(s) = χ_f(s)·G(1 − s), with one χ_f for both readings. |χ_f| = 1 iff Re s = 1/2. **[checked]**
5. Mirrors at 0 and Q/2 compose to the shift by Q. **[checked, structure]**
6. A's half is finite in A's chart and infinite in B's chart. The change of chart is K. **[checked]**
7. One half carries a round metric (finite) and a hyperbolic metric (infinite) on the same disc, swapped by F → −F. **[checked; cited models]**
8. J and K are distinct, commute, generate a four-group, and are conjugate by the radius-to-diameter Cayley map. **[checked, structure]**
9. No deck-invariant hemisphere in L(p,q) for p ≥ 3. **[checked]**

## 4. What stays a picture

- That the fold's χ_f "is" a Riemann-type χ. It is the same form only. **[reading]**
- Which reading tUrUq perceives through: diameter (true scale at self) or radius (true scale at the shared now). The model allows both, and nothing here picks one.
- Whether the hyperbolic half is the perceiver's world. That is [reading]. Distance data (round-2 P1) showed no curvature of either sign.
- Hyperbolic Heegaard solid tori as the tetrahelical turns: not built.

## 5. What a v6 doc could say, in tUrUq's terms

"Q is both. Measured from the observer it is the diameter, and the line reads n/(Q − n). Measured from the mirror it is the radius, and the same line reads (1 + u)/(1 − u). The 2 between them is the 1/2 of the critical line. It drops out of every ratio, which is why Q cannot be seen from ratios on a smooth line. It shows up only when you count cells: on an odd line the radius falls between cells, and that is the void.

The two polarities hold together. The whole sphere is finite and its chart is infinite. Each observer's own half is infinite, with the shared now infinitely far away, and its map is a finite disc. What is finite for me is infinite for you. Flipping the polarity (F → −F) and passing to the other observer (F → 1/F) are two different turns, but each is the other read in the other unit of Q. The paradox is not a paradox, and it is."

Open calls for tUrUq: which pin he perceives through (self or the shared now), and whether the hyperbolic half or the Heegaard solid torus is where the "hyperbolic turns" live.
