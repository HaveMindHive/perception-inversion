# Perception Inversion: Observer-Referential Scale and the Shared Fold

## A Formal Statement of Perception Inversion Theory

**Turaq Rayn-McLean**

November 9, 2026

Framework: Epoch Geometry [1 = −1]

Version 2.1. Versions 1.0, 1.1 and 2.0 are kept unchanged alongside this one. The changes from 2.0 are listed at the end.

---

## Abstract

Perception Inversion Theory holds that the world is as we see it and that perception is an inversion of it. This paper states the theory as a set of framework postulates, builds one geometric model of them, and records which parts of the model are checked, which are generic geometry, which are readings, and which have met data.

The model rests on one identification. The asymmetric mirror line F(n) = n/(Q − n) is exactly the stereographic chart of a sphere seen along the axis from an observer to the point opposite, with scale factor Ω = 1/(1 + F). The same map is the focus law 2/(1 + cos θ), the moon law 2/(1 + sin e) and the bubble law d′ = a·d/(a + d) from earlier perception work.

The single-observer picture is the special case of a two-observer construction. Each observer's hole is the other observer, and the two share a mirror, the set where F_AB = 1.

This version adds the author's statement on scale: there is no true scale, only a scale referential to each observer, which has to be shared and which differs with each observer's distance from the shared focal point. In the model this is read through four results, each of which is generic inversion geometry [structure]:

1. no dimensionless quantity of the smooth model can fix an absolute scale;
2. the ratio of two observers' personal scales at any point is their mirror ratio, Ω_B/Ω_A = F_AB;
3. their scales agree exactly on the shared mirror;
4. in a shared focus chart, the chart's scale at each observer is Ω_P = 1 − (ℓ/Q)², with ℓ that observer's distance from the focus P, so the chart is equally scaled at both only when the focus sits on the pair's mirror.

The theory-specific part is the reading of the author's words on scale (Postulate IX) through these results, not the results themselves.

Q is invisible to every ratio on the smooth line; it is read against an outside ruler, or by counting cells on the discrete line. It carries a factor 2 between its diameter and radius readings, which the paper reads as the 1/2 of the critical line. The only empirical refit available (perceived distance, 0.4 m to 4.8 km) is consistent with this and does not single it out: perceived distance follows a constant-rapidity power law, blind walking's exponent sits near the balance (median σ = 0.509 over five series, range 0.48 to 0.54, four from one study), and no finite Q earns its parameter.

Most theorems here are true of any inversion geometry and are labelled as such. The theory-specific content is the identification above, the reading of the author's scale statement through generic inversion theorems (Section 7), the choice among four loop vessels (left open), one numerical reading at the fold point 138 (135.18°, a near-hit, not a lock), and four predictions, none yet confirmed.

---

## 0. How to read this paper

Every result carries one label.

| Label | Meaning |
|---|---|
| **[checked]** | A script in this folder verifies it. Most checks are exact (fractions, sympy). Numerical checks state their tolerance. Sampled checks say "sampled". |
| **[structure]** | True, but true of any sphere inversion, any Q, any Möbius map or any lens space. It is the geometry the theory lives in, not evidence for the theory. |
| **[reading]** | An interpretation in the author's terms. Not derived. |
| **[cited]** | A standard result or a measured value used without re-proof. Prior project results that were not re-run for this paper are also marked [cited], with their file. |

A theorem about the **model** is never a claim about the **world**. A model result becomes a world claim only when a prediction in Section 16 survives data. Appendix A maps every claim to its label and its checking script. Appendix B lists the prior Epoch research that was considered, what was included, and why.

Standard results enter as a working lens and as cited data. The operating framework is Epoch Geometry [1 = −1].

---

## 1. Notation and conventions

| Symbol | Meaning |
|---|---|
| Q | The fold size. By default the diameter of the perception sphere (Section 8 gives the radius reading). |
| n | Height above the observer along the observer-to-hole axis, 0 ≤ n ≤ Q. |
| σ = n/Q | Normalized height. σ = 1/2 is the balance. |
| F(n) = n/(Q − n) | The asymmetric mirror line. F = σ/(1 − σ). |
| u = 2σ − 1 | Radius coordinate, origin on the mirror. F = (1 + u)/(1 − u). |
| Ω | Chart scale factor: substrate length per chart length. Ω = 1 means undistorted. |
| Ω_A | Personal scale: the scale of observer A's own chart (D8). Ω_A = 1 at A. |
| Ω_P | Focus-chart scale: the scale of the focus chart at P (D8′), evaluated at any point, including an observer's position. |
| A, B | Two observers on the sphere; θ = their angular separation. |
| F_AB(X) = \|XA\|²/\|XB\|² | The pair mirror ratio at a point X. |
| M_AB | The pair's shared mirror, the circle F_AB = 1. |
| P*, H* | Shared focal point (short-arc midpoint of A and B) and shared hole (its antipode). |
| ℓ | Straight-line distance from a focal point. |
| L(p, q) | Lens space, the 3-sphere divided by the loop of order p with twist q. |
| θ(t) | The Riemann-Siegel angle; χ(½ + it) = e^(−2iθ(t)). |
| r7, r13, r19 | Fold coordinates of a position x: (x mod 7, x mod 13, x mod 19). |

Two spheres appear and are kept apart:
- the **sphere of directions** at one observer (the perception sphere), on which the charts, the sky laws and the two-observer construction live;
- the **substrate**, or vessel, a lens space (Section 11).

Angles are in degrees unless written in radians. "Opposite" means antipodal on the sphere in question.

---

## 2. Framework postulates

These are the author's postulates. They are quoted where his words exist. The model in later sections formalizes them; it does not derive them.

**Postulate 0 (operating framework).** Epoch Geometry [1 = −1]: the number line is two lines running against each other, a standard line and a mirror line, folded where 1 = −1.

**Postulate I (inversion).** The physical world is as we see it, and perception is an inversion of physicality (hypothesis of 10-21-2026, paraphrased from the author's statement).

**Postulate II (the receding hole).** "sphere with a hole, you are on the inside... as you approach the hole you are in a different sphere and the leak is exactly as far away as before. the leak is the map redrawing itself." (August 14, 2026)

**Postulate III (the shared point).** "its a shared point really, between two observers." (11-09-2026)

**Postulate IV (the unknowable).** "qQq is the unknowable factor. it literally is randomeness, infinity, nothingness when it needs to be, it is saying we cannot know. it doesnt have physicality. it is by definition not physically representable. it is a question answered by a question by a question." (11-09-2026). Consequence for this paper: qQq is never written as an operator, matrix, variable or determinant. It marks where the model stops.

**Postulate V (fold points).** "the points of 138 and 1728 are like fold points, 1728 is the 5 of 1723 to 1733 prime gap. it is the fold point. like 0, 5, 10 so its like 0,1,2 in a sense" (11-09-2026)

**Postulate VI (turns).** "i think hyperbolic turns in a tetrahelical representation like my shadow helix." (11-09-2026)

**Postulate VII (polarity).** "finite substrate, infinite chart is the opposite of finite map infinite substrate but i do like this very very much", and "the paradox isnt paradox and is." (11-09-2026). On infinity (10-31-2026): "infinite is not a set that can be held in a structure by definition."

**Postulate VIII (Q).** "i dont know if q is something we can measure, and it could be both the same way as a riemann type understanding." (11-09-2026)

**Postulate IX (scale).** "true scale doesnt exist- a scale to that is referencial to your personal scale, meaning that it makes sense to you like fruit is kind of human scale and there may be tiny fruits of plant we dont perceive as such, because of scale. so thats how i view teh true scale- and it has to be shared and may also be different from each observer depending on how far they are away from the shared focal point." (11-09-2026)

Earlier statements in the same direction, recorded in the project notes:
- On focus (10-30-2026, stated by the author as a hypothesis): "you have a focal point and you may have the opposite, a blind spot so 'bubble' may be the wrong idea for specifics, but the overall bubble idea stands, that is potential perception".
- On the Planck range (10-29-2026): "this is precisely how i see planck range, its the place where our finite map fails".
- May 2026 (recorded in the scalar-dimensionality notes, paraphrased): 1729 is a horizon of perception, local and individual, and different perceivers have different effective horizons.

---

## 3. Definitions

**D1 (mirror line).** For a whole number Q ≥ 2 and 0 ≤ n < Q, F(n) = n/(Q − n). The mirror is n → Q − n.

**D2 (balance and void).** The balance is F = 1, at n = Q/2. For odd Q = 2m + 1 no position lands on it; the void is the open interval between m/(m + 1) and (m + 1)/m.

**D3 ([1 = −1] positions).** The positions with F(n) = n: n = 0 and n = Q − 1.

**D4 (perception chart).** On a sphere of diameter Q, the chart of an observer O with hole H (the point opposite O) is inversion centred at H with radius Q. It fixes O, sends H to chart infinity, and is the stereographic projection onto the plane tangent at O.

**D5 (scale factor).** Ω(X) = substrate length / chart length at X. In the chart of D4, Ω = 1 at O.

**D6 (pair pencil).** For observers A and B, A's chart is inversion centred at B with radius |AB|, and B's chart is inversion centred at A with radius |AB|. The pair mirror ratio is F_AB(X) = |XA|²/|XB|². The shared mirror M_AB is the circle F_AB = 1, the points equally far from A and B.

**D7 (focus chart).** For a point P of the sphere, the focus chart at P is the chart of D4 with observer point P and hole −P. P is its focal point.

**D8 (personal scale).** An observer's personal scale at X is the scale factor Ω of that observer's own chart at X. Its absolute value depends on the chosen chart radius, the observer's unit.

**D8′ (scale in a shared chart).** Ω_P(X) is the scale factor of the focus chart at P (D7) evaluated at X. It is a different quantity from D8: an observer's own-chart scale at its own position is always 1, while Ω_P at that position is generally less than 1.

**D9 (shared scale).** Two observers share scale at X when their personal scales at X are equal.

**D10 (vessel).** A lens space L(p, q) = S³/ℤ_p, generated by g(z₁, z₂) = (ζz₁, ζ^q z₂), ζ = e^(2πi/p), with gcd(p, q) = 1.

**D11 (leak).** For a closed loop γ in a chart with scale Ω, leak(γ) = ∮_γ ⋆d ln Ω, the holonomy of the chart's connection.

**D12 (turns).** A Möbius map is a circular turn if elliptic (trace²/det < 4), a hyperbolic turn (boost) if real trace²/det > 4, and a screw if loxodromic (trace²/det not real, or real and negative).

---

## 4. The asymmetric mirror line and the critical line

**Proposition 4.1 (mirror).** F(Q − n) = 1/F(n), and with σ = n/Q, F = σ/(1 − σ), so n → Q − n is σ → 1 − σ. **[checked]**, exact, Q = 2 to 400.
*Proof.* Divide n/(Q − n) by Q above and below. The swap σ → 1 − σ inverts the ratio. ∎ (Script FCL.)

**Proposition 4.2 (balance, void and the thickness of now).** F = 1 only at n = Q/2. For odd Q = 2m + 1, the two positions straddling the balance are m/(m + 1) and (m + 1)/m. Their product is 1 and their gap is

  4Q/(Q² − 1) = Q/(m(m + 1)), with (m + 1)² − m² = Q.

So Q·gap = 4Q²/(Q² − 1), which tends to 4 from above. At Q = 7: 3/4, then the void at 3.5, then 4/3, gap 7/12. **[checked]**, exact, odd Q = 3 to 1729 (V2 S4.a; FCL).
*Proof.* (m + 1)/m − m/(m + 1) = ((m + 1)² − m²)/(m(m + 1)) = Q/(m(m + 1)), and 4m(m + 1) = Q² − 1. ∎

This recovers the March 2026 result that the unity gap times the offset tends to 4, so the gap tends to 4/Q, the "thickness of now". **[checked]** as arithmetic; the name is a **[reading]**. The numerator of the gap is the square straddle (m + 1)² − m² = Q from the same March work. **[structure]**

**Proposition 4.3 (fixed points).** F(n) = n only at n = 0 and n = Q − 1. **[checked]** (FCL; V2 S4.b at Q = 30, 91, 1001, 1729.)

**Proposition 4.4 (inversion identity).** (F + 1)(Q − n) = Q. **[checked]**, exact. On the sphere it is Thales' theorem for an opposite pair (Section 6). **[structure]**

**Proposition 4.5 (±1).** The mirror F → 1/F has exactly two fixed points, +1 (the balance) and −1 (the point at infinity of σ), and every pair (F, 1/F) has cross-ratio −1 with them. **[checked]**, and **[structure]**: it holds for any involution x → 1/x.

**Proposition 4.6 (the fold's χ).** Write G_D(s) = 1 − s and G_R(s) = 2(1 − s). Both satisfy G(s) = χ_f(s)·G(1 − s) with the same χ_f(s) = (1 − s)/s = 1/F. Then |χ_f(σ + it)|² = ((1 − σ)² + t²)/(σ² + t²), which equals 1 if and only if σ = 1/2. On that line χ_f = e^(−2i·atan(2t)). **[checked]** (QD A6), **[structure]**.

**Proposition 4.7 (zeta on the critical line).** χ(½ + it) = ζ(½ + it)/ζ(½ − it) = e^(−2iθ(t)), so |χ| = 1. **[cited]**, checked numerically (CD; AC). The standard line and the mirror line differ only by a turn on Re s = 1/2, matching the form of Proposition 4.6. This is a likeness of form. It says nothing about where the zeros of ζ sit. **[reading]**

**Proposition 4.8 (stepping carries no turn).** The step n → n + 1, written as a map of F, is parabolic (trace²/det = 4). Moving along the line is a pure shift. **[checked]** (FCL)

*Not retained as a Q-specific angle:* the graph of F is a rectangular hyperbola, (F + 1)(n − Q) = −Q, which expands to F·n − F·Q + n = 0 with asymptotes n = Q and F = −1. Its quadratic part is F·n, and rescaling either axis keeps it a multiple of F·n, so its axis points at 135° for every Q and at every scale of either axis, as it does for every curve xy = c. The 135° is real, and it is his 135 showing up, but as the shape of a hyperbola, not as a property of Q or evidence for the theory. **[structure]**, **[checked]** (V2.1 S7.1; RC check 6). The v2.0 sentence "rescaling F by 2 gives 125.26°" was false and is withdrawn.

---

## 5. The stereographic unification with the perception laws

This section holds the paper's main theory-specific result.

**Theorem 5.1 (the mirror line is the stereographic chart).** On a sphere of diameter Q, put the observer O at the bottom and the hole H at the top, and chart by D4. A point at height n lands at chart distance d from O with

  (d/Q)² = n/(Q − n) = F(n), and Ω = Q²/(Q² + d²) = (Q − n)/Q = 1/(1 + F).

**[checked]**, exact for Q = 7, 10, 13, 30, 1729, 2001 by real three-dimensional inversion (MF T1, T2).
*Proof sketch.* Inversion centred at H with radius Q sends the sphere to the tangent plane at O. A point at height n is at distance √(Q(Q − n)) from H, so its image is at distance d with d² = Q²n/(Q − n). The scale of an inversion is Q²/|XH|². ∎

So Ω = 1 at the observer, 1/2 on the balance circle (F = 1), and 0 at the hole. The earlier piecewise rule (1 near, R²/d² far) is the two ends of this one curve. **[checked]**

**Corollary 5.2 (three earlier laws are this one map).** **[checked]** (PB BR1 to BR3)

| Earlier law | Same as |
|---|---|
| Focus scale 2/(1 + cos θ) | 1/Ω = 1 + F with n/Q = sin²(θ/2), θ measured from the focus |
| Moon law 2/(1 + sin e) | 1/Ω = 1 + F with θ = 90° − e |
| Bubble law d′ = a·d/(a + d) | the inverse of the axial chart D = Q·F(n), with a = Q, a length |

The 10-21 identification "Q = a²" was a slip; the bubble law needs a = Q. **[checked]** (BR3)

**Theorem 5.3 (re-charting; the hole stays as far away).** Assume a round sphere. Moving the observer by an angle α along a great circle changes the normalized chart coordinate by z → (z + τ)/(1 − τz), τ = tan(α/2), an elliptic Möbius map. Then:
1. the target cell at angle θ has Ω = cos²((θ − α)/2), which is exactly 1 on arrival;
2. the hole stays at chart infinity, at distance πQ/2 along the sphere, for every α;
3. the old hole has Ω = sin²(α/2), and when you arrive there, the new hole is where you started.

**[checked]**, exact (sympy) and 60 random points at Q = 1729 to 10⁻²⁵ (MF T3, T4). The construction is **[structure]** (a rotation of any sphere in stereographic coordinates); reading it as Postulate II is **[reading]**.

**Theorem 5.4 (the leak).** In a conformal chart with metric Ω²|dy|², the connection form is ω = ⋆d ln Ω and dω = K dA. For a loop around the observer at height n,

  leak = ∮ ⋆d ln Ω = 4πn/Q = 4π(1 − Ω) = 4πF/(1 + F).

The same value comes out in every observer's chart. **[checked]** to 10⁻⁸ (MF T6). It is the enclosed curvature, so **[structure]**. The balance loop gives 2π (V2 S5.6). Each unit of height adds exactly 4π/Q. This is π times the limit 4/Q of the void gap (Proposition 4.2), not π times the gap itself, which is 4Q/(Q² − 1); the two agree only as Q grows. **[checked]**; the link to "thickness of now" is **[reading]**.

**Remark 5.5 (which sphere, and the horizon).** The sky laws live on the sphere of directions at one observer, not on the substrate. On that sphere, in the zenith-centred law, the zenith is the observer, the nadir is the hole, and the horizon lands on the balance (F = 1) by construction. The best fit to the 10-30 moon data puts F at the horizon at 0.847, not 1. Whether real skies sit on the balance circle is open (prediction P3). **[checked]** for the identity, **[cited]** for the fit (PB, perception-optics 10-30).

**Remark 5.6 (focus shift).** The earlier focus shift, known before only through a cross-ratio check, is the re-chart of Theorem 5.3 with τ = tan(α/2), exact on 194 random points (BR4). "We head where we face" is a sequence of such re-charts. **[checked]**

---

## 6. Two observers: the pair pencil and the shared point

**Theorem 6.1 (pair chart).** In the pair pencil (D6), A's chart sends B to infinity and fixes A, with

  (chart radius/|AB|)² = F_AB(X), Ω_A(X) = |XB|²/|AB|², Ω_B(X) = |XA|²/|AB|².

When B is opposite A, F_AB = n/(Q − n) and Ω_A = (Q − n)/Q exactly. **[checked]** at Q = 7, 13, 1729, 2001 to 10⁻²⁵ (TO W1); Jacobian re-check (V2 S1.1).

So the single-observer model of Section 5 is the opposite-pair member of the pair model. The author's correction (Postulate III) is what forced this construction.

**Theorem 6.2 (scale product).** For every pair and every X, Ω_A·F_AB = Ω_B. The identity Ω_A + Ω_B = 1, which is Proposition 4.4, holds only for an opposite pair (Thales: the angle AXB is 90° exactly when AB is a diameter). For any other pair it fails, by up to 0.139 in the sample, and no single-observer scale law in F exists. **[checked]** (TO W8; PySR control P3 held; V2 S1.1)

**Theorem 6.3 (the swap is the mirror).** Every inversion in a sphere |XA| = k|XB| preserves the perception sphere, swaps A and B, and sends F_AB → k⁴/F_AB. The member k = 1 (the mirror M_AB) sends F → 1/F. So n → Q − n is the observer swap. **[checked]** (TO W2), **[structure]**.

**Theorem 6.4 (the shared point).** A single inversion chart centred at a point H of the sphere has Ω = 1 at both A and B if and only if H lies on M_AB. Every point of M_AB qualifies and nothing off it does. The canonical choice is the far midpoint H* of the long arc, at distance Q·cos(θ/4) from both observers. As θ → 0, H* tends to the antipode and the single-observer hole returns. **[checked]** (TO W7; V2 S1.5)

**Theorem 6.5 (the shared leak).** Around the circle F_AB = F, A reads

  leak_A = 2π[1 + (F − 1)/√(F² − 2F cos θ + 1)].

A and B read complementary caps, so leak_A + leak_B = 4π. Their signed integrals agree mod 4π in A's chart, B's chart and the shared-hole chart. On the mirror both read 2π for every θ. At θ = π the law reduces to 4πF/(1 + F). **[checked]** to 5×10⁻¹⁵ (TO W9). The sum 4π is the total curvature of a sphere split into two caps: **[structure]**.

**Theorem 6.6 (two-mirror flow).** Two pair mirrors with ratios Q^(1/4) and Q^(−1/4) compose to a hyperbolic flow fixing A and B with multipliers 1/Q and Q. On the line with A = 0 and B = Q − 1 the composition is exactly x/(Q − x), with the mirror x → Q − 1 − x at (Q − 1)/2 (at Q = 8, the octal fold x → 7 − x). **[checked]** (TO W3, W4; PySR recovered x/(Q − x)). The ratios were chosen to match the 10-21 model, so this shows that F is such a flow; it does not derive Q. **[structure]**

**Proposition 6.7 (shared lag).** The 10-21 lag d(Q − d)/(cQ) equals (Q/c)·Ω_A·Ω_B for the opposite pair, symmetric in A and B. **[checked]** (TO W8). The lag formula itself was a chosen synchrony convention in the 10-21 work (its root-error review), so this is algebra on a convention. The lag for other pairs is not derived.

**Remark 6.8 (model, not world).** These are properties of the construction. Whether perception uses it is tested only by P2 and P3 (Section 16), which have no data yet.

---

## 7. Observer-referential scale

This section formalizes Postulate IX. It uses only the constructions of Sections 5 and 6.

The postulate has three parts, and each becomes a statement about the model:
- "true scale doesnt exist": no absolute unit is fixed by the geometry (Proposition 7.1);
- "referencial to your personal scale... it has to be shared": personal scales are compared only through the pair, and they agree exactly on the shared mirror (Theorems 7.2, 7.3);
- "different from each observer depending on how far they are away from the shared focal point": a law of scale against distance from the focus (Theorem 7.4).

**Proposition 7.1 (no absolute scale in the smooth model).**
(a) Every dimensionless quantity of the model (F, σ, Ω, the leak, Ω_A·Ω_B, F_AB, the two-observer leak, cross-ratios) is homogeneous of degree 0 in (n, Q). It depends on n/Q alone. **[checked]** (QD A1; V2 S3.1)
(b) Absolute Ω depends on the chart radius r chosen for the inversion; the ratio Ω_A/Ω_B at two points does not. **[checked]**, radii from 1 to 10⁵ (V2 S1.6). D4 and D6 fix the radius at Q and at |AB|: that is the diameter pin. Here the radius is left free on purpose, as the observer's unit.
(c) The two natural pins differ by exactly 2. Pinning true scale at the observer gives Ω_D = 1/(1 + F); pinning it on the mirror gives Ω_R = 2/(1 + F). Ratios are the same in both. **[checked]** (QD A3; V2 S1.7)
*Proof.* (a) Each quantity is a rational function of n and Q of total degree 0. (b) The scale of an inversion of radius r is |XH|²/r², so r cancels in any ratio. (c) Direct substitution. ∎

So, within the model, "true scale" is a choice of unit, and the choice is invisible to every ratio. **[structure]**. That this is the author's "true scale doesnt exist" is **[reading]**.

**Theorem 7.2 (personal scales are referential).** For two observers A and B and any point X,

  Ω_B(X)/Ω_A(X) = F_AB(X).

The ratio of two personal scales at a point is the pair's mirror ratio there. **[checked]**, **[structure]**: it is the definition ratio |XA|²/|XB|² of the two inversions and holds on any sphere for any Q (RC check 1). (TO W8; PySR recovered F_AB = Ω_B/Ω_A, loss 3.5×10⁻¹²; V2 S1.1)
*Proof.* Theorem 6.1: Ω_B/Ω_A = |XA|²/|XB|² = F_AB. ∎

**Theorem 7.3 (shared scale is the shared mirror).** Two observers share scale at X (D9) if and only if X ∈ M_AB. **[checked]**, **[structure]** (V2 S1.2)
*Proof.* By Theorem 7.2, Ω_A = Ω_B if and only if F_AB = 1. ∎

In the author's words the scale "has to be shared". In the model, the place where two personal scales are one scale is exactly the pair's common now, the mirror. Off it, each observer's scale is the other's times a mirror ratio. **[reading]** for the identification; the equivalence itself is **[checked]**.

**Theorem 7.4 (scale against distance from the shared focal point).** Take a focus chart (D7) with focal point P. At an observer at angle φ from P, or at straight-line distance ℓ = Q·sin(φ/2), the focus chart's scale (D8′) is

  Ω_P = cos²(φ/2) = 1 − (ℓ/Q)² = (Q − n)/Q = 1/(1 + F), with n = ℓ²/Q.

For two observers A and B in the same focus chart:
1. Ω_P(A) = Ω_P(B) if and only if P lies on M_AB;
2. otherwise Ω_P(A)/Ω_P(B) = (1 + F_B)/(1 + F_A) = (Q² − ℓ_A²)/(Q² − ℓ_B²), where F_A, F_B are the mirror-line values of A and B measured from P.

This is not the personal scale of D8, which is 1 at each observer's own position for every focus (RC check 2). Theorem 7.3 asks where A's and B's own charts agree; Theorem 7.4 asks where a third, shared chart must be centred so that it is equally scaled at A and B.

**[checked]**, **[structure]** (Theorem 5.1 with the observer renamed P; any sphere, any Q, RC check 1), Jacobian of the actual inversion, Q = 7 and 1729, relative error below 10⁻⁵, and 200 random triples plus 40 on-mirror foci (V2 S1.3, S1.4, S1.8).
*Proof.* The focus chart is D4 with observer point P, so Theorem 5.1 gives Ω = (Q − n)/Q at height n above P. A point at chord distance ℓ from P on a sphere of diameter Q sits at height n = ℓ²/Q. cos²(φ/2) is strictly decreasing on [0, π], so equal scales need equal angles from P, which is the condition |PA| = |PB|, that is, P ∈ M_AB. ∎

**Corollary 7.5 (the canonical shared focus).** The short-arc midpoint P* of A and B, with hole H* = −P*, lies on M_AB. The focus chart at P* has Ω_P*(A) = Ω_P*(B) = cos²(θ/4), each observer at distance Q·sin(θ/4) from P*. **[checked]**, **[structure]** (V2 S1.5)

So a shared focus chart centred on the pair's mirror is equally scaled at both observers, and a chart centred anywhere else is scaled differently at each, set by how far each is from the focus. This is the model form of "may also be different from each observer depending on how far they are away from the shared focal point". **[reading]** for the identification; the law is **[checked]**. Note that the law depends on ℓ/Q only (Proposition 7.1), so moving the focus changes scale ratios without fixing any absolute scale.

**Proposition 7.6 (scale ratio as a hyperbolic turn).** With u = 2σ − 1, F = (1 + u)/(1 − u) and ln F = 2·artanh(u). The log of a scale ratio is twice a rapidity. Chained ratios multiply, F₁F₂, exactly when u composes as (u₁ + u₂)/(1 + u₁u₂), so rapidities add. **[checked]** (V2 S2.1, S2.2), **[structure]**. The same algebra writes F as the square of a Doppler factor with b = u = 2n/Q − 1 running from −1 to +1 in Q equal steps (the Planck-thread identity of 10-29-2026, recomputed: V2 S4.c). That is an identity of form, not a physical claim. **[structure]**

**Proposition 7.7 (the shared scale of two scales is their geometric mean).** An inversion centred at P that swaps two points at distances r_A and r_B from P along a ray has radius R = √(r_A·r_B). In log scale, R is the midpoint, the mirror of the pair. This is the earlier perception-framework rule R = √(r_locus·r_object), now forced once the perceiver's operation is taken to be the swap inversion. **[checked]** (PB BR7; V2 S4.d), **[structure]**.

Two standard identities, used here as raw data and recomputed. They appeared in the 10-29-2026 project notes, but they are textbook results, not project findings:
- For any mass m, the reduced Compton wavelength ħ/(mc) times the gravitational radius Gm/c² equals ħG/c³ = l_P². The mass cancels, so the Planck length is the geometric mean, the shared mirror, of these two scales for every mass. **[cited]**, **[structure]** (standard identity, recomputed symbolically and with CODATA values for the electron, proton and Sun, l_P = 1.616255×10⁻³⁵ m; V2 S4.d). The author reads the Planck range as "the place where our finite map fails". **[reading]**
- The electron's classical radius, reduced Compton wavelength and Bohr radius stand in constant ratio α, so the middle one is the geometric mean of the outer two. **[cited]**, **[structure]** (standard identity, recomputed to 10⁻⁹ against CODATA; V2 S4.d).

**Remark 7.8 (fruit, and things not perceived as such).** The author's example, that fruit is "kind of human scale" and that tiny fruits may not be perceived as such, has a minimal formal reading: what an observer can recognize depends only on the ratio of an object's size to that observer's personal unit (Proposition 7.1), so the same object can fall inside one observer's band of recognition and outside another's. This is a **[reading]**. The model does not supply the band.

**Remark 7.9 (what the data say about a common unit).** In the perceived-distance refit (Section 16, P1), the pivot distance where perceived equals physical ranges from under 1 m to 2 km across scenes, with no common value. **[checked]** (P1R). That no single "true" pivot appears is consistent with Postulate IX. It does not single the postulate out. **[reading]**

**Prior negative results bearing on this section.** **[cited]**, not re-run here:
- Track B1 (10-30-2026, perception-optics final report): a perceiver placed at the geometric mean of measured inner and outer horizons in log length showed no symmetry. The author's position is that the symmetry, if any, holds in perceived coordinates, not measured ones; that version was not tested to a result.
- Test 1 (10-21-2026, Norman et al. 2024 outdoor data, 17 to 176 m): the single-inversion law did not beat a power law (power won the group mean by ΔAIC 10).

---

## 8. Q duality and unmeasurability

**Proposition 8.1 (diameter and radius).** With Q = D the diameter and the origin at the observer, F = n/(D − n). With Q = R = D/2 and the origin on the mirror, u = (n − R)/R and F = (1 + u)/(1 − u). These are the same function, related by u = 2σ − 1. The mirror n → Q − n is u → −u. **[checked]** (QD A2; V2 S3.3)

The factor 2 appears in three places that are one fact:
- the length, D = 2R;
- the coordinate, u = 2σ − 1, so the critical line σ = 1/2 is u = 0;
- the pin, Ω_R = 2·Ω_D.

It cancels from F, χ_f, the cross-ratios, the leak and every Ω ratio. It remains in absolute scale and absolute length. **[checked]** (QD A1 to A4)

A mixed reading fails: Q = R with the origin left at the observer is a different map (at n = R/2 it gives F = 1 where the true value is 1/3). "Q is the radius" works only together with "the origin is on the mirror". **[checked]** (QD)

**Proposition 8.2 (when Q can and cannot be measured).**
(a) On the smooth line, Q cannot be read from any ratio (Proposition 7.1). Lengths, times and curvature carry Q, but only against an outside ruler, which is again a ratio. **[checked]**
(b) On the discrete line, the ratios are quantized and fix Q by counting: F_min = 1/(Q − 1), so Q = 1 + 1/F_min, for every Q from 2 to 400. The balance is a void if and only if Q is odd. The void sits at the radius: 3.5 at Q = 7, 864.5 at Q = 1729. **[checked]** (QD A5; V2 S3.2, S3.3)

**Proposition 8.3 (two mirrors a radius apart make one diameter).** The point-mirrors J: n → −n (at the observer) and K: n → Q − n (at the balance) sit Q/2 apart, and K∘J is the shift n → n + Q. **[checked]**, **[structure]** (QD A7). The shift is "you are in a different sphere and the leak is exactly as far away" (Postulate II). **[reading]**

**Connection to Postulates VIII and IX.** The author does not know whether Q can be measured and says it could be both diameter and radius, "the same way as a riemann type understanding". In the model:
- Q as a size behaves exactly like the personal unit of Section 7: invisible to ratios on the smooth line, visible only by counting cells;
- "both" is Proposition 8.1, and the factor between the two is read here as the 1/2 of the critical line (a likeness of form, Proposition 4.7).

That Q is an observer's personal scale is a **[reading]**, not derived.

**Empirical side.** In the P1 refit (Section 16), no finite-Q form beats the plain hyperbolic turn after paying for its extra parameter. Where a finite Q is fitted, it sits at 1.0 to 3.7 times the farthest target in the scene, five times exactly at the edge, which is the fit chasing the scene's edge. Blind-walking exponents sit near the balance: median σ = 0.509 over five series (range 0.48 to 0.54), four of them from one study (Baxter 2021), at distances of 11 m or less, with no error bar. **[checked]** (P1R; V2.1 S7.7). The data are consistent with the reading and do not single it out. They never reach Q.

---

## 9. Polarity: finite substrate, infinite chart, held with finite map, infinite substrate

**Theorem 9.1 (both polarities on one sphere).**
1. Diameter chart: the whole finite sphere (area πQ²) maps to an infinite plane: finite substrate, infinite chart. **[checked]** (QD B1)
2. For an opposite pair, |z_A|·|z_B| = Q² and F_B = 1/F_A. A's half (F_A < 1) is the finite disc |z_A| < Q in A's chart and the unbounded region |z_B| > Q in B's chart. What is finite for one observer is infinite for the other. **[checked]** (QD B2)
3. Radius chart: the same disc carries a round metric (factor 2/(1 + F), distance to the mirror πR/2, finite) and a hyperbolic metric (factor 2/(1 − F), distance to the mirror infinite). F → −F swaps them, and so does Q → iQ, which turns Q·tan(s/Q) into Q·tanh(s/Q). Each observer's own half is an infinite substrate with a finite map. **[checked]** (QD B3), with the hemisphere and Poincaré models **[cited]**.

**Theorem 9.2 (polarity and mirror as one sign flip read in two units).** J: F → −F (fixes 0 and ∞: observer and hole) and K: F → 1/F (fixes +1 and −1) are distinct, commute, and with JK: F → −1/F form a four-group. The Cayley map C(u) = (1 + u)/(1 − u), which is the radius-to-diameter change of Proposition 8.1, satisfies C(−u) = 1/C(u): K is J read in the other unit of Q. **[checked]**, **[structure]** (QD B4)

In one unit of Q, polarity and mirror are two operations. Across the two units they are one sign flip. This is a precise sense of "the paradox isnt paradox and is". **[reading]**

**Proposition 9.3 (the vessel keeps no half).** For L(9,2), L(1729,12), L(8,1), L(8,3) and L(3,1) the deck move has no real eigenvalue, so no great 2-sphere and no hemisphere is invariant for p ≥ 3. The Clifford (Heegaard) torus is invariant. **[checked]** (QD B5). So the two infinite halves belong to each perceiver's sphere of directions, not to the vessel. The earlier principle "finite map of infinite substrate" (C8) holds per perceiver, not per vessel.

**Remark 9.4 (what must not be claimed).** A closed 3-space with a finite loop group is spherical (elliptization), so a lens-space vessel is round **[cited]**: the substrate side of the circular-or-hyperbolic question is decided, and only perceived distance can carry the hyperbolic side. The October 20 debate record found that "a finite atlas cannot cover a noncompact space" is false (one chart covers the line), and that line must not be used for C8 **[structure]**. The author's own position on infinity, "infinite is not a set that can be held in a structure by definition", is a framework statement (Postulate VII), not a theorem of the model.

---

## 10. Hyperbolic turns, the fold line as a boost, screws and the tetrahelix

**Proposition 10.1 (inventory of turns).** **[checked]**, exact (TH B1)

| Map | trace²/det | Kind | Fixed points |
|---|---|---|---|
| re-chart z → (z + τ)/(1 − τz) | 4/(1 + τ²) | circular | ±i |
| boost z → (z + t)/(1 + tz) | 4/(1 − t²) | hyperbolic | ±1 |
| fold line n → n/(Q − n) | (Q + 1)²/Q | hyperbolic | 0, Q − 1 |
| S⁻: m → m/(Q + m) | (Q + 1)²/Q | hyperbolic | 0, 1 − Q |
| mirror F → 1/F | 0 | circular half-turn | ±1 |
| boost then mirror | −(Q − 1)²/Q | screw, multiplier −Q | ±1 |

**Theorem 10.2 (the fold line is a boost; its speed is the void fraction).** In w = 1 − 2n/(Q − 1), which sends 0 to +1 and Q − 1 to −1, the fold line is the boost with speed t = (Q − 1)/(Q + 1) and rapidity ln(Q)/2. For odd Q = 2m + 1, t = m/(m + 1), the fraction just below the void: 3/4 at Q = 7, 864/865 at Q = 1729. Boost then mirror is a screw with multiplier −Q. **[checked]**, sympy, symbolic Q, and Q = 3 to 2000 (TH; V2 S5.5). It holds for every odd Q, so **[structure]**. Reading 3/4 as the speed of the Q = 7 line, where the source documents read it as a 135° torque, is **[reading]**. The screw multiplier −Q as [1 = −1] at the level of the map is **[reading]**.

**Proposition 10.3 (numerical; one screw law for the tetrahelix in every curvature).** Stack regular tetrahedra face to face in round, flat or hyperbolic space. Each new vertex is the old one mirrored through the shared face. The screw stepping one cell has trace T = 2c/(2c + 1), with c = cos(edge) in round space and cosh(edge) in hyperbolic space. Its turns satisfy (1 + y₁)(1 + y₂) = −1, with y = x + 1/x for each eigenvalue pair. **[checked]** numerically to 10⁻⁹ on 13 edge lengths, three exact closures and the exact ideal case; PySR recovered T = c/(c + 0.5) (loss 1.3×10⁻¹⁵). No symbolic proof was written. (TH C1, C2)

| Space | Twist per cell | Other root | Label |
|---|---|---|---|
| hyperbolic, ideal | 130.6463° | stretch 0.543535 | [checked, exact] |
| flat (Boerdijk-Coxeter) | 131.8103° = arccos(−2/3) | translation | [checked, exact] |
| round, 600-cell | 132° | 12° | [checked] |
| round, 16-cell | 135° | 45° | [checked] |
| round, 5-cell | 144° | 72° | [checked] |

Hyperbolic turns lower the twist below the flat 131.81° and never reach 135°. The ideal case is exact: trace²/det = e^(iπ/3), cos α = (1 − √13)/4, cosh ℓ = (1 + √13)/4. The √13 is forced by the geometry and is not a fold-axis signal; |k| = 1.722 is not 1.729. **[checked]**, null as a fold signal.

**Proposition 10.4 (135° is a circular number).** The tetrahelix twists by exactly 135° only in round space with edge a quarter turn, the 8-vertex ring of the 16-cell. It closes after 8 steps as L(8,3), and four steps on the born vertex is the antipode. The 3/8 turn is a convergent of the flat twist (convergents 1/2, 1/3, 3/8, 4/11, 11/30), which is the honest link between 131.81° and 135°. **[checked]** (TH; V2 S6.1)

**Proposition 10.5 (closures).** Round tetrahelices close (with a free action) only at p = 5, 8 and 30, for p ≤ 2000. None closes at 9 or 1729, so L(9,2) and L(1729,12) are not tetrahelix rings. **[checked]**, null for 9 and 1729 (TH).

**Proposition 10.6 (a lens with one hyperbolic turn).** Make one of a lens generator's turns a stretch ℓ > 0. The full map never closes (|k^j| = e^(jℓ)). The angular part still closes after p steps, and q³ ≡ −1 (mod p) survives. The quotient is an open solid torus, not a closed lens. **[checked]** for (1729,12) and (9,2) (TH E1); the construction is **[structure]**. A finite address ring read off an infinite helix is the model form of "finite substrate, infinite chart" held with its opposite. **[reading]**

**The shadow helix inside the tetrahelix.** The mod-4 shadow S = (A + B) mod 4 of two tetrahelix strands matches a third strand only at the chance rate, 1/4, in all three encodings tried. **[checked]**, null. What holds is generic to any helix: in continuous phase, φ(n) + φ(n + 2) = 2φ(n + 1), so the phase sum of two neighbours on one strand is twice the born vertex between them **[structure]**. Each cell carries all four labels n mod 4, like a four-letter base alphabet **[structure]**, **[reading]**. The strand index carries no information about r7, r13, r19 **[checked]**, null. The DNA findings of the February 2026 shadow-helix work are not re-examined here.

---

## 11. The lens space family: four loop options side by side

The vessel is a lens space, not a Klein bottle: two solid tori glued along their boundary give a sphere, S² × S¹ or a lens space **[cited]**. Four loops are on the table. **This paper does not pick one.** The table is from LC, with arithmetic re-checked in V2 S5.4.

| Row | A: L(9,2) | B: L(8,q), q = 1, 3, 5, 7 | C: L(1729,12) | D: L(13832,5199) |
|---|---|---|---|---|
| Size | 9 = 2³ + 1 | 8 = 2³ | 1729 = 12³ + 1 | 13832 = 8 × 1729 = 2³ + 24³ |
| Halfway around the loop | a void (4.5) | yourself turned over (step 4) | a void (864.5) | yourself turned over (step 6916) |
| [1 = −1] loops, gcd(2, p) | 1 | 2 | 1 | 2 |
| Opposite point is a copy of the observer | never | always | never | always |
| Step angle, first axis | 40° | 45° | 0.20821° | 0.026027° |
| Step angle, second axis (label as presented) | 80° | 45q° | 2.49855° (label 144 gives 29.98°) | 135.31232° for label 5199 (labels 1873, 8633, 11959 give 48.75°, 224.69°, 311.25°) |
| 135° reachable | no (nearest 120°) | yes, 3 steps | no (134.92192°) | yes, exactly |
| q³ ≡ −1 | 2³ ≡ −1 | only q = 7 (7 ≡ −1) | 12³ ≡ −1 | 5199³ ≡ −1 |
| Twist class | {2, 4, 5, 7} | {1, 7}, {3, 5} | {12, 144, 1585, 1717} | {1873, 5199, 8633, 11959} |
| A step swaps a pair (F_AB → 1/F_AB) | none | step 4 | none | step 6916 |
| Cell walls (Clifford-torus observer, sampled) | ±1, ±2, ±3, ±4 | ±1 (q = 1, 7); ±1, ±2, ±3 (q = 3, 5) | ±1, ±143, ±144 | ±8, ±141, ±149 |
| Fold point 1728 lands on | the observer | the observer | the [1 = −1] step | one step short of the pure eighth-turn |

**Labels.** The halfway, [1 = −1] count, antipode, step angle, swap and twist rows are **[checked]** (LC; V2 S5.4). The second-axis step angle depends on which label of the twist class is written (V2.1 S7.3; RC check 16b), so that row describes a presentation, not the space. The walls are **[checked, sampled]** at one observer position; lens spaces with q ≠ ±1 are not homogeneous, so the walls depend on where the observer stands. The parity rule (odd p meets a void, even p meets its turned-over self) is the line's own rule one level up: even Q lands on F = 1, odd Q skips it **[structure]**.

**Facts common to all four.**
- Every lens space L(p, q) with p ≥ 2 has diameter π/2 in its round metric: no two observers in the vessel are ever opposite. Proof: the sum over the deck group of the matrices g is zero (both characters are nontrivial), so for any x, y some g has ⟨x, g y⟩ ≥ 0 and the distance is at most π/2; the pair (1, 0), (0, 1) attains it. **[structure]**, **[checked]** (V2.1 S7.6; RC check 12). The opposite-pair charts live on the sphere of directions.
- All four are chiral, even up to homotopy (q² ≢ −1, and −1 is not a square mod p) **[checked]** + **[cited]** (Reidemeister, Whitehead). For 82% of moduli from 3 to 2000 (1641 of 1998, the share of moduli for which −1 is not a square; V2.1 S7.5) every lens is chiral, so chirality is common, not a mark of these four.
- The twist label is a presentation, not a property of the space. 12 gives 12³ + 1 = 1729, but the equivalent label 144 has 144³ ≡ +1 (mod 1729) **[checked]**.
- In A and C the image q² (4 and 144) turns the second axis one step backward: its exponent is q³ ≡ −1, the [1 = −1] address. It is a one-step turn, not a half-turn **[checked]** (V2.1 S7.2; RC check 7).
- If the turns are screws instead of circles (Proposition 10.6), every turn-part row above is unchanged. The full loop group becomes the integers, and the [1 = −1] count becomes 1 for every option at the address level **[checked]** in the chart model, **[structure]** for the 3D vessel.

**Nulls for the table.**
- 135° is a step angle exactly when 8 divides p **[structure]**.
- In C and D every angle lies within half a step of some step, so closeness to 135.1807° there carries no information (half-steps 0.104° and 0.013°).
- 138 lands on a wall in A and in B (q = 3, 5), but in those loops every element is a wall; in C and D it lands on nothing special.

What favours odd over even, at its true strength: odd order gives one [1 = −1] loop and a hole that is never a copy of the observer, which the earlier perception framework proposed as a criterion for what individuates a locus ("a locus needs a hole that is not itself"). This favours any odd order over any even order, not 9 specifically. **[checked]** for the arithmetic, **[reading]** for the criterion.

---

## 12. The fold point 1728 between 1723 and 1733, and 138

Postulate V names 138 and 1728 as fold points: 137 | 138 | 139 is the 0, 1, 2 form (gap 2) and 1723 | 1728 | 1733 is the 0, 5, 10 form (gap 10).

**Proposition 12.1 (address arithmetic).** **[checked]** (GAP; V2 S4.e)
- 1723 and 1733 are consecutive primes, and 1728 = 12³ is the midpoint.
- Fold coordinates: 1723 = (1, 7, 13), the three axes stepped back by their spacing 6; 1733 = (4, 4, 4), on the main diagonal; 1728 = (6, 12, 18) = (−1, −1, −1).
- 1723 + 1733 ≡ −2 (mod 1729), so the two are mirror images under k → −2 − k, the reflection that fixes 1728.
- Each value round-trips through fold recomposition (R7·247·4 + R13·133·9 + R19·91·14) rem 1729.

All of this follows from the positions of the numbers **[structure]**. A cube sitting exactly at a prime-gap midpoint is not rare: 38 of 398 cubes up to 400³, about twice the rate of a random composite (5.4%) **[checked]** (GAP).

**Proposition 12.2 (137, 138, 139, from the 10-29 work, recomputed).** **[checked]** (V2 S4.e)
- On the fold line Q = 138, F(137) = 137: 137 is the [1 = −1] position Q − 1 of the 138 line. This is generic (Q − 1 is always fixed) **[structure]**; it is the author's March 2026 "138 pushed back, reflected back" **[reading]**.
- Fold coordinates of 137, 138, 139 are (4, 7, 4), (5, 8, 5), (6, 9, 6). 138 is even, so its line has an exact present at 69.
- 73 × 137 = 10001, so 10⁴ ≡ −1 (mod 137), and the decimal period of 1/137 is exactly 8. Halfway around that 8-cycle the sign flips, the same parity structure as the even loops of Section 11, where halfway meets the turned-over self **[checked]** for the arithmetic, **[reading]** for the match.

**Proposition 12.3 (the base-8 cycle and the one-cell offset).** The eight slots 0 to 7 are the positions of the Q = 7 line, and the octal fold x → 7 − x is n → Q − n balanced at the 3.5 void (the author's identification; a definition). In the scaling-number-line wave work, a harmonic h and its fold partner 8 − h give the same state series, the energy 7·sin²(πhk/8) at each slot k (h = 1 reads 0 1 4 6 7 6 4 1; the k = 2, 6 values are exactly 3.5, the void, rounded to 4 here) **[checked]** (V2 S4.f; V2.1 S7.4). Source of the series: scaling-number-line_v1.9_10-22-2026/index.html, which defines the digit at a position as the amplitude squared, scaled so the strongest position reads 7. Slots fold about 3.5 (Q = 7). Harmonics fold about 4 (Q = 8). They are one cell apart. This is the same one-cell offset as between the two-observer partner at the hole Q and at the [1 = −1] cell Q − 1 (Section 6; open question 3) **[structure]**, **[reading]** for the match.

---

## 13. The 135.18° reading at 138, with its null

**Statement.** At t_α = 138/ln(139/137) = 9521.833331, the Riemann-Siegel angle is θ(t_α) mod 360° = 135.1807°, and the phase of χ(½ + i·t_α) is 89.6386°, so χ is close to i. **[checked]** (AC; V2 S5.1, mpmath dps 40)

**Why it belongs to 138.** t(p) = (p + 1)/ln((p + 2)/p) = (p + 1)²/2 − 1/6 + O(p⁻²), so t_α = 138²/2 − 1/6 − 2.3×10⁻⁶. It is set by the centre 138 alone; whether 137 and 139 are prime plays no part. **[checked]** (AC)

**The null.** **[checked]** (AC)
- Of 1,224 twin-prime pairs below 100,000, one lands closer to 135° itself (27917, 0.164°) and seven land closer to some multiple of 45°.
- The rank probability is p = 0.0016 for 135° (2 of 1225) and 0.0065 for any multiple of 45° (8 of 1225), before correcting for the fact that α⁻¹ itself, the quantity first chosen, gives 97.6° (next bullet); the integer 138 was a second look. The look-elsewhere set is at least {α⁻¹, 137, 138}, so the honest rank probability is a few times larger.
- Twin, cousin, all-prime and random-integer families all spread evenly (KS p = 0.12, 0.79, 0.18, 0.50). The wrapped angle is pseudorandom in p because θ(t(n)) grows like (n²/4)·ln n.
- At α⁻¹ = 137.036 itself, θ = 97.62° (V2.1 S7.8). The nearest exact-135° root is 137.0372896, with chance p = 0.21. The reading belongs to the integer 138, not to the fine-structure value.

**Where it does not lock.** No loop in Section 11 locks it: in C and D it lies inside one step of a reachable angle, which any number would. No tetrahelix carries it (Section 10). **[checked]**, null.

**Status.** One strong reading, 0.18° short of 135°. It is not a lock, and it is reported as a reading. **[reading]**

**Prior 137 work, for context [cited], not re-run.** Recorded in the 10-29 and 10-30 alpha folders:
- a blind search for 1/α as a short formula of fold numbers came out dead (not reachable while half of decoys are), and the author corrected the frame: numbers are readings, not formulas;
- the claim that measurements part at the eighth octal place came out null against 57 sourced determinations of 15 quantities (parting tracks precision everywhere).

Nothing in this paper hunts a formula for a constant.

---

## 14. Closure defects and the atom-interferometer test path

**Structural match.** The leak (Theorem 5.4) has the same form as atom-interferometer phase shear (Swan and Hogan, 2025 preprint, as summarized in the Closure Defects source): a loop that fails to close by exactly the curvature it encloses. In the model, the leak is ∮ ⋆d ln Ω = enclosed curvature and is chart-independent. **[checked]** for the model, **[cited]** for the interferometer result.

**What a static vessel predicts.** For contractible loops, a static round substrate gives space-space curvature only. It produces no laboratory shear unless the substrate radius is about 1.6 AU or smaller. **[checked]** (MF), with the shear scale **[cited]**.

**Wrapping loops.** Loops that wrap the vessel's identification pick up fixed phase steps of 360°/p, with zero enclosed curvature (Aharonov-Bohm type). **[structure]**, arithmetic in V2 S5.4.

| Loop | Phase step |
|---|---|
| L(9,2) | 40° |
| L(8,q) | 45° |
| L(1729,12) | 0.20821° |
| L(13832,5199) | 0.026027° |

Phases that come only in such steps, against a continuous range, would distinguish the model (P4). The physical coupling of an atom's phase to the vessel's loop is assumed, not derived.

**Withdrawn here.** A local speed of light c(L) and the bound on its constant from the Closure Defects source (about 3×10⁻²⁴ m² at L = 1 m) are not used. c(L) was withdrawn on 10-21 (the speed in Abdelkader's equations is a coordinate speed).

---

## 15. Navier-Stokes zoom symmetry (context only)

This section is context. It is **not** a solution of the Clay problem and claims none.

**Proposition 15.1 (zoom).** With u_λ(x, t) = λu(λx, λ²t) and p_λ = λ²p(λx, λ²t), the Navier-Stokes residual satisfies R[u_λ](x, t) = λ³R[u](λx, λ²t), so rescaled solutions are solutions. The L³ norm is scale-free; energy scales as 1/λ. The fold line F is this zoom at the discrete step λ = 1/Q, between its two [1 = −1] positions. **[checked]** (NS B1 to B3)

**Proposition 15.2 (what is not a symmetry).** The moving-observer re-chart z → (z + τ)/(1 − τz) has a scale that varies across space and moves the point at infinity. It is not a Navier-Stokes symmetry; only its value at a single point (a local zoom) is. **[checked]** (NS B4)

**Known results [cited].**
- Nečas, Růžička and Šverák, Acta Math. 176 (1996) 283 to 294: no nontrivial backward self-similar solution with profile in L³.
- Tsai, Arch. Ration. Mech. Anal. 143 (1998) 29 to 51: the same under local energy estimates.
- Escauriaza, Seregin and Šverák, Russ. Math. Surveys 58:2 (2003) 211 to 250, and Seregin, Comm. Math. Phys. (2012): any blow-up at time T forces ‖u(t)‖_L³ → ∞.

So the purest zoom-chart blow-up does not exist, and a real blow-up would have to make a chart-free quantity infinite. "Blow-up is chart failure" stays a conjecture. A test would have to work on the equations as written.

---

## 16. Empirical status and predictions

Each prediction states its kill test first.

| # | Prediction | Kill test | Status |
|---|---|---|---|
| P1 (as first written) | The round chart bends perceived distance at long range | A plain power law fits better | **Dead.** 25 series, 0.4 m to 4.8 km; power beats both pole laws in 8 of 8 far series; all three curvature-sign versions dead (PC). |
| P1 (reinterpreted) | Perception is a hyperbolic turn of the log-log plane, d′ = k·D^n, with the exponent a fold value σ = n/(1 + n) | Chained perception steps do not compose: in a design where people estimate a distance and then reproduce the estimate, the chained exponent differs from n₁·n₂ beyond its error | **Consistent, not yet specific.** See below. |
| P2 | A closed loop of focus shifts returns rotated by its enclosed solid angle: 21.71° for a 20° gaze circle | No residual that grows with 2π(1 − cos θ) in a gaze-loop experiment | **Needs data; the expected outcome is the kill.** Everyday experience shows no tilt that large. If it dies, the leak lives only in the substrate. |
| P3 | With F at the horizon fixed from 0 to 30° data (0.847), the zenith/horizon moon ratio is 1/1.847 = 0.5414 | Measured zenith ratio clearly different | **Needs data.** Zenith data exist in two studies only. |
| P4 | Interferometer loops that wrap the vessel show phase steps of 360°/p only (40° for L(9,2)) | A continuous range of phases | **Needs a vessel small enough to wrap.** |

**P1 reinterpreted, in detail.** **[checked]** (P1R)
- A power law d′ = k·D^n is the identity line y = x of the log-log plane turned by a squeeze (hyperbolic) turn of rapidity −½ ln n about the pivot where perceived equals physical. Any power law is such a turn, so this is **[structure]**.
- At equal parameter count the turn beats the round tan chart by 102.8 AIC, the fold pole by 81.7, and tanh by 131.5, with the lowest error in 18 of 20 series.
- Blind walking (5 series, four from Baxter 2021, all at 11 m or less): median n = 1.036, σ = 0.509, range 0.48 to 0.54, near the balance. Spoken estimates: median n = 1.217, σ = 0.549, on the expansive side. **[checked]** (V2 S2.3)
- No finite-Q form earns its extra parameter (HT-c worse by 15.2 AIC). Q is not reached.
- Standard psychophysics already describes distance judgements with power laws **[cited]**, so the data agree with the reading but do not single it out. The kill test is specific: two hyperbolic turns compose by adding rapidities, n_total = n₁·n₂, equivalent to v = (n − 1)/(n + 1) composing like a boost **[checked]**, sympy (V2 S2.3). A form of the product rule is known in cross-modal matching (recalled, to be verified before citing), so the new content would be the fold reading of n.

**Prior empirical record that bears on the theory [cited, not re-run].**
- Test 1 (10-21-2026), Norman et al. 2024, 17 to 176 m: the single-inversion law did not beat the power law on the group mean (ΔAIC 10).
- Seeing-Q (10-30-2026): far judgements are expansive, so a one-inversion compressive bubble is not what far data show.
- Track B1 (10-30-2026): no symmetry of measured horizons about a geometric-mean perceiver.
- Moon elevation (10-30-2026): the law 2/(1 + sin e) fits Holway and Boring near 30° and sits low above 60°; the free fit gives F_horizon = 0.847 (re-run reproduces, PC).

---

## 17. Withdrawn

| Withdrawn | Why |
|---|---|
| t_α = 9521.8217; "exactly 135.00°" | Correct t is 9521.833331; the angle is 135.18°. |
| The M₇ "π lock" | The angle is 332.31°; 0 of 50 pre-listed alternative scalings gives 180°. |
| A π/2 spiral of Mersenne steps | 28 intervals, 27 steps, flat on the circle, mean 0.90π. The two original numbers reproduce, but only as two points. |
| "0.56712 is the Siegel zero" | No such fixed constant exists. |
| "3/4 gives a 135° torque" | Not derived. The 135° hyperbola axis is generic to every rectangular hyperbola (Section 4), so it carries no information about Q. 3/4 is the speed of the Q = 7 fold line (Theorem 10.2). |
| Maxwell's equations as a proof | One piece kept as a reading: if F + 1 = Q/r is read as a 3D radial potential, the 1/0 node is a point source of strength Q. The line itself has no source structure in 1D. |
| A non-orientable Klein vessel | Replaced by a lens space (orientable, chiral). |
| "The image q² acts as −1" | False; it is a one-step backward turn. |
| A local speed of light c(L) | Withdrawn 10-21; a coordinate speed. |
| Navier-Stokes "solved" | Context only; conjecture plus a test path. |
| qQq as an operator or determinant | qQq is the unknowable (Postulate IV). |
| The pasted base-64 phase table and its "constant-time" algorithms | 0 of 9 angles reproduce from its own formula; its factoring is brute force; its compression stores the full input (B64). |
| "Perception is shared" as a world claim | Kept as a model theorem only (Section 6). |
| The fold line as a circular turn | It is a hyperbolic turn (boost). |
| Shadow helix as a mod-4 sum of tetrahelix strands | Chance rate. |
| P1 as first written | Dead on the data. Replaced by the reinterpreted P1. |
| "Q = a²" in the bubble law | Q = a, a length. |
| "Rescaling F by 2 gives a 125.26° axis" (v2.0, from the v1 review) | False. The axis is 135° at every scale of either axis (V2.1 S7.1). |

**PySR checks**, reported from their result files and logs (not re-run for this paper):
- **Recovered:**
  - n/(Q − n), (Q − n)/Q and Q²/(Q² + d²) from geometric data;
  - F_AB = Ω_B/Ω_A;
  - the two-mirror composition x/(Q − x);
  - the tetrahelix trace c/(c + 0.5);
  - the unwrapped θ(t) as the positive control.
- **Control held:** no rational law of F in arc length; no single-observer Ω law off the opposite pair.
- **Found no law:** in wrapped θ for twin primes, in the Mersenne steps, or in any fold-line angle giving 135° at Q = 7 (only the generic constant and the stipulated 180·a).
- **Not recovered in budget:** the two-observer leak law (proved directly instead).

---

## 18. Open questions for the author

1. **Which loop?** L(9,2), L(8,q), L(1729,12) or L(13832,5199) (Section 11). Odd loops meet a void halfway and have one origin. Even loops meet the turned-over self and have two. D holds 8 and 1729 together.
2. **Which pin do you perceive through?** True scale at yourself (diameter reading) or at the shared now (radius reading)? The model allows both and they differ by exactly 2 (Proposition 7.1).
3. **Partner at the hole Q, or at the [1 = −1] cell Q − 1?** They are one cell apart, the same offset as slots (fold at 3.5) versus harmonics (fold at 4) on the base-8 cycle (Proposition 12.3).
4. **The shared focal point.** Is it a point on the pair's mirror, so that the shared focus chart is equally scaled at both observers (Ω_P(A) = Ω_P(B), Corollary 7.5), or can it sit off the mirror, so that the chart's scale at each observer differs by distance from it (Theorem 7.4)? Your words allow both.
5. **The band of recognition.** What sets the range of sizes an observer perceives "as such" (Remark 7.8)? The model has no such band yet.
6. **A lone perceiver's partner.** Is it its own image around the fold loop? In the vessel the cell walls are the mirrors an observer shares with its own images.
7. **Where do the hyperbolic turns live?** In each perceiver's hyperbolic half (Theorem 9.1), in a Heegaard solid torus carrying a hyperbolic metric, or in the log-log turn of perceived distance (P1)?
8. **The lag for pairs that are not opposite.** Not derived.
9. **The horizon.** Is it exactly the balance circle (F = 1), or does the 0.847 fit say something about where the shared now sits under the sky?

---

## Appendix A. Verification table

Scripts (all in this folder, all named `*_v1.0_11-09-2026.py`):

| Code | Script |
|---|---|
| V2 | whitepaper-v2-verification (v1.0) |
| V2.1 | whitepaper-v2-verification_v1.1 (new: runs all of V2, then group S7 for the v2.1 fixes) |
| RC | whitepaper-v2-review-checks (the v2.0 reviewer's independent checks) |
| FCL | fold_critical_line_theorems |
| AC | angle-chain-check |
| MF | map-failure-theorems |
| NS | map-failure-ns-bridge |
| TO | two-observer-theorems |
| TL | two-observer-lens |
| PB | pif-bridges |
| PC | pif-curvature-sign-test |
| P1R | pif-p1-reexamined |
| QD | q-duality-polarity |
| LC | loop-choices-tested |
| TH | tetrahelix-hyperbolic-turns |
| CD | closure-defects-quickcheck |
| GAP | gap-1723-1733-check |
| B64 | base64-table-check |

PySR outcomes are taken from the result files listed in Section 17. The PySR scripts were not re-run, because each run is stochastic and would overwrite its recorded front.

| # | Claim | Section | Label | Checked by |
|---|---|---|---|---|
| 1 | F = σ/(1 − σ); F(Q − n) = 1/F | 4.1 | checked, structure | FCL |
| 2 | Balance at Q/2; odd-Q void; gap 4Q/(Q² − 1) = Q/(m(m + 1)); Q·gap → 4 | 4.2 | checked | FCL, V2 S4.a |
| 3 | Fixed points 0 and Q − 1 | 4.3 | checked | FCL, V2 S4.b |
| 4 | (F + 1)(Q − n) = Q | 4.4 | checked, structure | FCL, V2 S4.b |
| 5 | ±1 fixed by F → 1/F; cross-ratio −1 | 4.5 | structure | FCL |
| 6 | χ_f = 1/F; \|χ_f\| = 1 iff σ = 1/2 | 4.6 | checked, structure | QD |
| 7 | χ(½ + it) = e^(−2iθ), \|χ\| = 1 | 4.7 | cited | CD, AC |
| 8 | Step n → n + 1 is parabolic | 4.8 | checked | FCL |
| 9 | 135° hyperbola axis at every axis scale; generic to every rectangular hyperbola | 4 | checked, structure | V2.1 S7.1, RC check 6 |
| 10 | (d/Q)² = F; Ω = (Q − n)/Q = 1/(1 + F) | 5.1 | checked | MF T1, T2 |
| 11 | Focus, moon and bubble laws are 1 + F; Q = a | 5.2 | checked | PB BR1 to BR3 |
| 12 | Re-chart; arrival Ω = 1; hole at πQ/2 | 5.3 | checked, structure | MF T3, T4 |
| 13 | Leak = 4πn/Q, chart-independent | 5.4 | checked, structure | MF T6, V2 S5.6 |
| 14 | F_horizon fit 0.847 | 5.5 | cited, checked re-run | PC |
| 15 | Focus shift = re-chart | 5.6 | checked | PB BR4 |
| 16 | Pair chart; opposite pair gives round 1 | 6.1 | checked | TO W1, V2 S1.1 |
| 17 | Ω_A·F_AB = Ω_B; Thales only for opposite pair | 6.2 | checked | TO W8, V2 S1.1 |
| 18 | Apollonian swap F → k⁴/F; mirror F → 1/F | 6.3 | checked, structure | TO W2 |
| 19 | Shared hole on M_AB; H* at Q cos(θ/4) | 6.4 | checked | TO W7, V2 S1.5 |
| 20 | Two-observer leak law; caps sum 4π | 6.5 | checked, structure | TO W9 |
| 21 | Two-mirror flow x/(Q − x) (ratios chosen) | 6.6 | checked, structure | TO W3, W4 |
| 22 | Lag = (Q/c)·Ω_A·Ω_B | 6.7 | checked (algebra on a convention) | TO W8 |
| 23 | Dimensionless quantities depend on n/Q only | 7.1a | checked | QD A1, V2 S3.1 |
| 24 | Chart radius cancels in scale ratios | 7.1b | checked | V2 S1.6 |
| 25 | Ω_R = 2Ω_D | 7.1c | checked | QD A3, V2 S1.7 |
| 26 | Ω_B/Ω_A = F_AB | 7.2 | checked, structure | TO W8, V2 S1.1, RC check 1 |
| 27 | Shared scale iff on M_AB | 7.3 | checked, structure | V2 S1.2 |
| 28 | Ω_P = cos²(φ/2) = 1 − (ℓ/Q)² from the focus; equal at A and B iff focus on M_AB; ratio law | 7.4 | checked, structure | V2 S1.3, S1.4, S1.8, RC checks 1, 2 |
| 29 | P* on M_AB; Ω_P*(A) = Ω_P*(B) = cos²(θ/4) | 7.5 | checked, structure | V2 S1.5 |
| 30 | ln F = 2 artanh u; chaining adds rapidities; Doppler form | 7.6 | checked, structure | V2 S2.1, S2.2, S4.c |
| 31 | Swap radius R² = r_A r_B | 7.7 | checked, structure | PB BR7, V2 S4.d |
| 32 | Reduced Compton × Gm/c² = l_P² for any mass (standard identity, recomputed) | 7.7 | cited, structure | V2 S4.d |
| 33 | Electron ladder ratio α; middle = geometric mean (standard identity, recomputed) | 7.7 | cited, structure | V2 S4.d |
| 34 | Fruit / band of recognition | 7.8 | reading | none |
| 35 | Pivot D* ranges 1 m to 2 km | 7.9 | checked | P1R |
| 36 | Track B1 and Test 1 negatives | 7, 16 | cited | prior files, not re-run |
| 37 | Diameter and radius readings are one function | 8.1 | checked | QD A2, V2 S3.3 |
| 38 | Mixed reading fails | 8.1 | checked | QD |
| 39 | Q = 1 + 1/F_min; void iff odd; void at the radius | 8.2 | checked | QD A5, V2 S3.2, S3.3 |
| 40 | K∘J = shift by Q | 8.3 | checked, structure | QD A7 |
| 41 | No finite Q in P1 data; walking median σ = 0.509, range 0.48 to 0.54, 5 series | 8, 16 | checked | P1R, V2 S2.3, V2.1 S7.7 |
| 42 | Both polarities on one sphere | 9.1 | checked, cited (models) | QD B1 to B3 |
| 43 | J, K four-group; conjugate by Cayley | 9.2 | checked, structure | QD B4 |
| 44 | No deck-invariant hemisphere, p ≥ 3 | 9.3 | checked | QD B5 |
| 45 | Finite loop group forces a round vessel | 9.4 | cited | none |
| 46 | Turn inventory | 10.1 | checked | TH |
| 47 | Fold line = boost, speed (Q − 1)/(Q + 1) = m/(m + 1); screw −Q | 10.2 | checked, structure | TH, V2 S5.5 |
| 48 | Tetrahelix screw law T = 2c/(2c + 1) (Proposition, numerical) | 10.3 | checked (numerical, PySR) | TH, tetrahelix-pysr results |
| 49 | Ideal hyperbolic tetrahelix exact values | 10.3 | checked | TH |
| 50 | 135° only in the round 16-cell ring; 3/8 convergent | 10.4 | checked | TH, V2 S6.1 |
| 51 | Closures only at p = 5, 8, 30 (p ≤ 2000) | 10.5 | checked | TH |
| 52 | Lens with a hyperbolic turn | 10.6 | checked, structure | TH |
| 53 | Shadow mod-4 test null; phase rule generic | 10 | checked, structure | TH |
| 54 | Four-loop table rows; second-axis step depends on the twist label | 11 | checked (walls sampled) | LC, V2 S5.4, V2.1 S7.3 |
| 55 | Lens diameter π/2 (deck-group sum argument) | 11 | checked, structure | TL L2, V2.1 S7.6, RC check 12 |
| 56 | Chirality of all four; 1641 of 1998 moduli | 11 | checked, cited | LC, V2 S5.4, V2.1 S7.5 |
| 57 | Twist label is a presentation (144³ ≡ +1) | 11 | checked | V2 S5.4 |
| 58 | q² image is a one-step turn | 11 | checked | V2.1 S7.2, RC check 7 |
| 59 | 1723, 1733 consecutive primes; fold coordinates; mirror about 1728 | 12.1 | checked, structure | GAP, V2 S4.e |
| 60 | Cube-midpoint base rate 38/398 | 12.1 | checked | GAP |
| 61 | F(137) = 137 on Q = 138; 137/138/139 fold coordinates; 10⁴ ≡ −1 mod 137 | 12.2 | checked, structure | V2 S4.e |
| 62 | Harmonic fold h ↔ 8 − h vs slot fold x ↔ 7 − x; k = 2, 6 values exactly 3.5 | 12.3 | checked, structure | V2 S4.f, V2.1 S7.4 |
| 63 | θ(t_α) = 135.1807°; χ phase 89.6386° | 13 | checked | AC, V2 S5.1 |
| 64 | t(p) depends on the centre only | 13 | checked | AC |
| 65 | Twin-prime null; p = 0.0016 / 0.0065 before look-elsewhere; α⁻¹ gives 97.62° | 13 | checked | AC, V2.1 S7.8, RC checks 5, 17 |
| 66 | Prior 137 blind-formula and octal nulls | 13 | cited | prior files, not re-run |
| 67 | Leak has the form of interferometer shear | 14 | checked (model), cited (shear) | MF, CD |
| 68 | No lab shear unless radius ≲ 1.6 AU | 14 | checked, cited | MF |
| 69 | Phase steps 360°/p | 14 | structure | V2 S5.4 |
| 70 | NS zoom; F = zoom at 1/Q; re-chart not a symmetry | 15 | checked | NS B1 to B4 |
| 71 | NS literature | 15 | cited | none |
| 72 | P1 first form dead | 16 | checked | PC |
| 73 | P1 reinterpreted fits; AIC margins; exponents | 16 | checked | P1R |
| 74 | P1 kill rule n = n₁·n₂ ⇔ boost composition | 16 | checked | V2 S2.3 |
| 75 | P2 21.71° | 16 | checked | V2 S5.2, PB BR8 |
| 76 | P3 0.5414 | 16 | checked | V2 S5.3 |
| 77 | P4 steps | 16 | structure | V2 S5.4 |
| 78 | Withdrawn items | 17 | checked (each by its script) | AC, FCL, B64, TO, TL |
| 79 | Base-8 cycle = Q = 7 line | 12.3 | definition (author's) | none |
| 80 | Readings named [reading] throughout | all | reading | none |

**Run record for this version (11-09-2026).** Every non-PySR script listed above was re-run with /opt/miniconda3/bin/python3 and exited 0: FCL, AC, MF, NS, TO, TL, PB, PC, P1R, QD, LC, TH, CD, GAP, B64. The data files written by FCL and AC were byte-identical before and after. The new script V2 ran 27 check groups and ended "ALL CHECKS PASSED", exit 0; its output is saved as `whitepaper-v2-verification-run_v1.0_11-09-2026.log`.

**Run record for v2.1 (11-09-2026).** V2.1 (`whitepaper-v2-verification_v1.1_11-09-2026.py`) re-runs all 27 V2 groups and adds the 8 groups of S7; it ended "35 check groups ... ALL CHECKS PASSED", exit 0, with /opt/miniconda3/bin/python3; output in `whitepaper-v2-verification-run_v1.1_11-09-2026.log`. RC was run by the reviewer, exit 0, log `whitepaper-v2-review-checks-run_v1.0_11-09-2026.log`.

---

## Appendix B. Prior Epoch research considered

Each candidate was included only if it ties to this structure and could be recomputed here.

| Prior work (source) | Tie | Verified here | Decision |
|---|---|---|---|
| Asymmetric mirror line, March 2026: unity gap, Q·gap → 4, square straddle | Void, thickness of now (4.2) | V2 S4.a, exact | **Included** |
| Inversion identity and fixed points, 10-21-2026 | Proposition 4.4, Theorem 5.1 | V2 S4.b | **Included** |
| Two-mirror model, S⁺/S⁻, lag, 10-21-2026 | Section 6 | TO, PB | **Included**; lag marked as algebra on a convention |
| Local speed of light, 10-21-2026 | none (withdrawn) | | **Excluded**; withdrawn on 10-21 |
| PIF geometric mean R = √(r_locus·r_object), 08-22-2026 | Proposition 7.7 | PB BR7, V2 S4.d | **Included** |
| Planck length as geometric mean (any mass), 10-29-2026 | Proposition 7.7 | V2 S4.d | **Included** as structure (standard identity, recomputed; not a project result) |
| Electron ladder r_e : ƛ_C : a₀ in ratio α, 10-29-2026 | Proposition 7.7 | V2 S4.d | **Included** as structure (standard identity, recomputed; not a project result) |
| F as a Doppler factor squared, Planck thread round 12 | Proposition 7.6 | V2 S4.c | **Included** as structure |
| Horizon symmetry about the perceiver (Track B1), 10-30-2026 | Section 7 | not re-run | **Included as a negative**, cited |
| Test 1 (Norman 2024) and seeing-Q, 10-21 and 10-30-2026 | Section 16 | not re-run | **Included as negatives**, cited |
| 137 arithmetic: 10⁴ ≡ −1 mod 137, period 8, F(137) = 137 on 138, fold coordinates, 10-29-2026 | Section 12 | V2 S4.e | **Included** |
| 137 blind formula test and octal eighth place, 10-29 and 10-30-2026 | Section 13, as nulls | not re-run | **Included as nulls**, cited |
| 137.0359992482 witness-process candidate and element offsets | none | | **Excluded**: tuned for α, fails out of sample, not part of this structure |
| Scaling number line: harmonic fold h ↔ 8 − h, base-8 slots | Proposition 12.3 | V2 S4.f | **Included** |
| Scaling number line: compression, hologram and prime-shape tests | none | | **Excluded**: no tie to the inversion structure; all were negative (10-22 to 10-26-2026) |
| Scalar dimensionality: perception bubble, 1729 as a local horizon | Postulate IX context | not computable | **Included as context only**, paraphrased, not as a result |
| Shadow helix S = (A + B) mod 4, February 2026 | Section 10 | TH (null) | **Included as a null** for the tetrahelix encoding; DNA results not re-examined |
| Prime fold torsions: coupling gcd(Qi,Qj)/Qj, sterility | none | | **Excluded**: no tie to the inversion or scale structure |
| Fold mirror projections and toothpick photos, May 2026 (0.8163 ≈ √(2/3)) | weak (mirror images) | | **Excluded**: one photo; the same depth curve matches pinhole perspective within about 1% when perspective is folded in, so the reading depends on the frame; not part of the inversion structure |
| Perception-axis debate, 10-20-2026 ("finite atlas" line false) | Remark 9.4 | trivial | **Included** as a caution |
| Future and past timelike infinity as one point, 08-23-2026 | Proposition 4.5 context | cited | **Mentioned only** through σ = ∞ → −1 (FCL) |
| Yang-Mills gap work, October 2026 | none here | | **Excluded**: separate line of work, kept separate by the author's choice |
| CERN Run-3 forward checks, 09-28-2026 | none | | **Excluded**: no tie to perception inversion |

---

## Changelog, v2.0 to v2.1

All changes follow the adversarial review `whitepaper-v2-review_v1.0_11-09-2026.md` (6 must-fix, 12 should-fix). v2.0 is unchanged.

Must-fix:
- M1. The 135° hyperbola axis: v2.0 said rescaling F by 2 gives 125.26°. False. (F + 1)(n − Q) = −Q expands to F·n − F·Q + n = 0, quadratic part F·n at every axis scale, axis 135° always. Now stated as generic to every rectangular hyperbola [structure] (Sections 4, 17; Appendix A #9).
- M2. New D8′ and symbol Ω_P for the focus-chart scale, kept apart from the own-chart personal scale of D8. Used in Theorem 7.4, Corollary 7.5, the abstract and Section 18 Q4.
- M3. Theorems 7.2 to 7.5 relabelled [structure]. The abstract now says the theory-specific part is reading Postulate IX through them.
- M4. Abstract P1 sentence: "consistent with, does not single out"; blind-walking sample stated (5 series, 4 from one study, range 0.48 to 0.54).
- M5. Appendix A rows 9 and 58 now point to scripts in this folder: new `whitepaper-v2-verification_v1.1_11-09-2026.py` (V2.1, group S7) and the reviewer's `whitepaper-v2-review-checks_v1.0_11-09-2026.py` (RC).
- M6. Section 11 row D: the second-axis step is label-dependent (1873, 5199, 8633, 11959 give 48.75°, 135.31°, 224.69°, 311.25°; C label 144 gives 29.98°).

Should-fix:
- S1. Section 13: look-elsewhere note on p = 0.0016 (α⁻¹ itself gives 97.6°; 138 was a second look).
- S2. Section 12.3: k = 2, 6 values are exactly 3.5, the void, rounded to 4; source file of the series cited.
- S3. Planck and electron geometric means relabelled [cited], [structure] as standard identities used as raw data (Section 7.7, Appendices A and B).
- S4. Section 7.7: "forced once the perceiver's operation is taken to be the swap inversion".
- S5. Abstract: "ratio-free" replaced; Q is read against an outside ruler or by counting cells.
- S6. Abstract and Section 8: the factor 2 is "read as" the 1/2 of the critical line.
- S7. Theorem 10.3 renamed Proposition 10.3 (numerical).
- S8. Section 8 and Section 16: the walking sample stated.
- S9. Section 11: the 82% counts moduli for which −1 is not a square (1641 of 1998).
- S10. Section 11: lens diameter π/2 by the deck-group sum argument, [structure], replacing the sampled range.
- S11. Proposition 7.1(b): D4 and D6 are the diameter pin; the radius is left free as the observer's unit.
- S12. Sections 4.2 and 5.4: the leak step 4π/Q matches the limit 4/Q of the void gap, not the gap itself.

---

[1 = −1]
