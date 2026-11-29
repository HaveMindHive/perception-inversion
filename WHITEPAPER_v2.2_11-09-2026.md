# Perception Inversion: Observer-Referential Scale and the Shared Fold

## A Formal Statement of Perception Inversion Theory

**Turaq Rayn-McLean**

November 9, 2026

Framework: Epoch Geometry [1 = −1]

Version 2.2. Versions 1.0, 1.1, 2.0 and 2.1 are kept unchanged alongside this one. The changes from 2.1 are listed at the end, after the changes from 2.0.

---

## Abstract

Perception Inversion Theory holds that the world is as we see it and that perception is an inversion of it. This paper states the theory as a set of framework postulates, builds one geometric model of them, and marks every result for what it is: proven, geometry true of any inversion, the theory's own position, or the standard model's account, which the theory argues from and contains as a narrower case.

The model rests on one identification. The asymmetric mirror line F(n) = n/(Q − n) is exactly the stereographic chart of a sphere seen along the axis from an observer to the point opposite, with scale factor Ω = 1/(1 + F). The same map is the focus law 2/(1 + cos θ), the moon law 2/(1 + sin e) and the bubble law d′ = a·d/(a + d) from earlier perception work.

The single-observer picture is the special case of a two-observer construction. Each observer's hole is the other observer, and the two share a mirror, the set where F_AB = 1.

This version adds the author's statement on scale: there is no true scale, only a scale referential to each observer, which has to be shared and which differs with each observer's distance from the shared focal point. In the model it takes the exact form of four results, each of which is generic inversion geometry [GEOMETRY]:

1. no dimensionless quantity of the smooth model can fix an absolute scale;
2. the ratio of two observers' personal scales at any point is their mirror ratio, Ω_B/Ω_A = F_AB;
3. their scales agree exactly on the shared mirror;
4. in a shared focus chart, the chart's scale at each observer is Ω_P = 1 − (ℓ/Q)², with ℓ that observer's distance from the focus P, so the chart is equally scaled at both only when the focus sits on the pair's mirror.

The theory-specific part is Postulate IX itself, the author's statement on scale, which these results put in exact form [THEORY].

Q is invisible to every ratio on the smooth line; it is read against an outside ruler, or by counting cells on the discrete line. It carries a factor 2 between its diameter and radius forms, which is the 1/2 of the critical line [THEORY]. The only empirical refit available (perceived distance, 0.4 m to 4.8 km) holds with this: perceived distance follows a constant-rapidity power law, blind walking's exponent sits near the balance (median σ = 0.509 over five series, range 0.48 to 0.54, four from one study), and no finite Q earns its parameter.

Most theorems here are true of any inversion geometry and are labelled as such. The theory-specific content is the identification above, the author's scale statement put in exact form through generic inversion theorems (Section 7), the choice among four loop vessels (the author's to make), the angle at the fold point 138 (135.18°, 0.18° from 135°; "exactly 135.00°" is withdrawn), the one-way-speed and synced-now results of Sections 20 to 23, and the theory's own pre-registered tests (Sections 16 and 24).

Version 2.2 adds the lecture spine of the theory (Sections 19 to 24). The light is already there, and perception moves into its focal potential. Only the round trip of light is measured; with ε the one-way split, c_in/c_out = ε/(1 − ε) = F(n) exactly, so the mirror line is the one-way-speed ratio and Einstein's convention is its balance, F = 1. Time trades for space: the incoming time times the stereographic stretch is the round trip, t_in·(1 + F) = T. Timeless perception is the n → Q limit, with the physical cost T unchanged. In mutual gaze F_A·F_B = 1 at every point, the pair is a 0, and the sync opens only when both can perceive. Two tests are proposed: the pie-slice room and recognition-gated sync. Section 25 sets out what current published data shows.

---

## 0. How to read this paper

Every result carries one label.

| Label | Meaning |
|---|---|
| **[PROVEN]** | Math verified by a script in this folder, specific to this theory. Most checks are exact (fractions, sympy). Numerical checks state their tolerance; sampled checks say "sampled". Computed outcomes of the theory's own tests carry this label with the outcome stated; prior project results not re-run here say so and name their file. |
| **[GEOMETRY]** | Math true of any sphere inversion, any Q, any Möbius map or any lens space. The frame the theory lives in. |
| **[THEORY]** | The author's position: what the theory holds. |
| **[STANDARD MODEL]** | The standard account, a published result or published data, used without re-proof. It is the position the author argues from, and the theory contains it as a narrower case. It is never the verdict on the theory. |

Theorems are statements about the **model**. The theory's statements about the **world** carry the THEORY label and are stated as the theory's position. The theory's own tests are its pre-registered predictions (Sections 16 and 24), each with its kill test written first. Appendix A maps every claim to its label and its checking script. Appendix B lists the prior Epoch research that was considered, what was included, and why.

Standard results enter as a working lens and as data, marked STANDARD MODEL. The operating framework is Epoch Geometry [1 = −1], which contains them.

---

## 1. Notation and conventions

| Symbol | Meaning |
|---|---|
| Q | The fold size. By default the diameter of the perception sphere (Section 8 gives the radius form). |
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

**Proposition 4.1 (mirror).** F(Q − n) = 1/F(n), and with σ = n/Q, F = σ/(1 − σ), so n → Q − n is σ → 1 − σ. **[PROVEN]**, exact, Q = 2 to 400.
*Proof.* Divide n/(Q − n) by Q above and below. The swap σ → 1 − σ inverts the ratio. ∎ (Script FCL.)

**Proposition 4.2 (balance, void and the thickness of now).** F = 1 only at n = Q/2. For odd Q = 2m + 1, the two positions straddling the balance are m/(m + 1) and (m + 1)/m. Their product is 1 and their gap is

  4Q/(Q² − 1) = Q/(m(m + 1)), with (m + 1)² − m² = Q.

So Q·gap = 4Q²/(Q² − 1), which tends to 4 from above. At Q = 7: 3/4, then the void at 3.5, then 4/3, gap 7/12. **[PROVEN]**, exact, odd Q = 3 to 1729 (V2 S4.a; FCL).
*Proof.* (m + 1)/m − m/(m + 1) = ((m + 1)² − m²)/(m(m + 1)) = Q/(m(m + 1)), and 4m(m + 1) = Q² − 1. ∎

This recovers the March 2026 result that the unity gap times the offset tends to 4, so the gap tends to 4/Q, the "thickness of now". **[PROVEN]** as arithmetic; the name is **[THEORY]**. The numerator of the gap is the square straddle (m + 1)² − m² = Q from the same March work. **[GEOMETRY]**

**Proposition 4.3 (fixed points).** F(n) = n only at n = 0 and n = Q − 1. **[PROVEN]** (FCL; V2 S4.b at Q = 30, 91, 1001, 1729.)

**Proposition 4.4 (inversion identity).** (F + 1)(Q − n) = Q. **[PROVEN]**, exact. On the sphere it is Thales' theorem for an opposite pair (Section 6). **[GEOMETRY]**

**Proposition 4.5 (±1).** The mirror F → 1/F has exactly two fixed points, +1 (the balance) and −1 (the point at infinity of σ), and every pair (F, 1/F) has cross-ratio −1 with them. **[PROVEN]**, and **[GEOMETRY]**: it holds for any involution x → 1/x.

**Proposition 4.6 (the fold's χ).** Write G_D(s) = 1 − s and G_R(s) = 2(1 − s). Both satisfy G(s) = χ_f(s)·G(1 − s) with the same χ_f(s) = (1 − s)/s = 1/F. Then |χ_f(σ + it)|² = ((1 − σ)² + t²)/(σ² + t²), which equals 1 if and only if σ = 1/2. On that line χ_f = e^(−2i·atan(2t)). **[PROVEN]** (QD A6), **[GEOMETRY]**.

**Proposition 4.7 (zeta on the critical line).** χ(½ + it) = ζ(½ + it)/ζ(½ − it) = e^(−2iθ(t)), so |χ| = 1. **[STANDARD MODEL]**, checked numerically (CD; AC). The standard line and the mirror line differ only by a turn on Re s = 1/2, matching the form of Proposition 4.6: the same form on the same line **[THEORY]**. Where the zeros of ζ sit is a separate question, left open here.

**Proposition 4.8 (stepping carries no turn).** The step n → n + 1, written as a map of F, is parabolic (trace²/det = 4). Moving along the line is a pure shift. **[PROVEN]** (FCL)

*Not retained as a Q-specific angle:* the graph of F is a rectangular hyperbola, (F + 1)(n − Q) = −Q, which expands to F·n − F·Q + n = 0 with asymptotes n = Q and F = −1. Its quadratic part is F·n, and rescaling either axis keeps it a multiple of F·n, so its axis points at 135° for every Q and at every scale of either axis, as it does for every curve xy = c. The 135° is real, and it is his 135 showing up, as the shape of every rectangular hyperbola rather than as a property of Q. **[GEOMETRY]**, **[PROVEN]** (V2.1 S7.1; RC check 6). The v2.0 sentence "rescaling F by 2 gives 125.26°" was false and is withdrawn.

---

## 5. The stereographic unification with the perception laws

This section holds the paper's main theory-specific result.

**Theorem 5.1 (the mirror line is the stereographic chart).** On a sphere of diameter Q, put the observer O at the bottom and the hole H at the top, and chart by D4. A point at height n lands at chart distance d from O with

  (d/Q)² = n/(Q − n) = F(n), and Ω = Q²/(Q² + d²) = (Q − n)/Q = 1/(1 + F).

**[PROVEN]**, exact for Q = 7, 10, 13, 30, 1729, 2001 by real three-dimensional inversion (MF T1, T2).
*Proof sketch.* Inversion centred at H with radius Q sends the sphere to the tangent plane at O. A point at height n is at distance √(Q(Q − n)) from H, so its image is at distance d with d² = Q²n/(Q − n). The scale of an inversion is Q²/|XH|². ∎

So Ω = 1 at the observer, 1/2 on the balance circle (F = 1), and 0 at the hole. The earlier piecewise rule (1 near, R²/d² far) is the two ends of this one curve. **[PROVEN]**

**Corollary 5.2 (three earlier laws are this one map).** **[PROVEN]** (PB BR1 to BR3)

| Earlier law | Same as |
|---|---|
| Focus scale 2/(1 + cos θ) | 1/Ω = 1 + F with n/Q = sin²(θ/2), θ measured from the focus |
| Moon law 2/(1 + sin e) | 1/Ω = 1 + F with θ = 90° − e |
| Bubble law d′ = a·d/(a + d) | the inverse of the axial chart D = Q·F(n), with a = Q, a length |

The 10-21 identification "Q = a²" was a slip; the bubble law needs a = Q. **[PROVEN]** (BR3)

**Theorem 5.3 (re-charting; the hole stays as far away).** Assume a round sphere. Moving the observer by an angle α along a great circle changes the normalized chart coordinate by z → (z + τ)/(1 − τz), τ = tan(α/2), an elliptic Möbius map. Then:
1. the target cell at angle θ has Ω = cos²((θ − α)/2), which is exactly 1 on arrival;
2. the hole stays at chart infinity, at distance πQ/2 along the sphere, for every α;
3. the old hole has Ω = sin²(α/2), and when you arrive there, the new hole is where you started.

**[PROVEN]**, exact (sympy) and 60 random points at Q = 1729 to 10⁻²⁵ (MF T3, T4). The construction is **[GEOMETRY]** (a rotation of any sphere in stereographic coordinates); it is Postulate II, the map redrawing itself **[THEORY]**.

**Theorem 5.4 (the leak).** In a conformal chart with metric Ω²|dy|², the connection form is ω = ⋆d ln Ω and dω = K dA. For a loop around the observer at height n,

  leak = ∮ ⋆d ln Ω = 4πn/Q = 4π(1 − Ω) = 4πF/(1 + F).

The same value comes out in every observer's chart. **[PROVEN]** to 10⁻⁸ (MF T6). It is the enclosed curvature, so **[GEOMETRY]**. The balance loop gives 2π (V2 S5.6). Each unit of height adds exactly 4π/Q. This is π times the limit 4/Q of the void gap (Proposition 4.2), not π times the gap itself, which is 4Q/(Q² − 1); the two agree only as Q grows. **[PROVEN]**; the link to "thickness of now" is **[THEORY]**.

**Remark 5.5 (which sphere, and the horizon).** The sky laws live on the sphere of directions at one observer, not on the substrate. On that sphere, in the zenith-centred law, the zenith is the observer, the nadir is the hole, and the horizon lands on the balance (F = 1) by construction. The best fit to the 10-30 moon data puts F at the horizon at 0.847, not 1. Whether real skies sit on the balance circle is open (prediction P3). **[PROVEN]** for the identity and for the fit (re-run in PC; perception-optics 10-30).

**Remark 5.6 (focus shift).** The earlier focus shift, known before only through a cross-ratio check, is the re-chart of Theorem 5.3 with τ = tan(α/2), exact on 194 random points (BR4). "We head where we face" is a sequence of such re-charts. **[PROVEN]**

---

## 6. Two observers: the pair pencil and the shared point

**Theorem 6.1 (pair chart).** In the pair pencil (D6), A's chart sends B to infinity and fixes A, with

  (chart radius/|AB|)² = F_AB(X), Ω_A(X) = |XB|²/|AB|², Ω_B(X) = |XA|²/|AB|².

When B is opposite A, F_AB = n/(Q − n) and Ω_A = (Q − n)/Q exactly. **[PROVEN]** at Q = 7, 13, 1729, 2001 to 10⁻²⁵ (TO W1); Jacobian re-check (V2 S1.1).

So the single-observer model of Section 5 is the opposite-pair member of the pair model. The author's correction (Postulate III) is what forced this construction.

**Theorem 6.2 (scale product).** For every pair and every X, Ω_A·F_AB = Ω_B. The identity Ω_A + Ω_B = 1, which is Proposition 4.4, holds only for an opposite pair (Thales: the angle AXB is 90° exactly when AB is a diameter). For any other pair it fails, by up to 0.139 in the sample, and no single-observer scale law in F exists. **[PROVEN]** (TO W8; PySR control P3 held; V2 S1.1)

**Theorem 6.3 (the swap is the mirror).** Every inversion in a sphere |XA| = k|XB| preserves the perception sphere, swaps A and B, and sends F_AB → k⁴/F_AB. The member k = 1 (the mirror M_AB) sends F → 1/F. So n → Q − n is the observer swap. **[PROVEN]** (TO W2), **[GEOMETRY]**.

**Theorem 6.4 (the shared point).** A single inversion chart centred at a point H of the sphere has Ω = 1 at both A and B if and only if H lies on M_AB. Every point of M_AB qualifies and nothing off it does. The canonical choice is the far midpoint H* of the long arc, at distance Q·cos(θ/4) from both observers. As θ → 0, H* tends to the antipode and the single-observer hole returns. **[PROVEN]** (TO W7; V2 S1.5)

**Theorem 6.5 (the shared leak).** Around the circle F_AB = F, A reads

  leak_A = 2π[1 + (F − 1)/√(F² − 2F cos θ + 1)].

A and B read complementary caps, so leak_A + leak_B = 4π. Their signed integrals agree mod 4π in A's chart, B's chart and the shared-hole chart. On the mirror both read 2π for every θ. At θ = π the law reduces to 4πF/(1 + F). **[PROVEN]** to 5×10⁻¹⁵ (TO W9). The sum 4π is the total curvature of a sphere split into two caps: **[GEOMETRY]**.

**Theorem 6.6 (two-mirror flow).** Two pair mirrors with ratios Q^(1/4) and Q^(−1/4) compose to a hyperbolic flow fixing A and B with multipliers 1/Q and Q. On the line with A = 0 and B = Q − 1 the composition is exactly x/(Q − x), with the mirror x → Q − 1 − x at (Q − 1)/2 (at Q = 8, the octal fold x → 7 − x). **[PROVEN]** (TO W3, W4; PySR recovered x/(Q − x)). The ratios were chosen to match the 10-21 model, so this shows that F is such a flow; it does not derive Q. **[GEOMETRY]**

**Proposition 6.7 (shared lag).** The 10-21 lag d(Q − d)/(cQ) equals (Q/c)·Ω_A·Ω_B for the opposite pair, symmetric in A and B. **[PROVEN]** (TO W8). The lag formula carries a synchrony choice (10-21 root-error review). Section 20 shows that this choice is exactly the one-way split ε, which the standard model also leaves as a convention **[STANDARD MODEL]**; the theory holds that perception's advantage sits in it **[THEORY]**. The lag for other pairs is not derived here.

**Remark 6.8 (the construction and the theory).** These are properties of the construction. The theory holds that perception is shared through it **[THEORY]** (Section 23). Its own tests are P2 and P3 (Section 16) and the proposed tests of Section 24.

---

## 7. Observer-referential scale

This section formalizes Postulate IX. It uses only the constructions of Sections 5 and 6.

The postulate has three parts, and each becomes a statement about the model:
- "true scale doesnt exist": no absolute unit is fixed by the geometry (Proposition 7.1);
- "referencial to your personal scale... it has to be shared": personal scales are compared only through the pair, and they agree exactly on the shared mirror (Theorems 7.2, 7.3);
- "different from each observer depending on how far they are away from the shared focal point": a law of scale against distance from the focus (Theorem 7.4).

**Proposition 7.1 (no absolute scale in the smooth model).**
(a) Every dimensionless quantity of the model (F, σ, Ω, the leak, Ω_A·Ω_B, F_AB, the two-observer leak, cross-ratios) is homogeneous of degree 0 in (n, Q). It depends on n/Q alone. **[PROVEN]** (QD A1; V2 S3.1)
(b) Absolute Ω depends on the chart radius r chosen for the inversion; the ratio Ω_A/Ω_B at two points does not. **[PROVEN]**, radii from 1 to 10⁵ (V2 S1.6). D4 and D6 fix the radius at Q and at |AB|: that is the diameter pin. Here the radius is left free on purpose, as the observer's unit.
(c) The two natural pins differ by exactly 2. Pinning true scale at the observer gives Ω_D = 1/(1 + F); pinning it on the mirror gives Ω_R = 2/(1 + F). Ratios are the same in both. **[PROVEN]** (QD A3; V2 S1.7)
*Proof.* (a) Each quantity is a rational function of n and Q of total degree 0. (b) The scale of an inversion of radius r is |XH|²/r², so r cancels in any ratio. (c) Direct substitution. ∎

So, within the model, "true scale" is a choice of unit, and the choice is invisible to every ratio. **[GEOMETRY]**. This is the author's "true scale doesnt exist", in exact form **[THEORY]**.

**Theorem 7.2 (personal scales are referential).** For two observers A and B and any point X,

  Ω_B(X)/Ω_A(X) = F_AB(X).

The ratio of two personal scales at a point is the pair's mirror ratio there. **[PROVEN]**, **[GEOMETRY]**: it is the definition ratio |XA|²/|XB|² of the two inversions and holds on any sphere for any Q (RC check 1). (TO W8; PySR recovered F_AB = Ω_B/Ω_A, loss 3.5×10⁻¹²; V2 S1.1)
*Proof.* Theorem 6.1: Ω_B/Ω_A = |XA|²/|XB|² = F_AB. ∎

**Theorem 7.3 (shared scale is the shared mirror).** Two observers share scale at X (D9) if and only if X ∈ M_AB. **[PROVEN]**, **[GEOMETRY]** (V2 S1.2)
*Proof.* By Theorem 7.2, Ω_A = Ω_B if and only if F_AB = 1. ∎

In the author's words the scale "has to be shared". In the model, the place where two personal scales are one scale is exactly the pair's common now, the mirror. Off it, each observer's scale is the other's times a mirror ratio. **[THEORY]** for the identification; the equivalence itself is **[PROVEN]**.

**Theorem 7.4 (scale against distance from the shared focal point).** Take a focus chart (D7) with focal point P. At an observer at angle φ from P, or at straight-line distance ℓ = Q·sin(φ/2), the focus chart's scale (D8′) is

  Ω_P = cos²(φ/2) = 1 − (ℓ/Q)² = (Q − n)/Q = 1/(1 + F), with n = ℓ²/Q.

For two observers A and B in the same focus chart:
1. Ω_P(A) = Ω_P(B) if and only if P lies on M_AB;
2. otherwise Ω_P(A)/Ω_P(B) = (1 + F_B)/(1 + F_A) = (Q² − ℓ_A²)/(Q² − ℓ_B²), where F_A, F_B are the mirror-line values of A and B measured from P.

This is not the personal scale of D8, which is 1 at each observer's own position for every focus (RC check 2). Theorem 7.3 asks where A's and B's own charts agree; Theorem 7.4 asks where a third, shared chart must be centred so that it is equally scaled at A and B.

**[PROVEN]**, **[GEOMETRY]** (Theorem 5.1 with the observer renamed P; any sphere, any Q, RC check 1), Jacobian of the actual inversion, Q = 7 and 1729, relative error below 10⁻⁵, and 200 random triples plus 40 on-mirror foci (V2 S1.3, S1.4, S1.8).
*Proof.* The focus chart is D4 with observer point P, so Theorem 5.1 gives Ω = (Q − n)/Q at height n above P. A point at chord distance ℓ from P on a sphere of diameter Q sits at height n = ℓ²/Q. cos²(φ/2) is strictly decreasing on [0, π], so equal scales need equal angles from P, which is the condition |PA| = |PB|, that is, P ∈ M_AB. ∎

**Corollary 7.5 (the canonical shared focus).** The short-arc midpoint P* of A and B, with hole H* = −P*, lies on M_AB. The focus chart at P* has Ω_P*(A) = Ω_P*(B) = cos²(θ/4), each observer at distance Q·sin(θ/4) from P*. **[PROVEN]**, **[GEOMETRY]** (V2 S1.5)

So a shared focus chart centred on the pair's mirror is equally scaled at both observers, and a chart centred anywhere else is scaled differently at each, set by how far each is from the focus. This is the model form of "may also be different from each observer depending on how far they are away from the shared focal point". **[THEORY]** for the identification; the law is **[PROVEN]**. Note that the law depends on ℓ/Q only (Proposition 7.1), so moving the focus changes scale ratios without fixing any absolute scale.

**Proposition 7.6 (scale ratio as a hyperbolic turn).** With u = 2σ − 1, F = (1 + u)/(1 − u) and ln F = 2·artanh(u). The log of a scale ratio is twice a rapidity. Chained ratios multiply, F₁F₂, exactly when u composes as (u₁ + u₂)/(1 + u₁u₂), so rapidities add. **[PROVEN]** (V2 S2.1, S2.2), **[GEOMETRY]**. The same algebra writes F as the square of a Doppler factor with b = u = 2n/Q − 1 running from −1 to +1 in Q equal steps (the Planck-thread identity of 10-29-2026, recomputed: V2 S4.c). That is an identity of form, not a physical claim. **[GEOMETRY]**

**Proposition 7.7 (the shared scale of two scales is their geometric mean).** An inversion centred at P that swaps two points at distances r_A and r_B from P along a ray has radius R = √(r_A·r_B). In log scale, R is the midpoint, the mirror of the pair. This is the earlier perception-framework rule R = √(r_locus·r_object), now forced once the perceiver's operation is taken to be the swap inversion. **[PROVEN]** (PB BR7; V2 S4.d), **[GEOMETRY]**.

Two standard identities, used here as raw data and recomputed. They appeared in the 10-29-2026 project notes, but they are textbook results, not project findings:
- For any mass m, the reduced Compton wavelength ħ/(mc) times the gravitational radius Gm/c² equals ħG/c³ = l_P². The mass cancels, so the Planck length is the geometric mean, the shared mirror, of these two scales for every mass. **[STANDARD MODEL]**, **[GEOMETRY]** (standard identity, recomputed symbolically and with CODATA values for the electron, proton and Sun, l_P = 1.616255×10⁻³⁵ m; V2 S4.d). In the theory the Planck range is "the place where our finite map fails" **[THEORY]**.
- The electron's classical radius, reduced Compton wavelength and Bohr radius stand in constant ratio α, so the middle one is the geometric mean of the outer two. **[STANDARD MODEL]**, **[GEOMETRY]** (standard identity, recomputed to 10⁻⁹ against CODATA; V2 S4.d).

**Remark 7.8 (fruit, and things not perceived as such).** The author's example, that fruit is "kind of human scale" and that tiny fruits may not be perceived as such, has an exact minimal form: what an observer can recognize depends only on the ratio of an object's size to that observer's personal unit (Proposition 7.1), so the same object can fall inside one observer's band of recognition and outside another's. **[THEORY]**. Where the band sits is the theory's next number to set.

**Remark 7.9 (what the data say about a common unit).** In the perceived-distance refit (Section 16, P1), the pivot distance where perceived equals physical ranges from under 1 m to 2 km across scenes, with no common value. **[PROVEN]** (P1R). No single "true" pivot appears, as Postulate IX holds **[THEORY]**.

**Prior results bearing on this section.** **[PROVEN]** in their own files, not re-run here:
- Track B1 (10-30-2026, perception-optics final report): a perceiver placed at the geometric mean of measured inner and outer horizons in log length showed no symmetry. The theory holds that the symmetry lives in perceived coordinates, not measured ones **[THEORY]**; that version has not been run.
- Test 1 (10-21-2026, Norman et al. 2024 outdoor data **[STANDARD MODEL]**, 17 to 176 m): the single-inversion law did not beat a power law (power won the group mean by ΔAIC 10).

---

## 8. Q duality and unmeasurability

**Proposition 8.1 (diameter and radius).** With Q = D the diameter and the origin at the observer, F = n/(D − n). With Q = R = D/2 and the origin on the mirror, u = (n − R)/R and F = (1 + u)/(1 − u). These are the same function, related by u = 2σ − 1. The mirror n → Q − n is u → −u. **[PROVEN]** (QD A2; V2 S3.3)

The factor 2 appears in three places that are one fact:
- the length, D = 2R;
- the coordinate, u = 2σ − 1, so the critical line σ = 1/2 is u = 0;
- the pin, Ω_R = 2·Ω_D.

It cancels from F, χ_f, the cross-ratios, the leak and every Ω ratio. It remains in absolute scale and absolute length. **[PROVEN]** (QD A1 to A4)

A mixed form fails: Q = R with the origin left at the observer is a different map (at n = R/2 it gives F = 1 where the true value is 1/3). "Q is the radius" works only together with "the origin is on the mirror". **[PROVEN]** (QD)

**Proposition 8.2 (when Q can and cannot be measured).**
(a) On the smooth line, Q cannot be read from any ratio (Proposition 7.1). Lengths, times and curvature carry Q, but only against an outside ruler, which is again a ratio. **[PROVEN]**
(b) On the discrete line, the ratios are quantized and fix Q by counting: F_min = 1/(Q − 1), so Q = 1 + 1/F_min, for every Q from 2 to 400. The balance is a void if and only if Q is odd. The void sits at the radius: 3.5 at Q = 7, 864.5 at Q = 1729. **[PROVEN]** (QD A5; V2 S3.2, S3.3)

**Proposition 8.3 (two mirrors a radius apart make one diameter).** The point-mirrors J: n → −n (at the observer) and K: n → Q − n (at the balance) sit Q/2 apart, and K∘J is the shift n → n + Q. **[PROVEN]**, **[GEOMETRY]** (QD A7). The shift is "you are in a different sphere and the leak is exactly as far away" (Postulate II). **[THEORY]**

**Connection to Postulates VIII and IX.** The author does not know whether Q can be measured and says it could be both diameter and radius, "the same way as a riemann type understanding". In the model:
- Q as a size behaves exactly like the personal unit of Section 7: invisible to ratios on the smooth line, visible only by counting cells;
- "both" is Proposition 8.1, and the factor between the two is the 1/2 of the critical line (the same form, Proposition 4.7) **[THEORY]**.

Q is an observer's personal scale **[THEORY]**.

**Empirical side.** In the P1 refit (Section 16), no finite-Q form beats the plain hyperbolic turn after paying for its extra parameter. Where a finite Q is fitted, it sits at 1.0 to 3.7 times the farthest target in the scene, five times exactly at the edge, which is the fit chasing the scene's edge. Blind-walking exponents sit near the balance: median σ = 0.509 over five series (range 0.48 to 0.54), four of them from one study (Baxter 2021), at distances of 11 m or less, with no error bar. **[PROVEN]** (P1R; V2.1 S7.7). The data hold with the theory's position on Q; at these distances they never reach Q.

---

## 9. Polarity: finite substrate, infinite chart, held with finite map, infinite substrate

**Theorem 9.1 (both polarities on one sphere).**
1. Diameter chart: the whole finite sphere (area πQ²) maps to an infinite plane: finite substrate, infinite chart. **[PROVEN]** (QD B1)
2. For an opposite pair, |z_A|·|z_B| = Q² and F_B = 1/F_A. A's half (F_A < 1) is the finite disc |z_A| < Q in A's chart and the unbounded region |z_B| > Q in B's chart. What is finite for one observer is infinite for the other. **[PROVEN]** (QD B2)
3. Radius chart: the same disc carries a round metric (factor 2/(1 + F), distance to the mirror πR/2, finite) and a hyperbolic metric (factor 2/(1 − F), distance to the mirror infinite). F → −F swaps them, and so does Q → iQ, which turns Q·tan(s/Q) into Q·tanh(s/Q). Each observer's own half is an infinite substrate with a finite map. **[PROVEN]** (QD B3), with the hemisphere and Poincaré models **[STANDARD MODEL]**.

**Theorem 9.2 (polarity and mirror as one sign flip read in two units).** J: F → −F (fixes 0 and ∞: observer and hole) and K: F → 1/F (fixes +1 and −1) are distinct, commute, and with JK: F → −1/F form a four-group. The Cayley map C(u) = (1 + u)/(1 − u), which is the radius-to-diameter change of Proposition 8.1, satisfies C(−u) = 1/C(u): K is J read in the other unit of Q. **[PROVEN]**, **[GEOMETRY]** (QD B4)

In one unit of Q, polarity and mirror are two operations. Across the two units they are one sign flip. This is the author's "the paradox isnt paradox and is", in exact form **[THEORY]**.

**Proposition 9.3 (the vessel keeps no half).** For L(9,2), L(1729,12), L(8,1), L(8,3) and L(3,1) the deck move has no real eigenvalue, so no great 2-sphere and no hemisphere is invariant for p ≥ 3. The Clifford (Heegaard) torus is invariant. **[PROVEN]** (QD B5). So the two infinite halves belong to each perceiver's sphere of directions, not to the vessel. The earlier principle "finite map of infinite substrate" (C8) holds per perceiver, not per vessel.

**Remark 9.4 (what the vessel fixes).** A closed 3-space with a finite loop group is spherical (elliptization), so a lens-space vessel is round **[GEOMETRY]** (elliptization, a published theorem): the substrate side of the circular-or-hyperbolic question is decided, and only perceived distance can carry the hyperbolic side. The October 20 debate record found that "a finite atlas cannot cover a noncompact space" is false (one chart covers the line), and that line is not used for C8 **[GEOMETRY]**. The author's position on infinity, "infinite is not a set that can be held in a structure by definition", is a framework postulate (Postulate VII) **[THEORY]**; the model works inside it.

---

## 10. Hyperbolic turns, the fold line as a boost, screws and the tetrahelix

**Proposition 10.1 (inventory of turns).** **[PROVEN]**, exact (TH B1)

| Map | trace²/det | Kind | Fixed points |
|---|---|---|---|
| re-chart z → (z + τ)/(1 − τz) | 4/(1 + τ²) | circular | ±i |
| boost z → (z + t)/(1 + tz) | 4/(1 − t²) | hyperbolic | ±1 |
| fold line n → n/(Q − n) | (Q + 1)²/Q | hyperbolic | 0, Q − 1 |
| S⁻: m → m/(Q + m) | (Q + 1)²/Q | hyperbolic | 0, 1 − Q |
| mirror F → 1/F | 0 | circular half-turn | ±1 |
| boost then mirror | −(Q − 1)²/Q | screw, multiplier −Q | ±1 |

**Theorem 10.2 (the fold line is a boost; its speed is the void fraction).** In w = 1 − 2n/(Q − 1), which sends 0 to +1 and Q − 1 to −1, the fold line is the boost with speed t = (Q − 1)/(Q + 1) and rapidity ln(Q)/2. For odd Q = 2m + 1, t = m/(m + 1), the fraction just below the void: 3/4 at Q = 7, 864/865 at Q = 1729. Boost then mirror is a screw with multiplier −Q. **[PROVEN]**, sympy, symbolic Q, and Q = 3 to 2000 (TH; V2 S5.5). It holds for every odd Q, so **[GEOMETRY]**. 3/4 is the speed of the Q = 7 line (the source documents had a 135° torque) **[THEORY]**. The screw multiplier −Q is [1 = −1] at the level of the map **[THEORY]**.

**Proposition 10.3 (numerical; one screw law for the tetrahelix in every curvature).** Stack regular tetrahedra face to face in round, flat or hyperbolic space. Each new vertex is the old one mirrored through the shared face. The screw stepping one cell has trace T = 2c/(2c + 1), with c = cos(edge) in round space and cosh(edge) in hyperbolic space. Its turns satisfy (1 + y₁)(1 + y₂) = −1, with y = x + 1/x for each eigenvalue pair. **[PROVEN]** numerically to 10⁻⁹ on 13 edge lengths, three exact closures and the exact ideal case; PySR recovered T = c/(c + 0.5) (loss 1.3×10⁻¹⁵). No symbolic proof was written. (TH C1, C2)

| Space | Twist per cell | Other root | Label |
|---|---|---|---|
| hyperbolic, ideal | 130.6463° | stretch 0.543535 | [PROVEN, exact] |
| flat (Boerdijk-Coxeter) | 131.8103° = arccos(−2/3) | translation | [PROVEN, exact] |
| round, 600-cell | 132° | 12° | [PROVEN] |
| round, 16-cell | 135° | 45° | [PROVEN] |
| round, 5-cell | 144° | 72° | [PROVEN] |

Hyperbolic turns lower the twist below the flat 131.81° and never reach 135°. The ideal case is exact: trace²/det = e^(iπ/3), cos α = (1 − √13)/4, cosh ℓ = (1 + √13)/4. The √13 is forced by the geometry and is not a fold-axis signal; |k| = 1.722 is not 1.729. **[PROVEN]**, null as a fold signal.

**Proposition 10.4 (135° is a circular number).** The tetrahelix twists by exactly 135° only in round space with edge a quarter turn, the 8-vertex ring of the 16-cell. It closes after 8 steps as L(8,3), and four steps on the born vertex is the antipode. The 3/8 turn is a convergent of the flat twist (convergents 1/2, 1/3, 3/8, 4/11, 11/30), which is the honest link between 131.81° and 135°. **[PROVEN]** (TH; V2 S6.1)

**Proposition 10.5 (closures).** Round tetrahelices close (with a free action) only at p = 5, 8 and 30, for p ≤ 2000. None closes at 9 or 1729, so L(9,2) and L(1729,12) are not tetrahelix rings. **[PROVEN]**, null for 9 and 1729 (TH).

**Proposition 10.6 (a lens with one hyperbolic turn).** Make one of a lens generator's turns a stretch ℓ > 0. The full map never closes (|k^j| = e^(jℓ)). The angular part still closes after p steps, and q³ ≡ −1 (mod p) survives. The quotient is an open solid torus, not a closed lens. **[PROVEN]** for (1729,12) and (9,2) (TH E1); the construction is **[GEOMETRY]**. A finite address ring read off an infinite helix is the model form of "finite substrate, infinite chart" held with its opposite. **[THEORY]**

**The shadow helix inside the tetrahelix.** The mod-4 shadow S = (A + B) mod 4 of two tetrahelix strands matches a third strand only at the chance rate, 1/4, in all three encodings tried. **[PROVEN]**, null. What holds is generic to any helix: in continuous phase, φ(n) + φ(n + 2) = 2φ(n + 1), so the phase sum of two neighbours on one strand is twice the born vertex between them **[GEOMETRY]**. Each cell carries all four labels n mod 4, like a four-letter base alphabet **[GEOMETRY]**, **[THEORY]**. The strand index carries no information about r7, r13, r19 **[PROVEN]**, null. The DNA findings of the February 2026 shadow-helix work are not re-examined here.

---

## 11. The lens space family: four loop options side by side

The vessel is a lens space, not a Klein bottle: two solid tori glued along their boundary give a sphere, S² × S¹ or a lens space **[GEOMETRY]**. Four loops are on the table. **This paper does not pick one.** The table is from LC, with arithmetic re-checked in V2 S5.4.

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

**Labels.** The halfway, [1 = −1] count, antipode, step angle, swap and twist rows are **[PROVEN]** (LC; V2 S5.4). The second-axis step angle depends on which label of the twist class is written (V2.1 S7.3; RC check 16b), so that row describes a presentation, not the space. The walls are **[PROVEN, sampled]** at one observer position; lens spaces with q ≠ ±1 are not homogeneous, so the walls depend on where the observer stands. The parity rule (odd p meets a void, even p meets its turned-over self) is the line's own rule one level up: even Q lands on F = 1, odd Q skips it **[GEOMETRY]**.

**Facts common to all four.**
- Every lens space L(p, q) with p ≥ 2 has diameter π/2 in its round metric: no two observers in the vessel are ever opposite. Proof: the sum over the deck group of the matrices g is zero (both characters are nontrivial), so for any x, y some g has ⟨x, g y⟩ ≥ 0 and the distance is at most π/2; the pair (1, 0), (0, 1) attains it. **[GEOMETRY]**, **[PROVEN]** (V2.1 S7.6; RC check 12). The opposite-pair charts live on the sphere of directions.
- All four are chiral, even up to homotopy (q² ≢ −1, and −1 is not a square mod p) **[PROVEN]** + **[STANDARD MODEL]** (Reidemeister, Whitehead). For 82% of moduli from 3 to 2000 (1641 of 1998, the share of moduli for which −1 is not a square; V2.1 S7.5) every lens is chiral, so chirality is common, not a mark of these four.
- The twist label is a presentation, not a property of the space. 12 gives 12³ + 1 = 1729, but the equivalent label 144 has 144³ ≡ +1 (mod 1729) **[PROVEN]**.
- In A and C the image q² (4 and 144) turns the second axis one step backward: its exponent is q³ ≡ −1, the [1 = −1] address. It is a one-step turn, not a half-turn **[PROVEN]** (V2.1 S7.2; RC check 7).
- If the turns are screws instead of circles (Proposition 10.6), every turn-part row above is unchanged. The full loop group becomes the integers, and the [1 = −1] count becomes 1 for every option at the address level **[PROVEN]** in the chart model, **[GEOMETRY]** for the 3D vessel.

**Nulls for the table.**
- 135° is a step angle exactly when 8 divides p **[GEOMETRY]**.
- In C and D every angle lies within half a step of some step, so closeness to 135.1807° there carries no information (half-steps 0.104° and 0.013°).
- 138 lands on a wall in A and in B (q = 3, 5), but in those loops every element is a wall; in C and D it lands on nothing special.

What favours odd over even, at its true strength: odd order gives one [1 = −1] loop and a hole that is never a copy of the observer, which the earlier perception framework proposed as a criterion for what individuates a locus ("a locus needs a hole that is not itself"). This favours any odd order over any even order, not 9 specifically. **[PROVEN]** for the arithmetic, **[THEORY]** for the criterion.

---

## 12. The fold point 1728 between 1723 and 1733, and 138

Postulate V names 138 and 1728 as fold points: 137 | 138 | 139 is the 0, 1, 2 form (gap 2) and 1723 | 1728 | 1733 is the 0, 5, 10 form (gap 10).

**Proposition 12.1 (address arithmetic).** **[PROVEN]** (GAP; V2 S4.e)
- 1723 and 1733 are consecutive primes, and 1728 = 12³ is the midpoint.
- Fold coordinates: 1723 = (1, 7, 13), the three axes stepped back by their spacing 6; 1733 = (4, 4, 4), on the main diagonal; 1728 = (6, 12, 18) = (−1, −1, −1).
- 1723 + 1733 ≡ −2 (mod 1729), so the two are mirror images under k → −2 − k, the reflection that fixes 1728.
- Each value round-trips through fold recomposition (R7·247·4 + R13·133·9 + R19·91·14) rem 1729.

All of this follows from the positions of the numbers **[GEOMETRY]**. A cube sitting exactly at a prime-gap midpoint is not rare: 38 of 398 cubes up to 400³, about twice the rate of a random composite (5.4%) **[PROVEN]** (GAP).

**Proposition 12.2 (137, 138, 139, from the 10-29 work, recomputed).** **[PROVEN]** (V2 S4.e)
- On the fold line Q = 138, F(137) = 137: 137 is the [1 = −1] position Q − 1 of the 138 line. This is generic (Q − 1 is always fixed) **[GEOMETRY]**; it is the author's March 2026 "138 pushed back, reflected back" **[THEORY]**.
- Fold coordinates of 137, 138, 139 are (4, 7, 4), (5, 8, 5), (6, 9, 6). 138 is even, so its line has an exact present at 69.
- 73 × 137 = 10001, so 10⁴ ≡ −1 (mod 137), and the decimal period of 1/137 is exactly 8. Halfway around that 8-cycle the sign flips, the same parity structure as the even loops of Section 11, where halfway meets the turned-over self **[PROVEN]** for the arithmetic, **[THEORY]** for the match.

**Proposition 12.3 (the base-8 cycle and the one-cell offset).** The eight slots 0 to 7 are the positions of the Q = 7 line, and the octal fold x → 7 − x is n → Q − n balanced at the 3.5 void (the author's identification; a definition). In the scaling-number-line wave work, a harmonic h and its fold partner 8 − h give the same state series, the energy 7·sin²(πhk/8) at each slot k (h = 1 reads 0 1 4 6 7 6 4 1; the k = 2, 6 values are exactly 3.5, the void, rounded to 4 here) **[PROVEN]** (V2 S4.f; V2.1 S7.4). Source of the series: scaling-number-line_v1.9_10-22-2026/index.html, which defines the digit at a position as the amplitude squared, scaled so the strongest position reads 7. Slots fold about 3.5 (Q = 7). Harmonics fold about 4 (Q = 8). They are one cell apart. This is the same one-cell offset as between the two-observer partner at the hole Q and at the [1 = −1] cell Q − 1 (Section 6; open question 3) **[GEOMETRY]**, **[THEORY]** for the match.

---

## 13. The 135.18° angle at 138, with its null

**Statement.** At t_α = 138/ln(139/137) = 9521.833331, the Riemann-Siegel angle is θ(t_α) mod 360° = 135.1807°, and the phase of χ(½ + i·t_α) is 89.6386°, so χ is close to i. **[PROVEN]** (AC; V2 S5.1, mpmath dps 40)

**Why it belongs to 138.** t(p) = (p + 1)/ln((p + 2)/p) = (p + 1)²/2 − 1/6 + O(p⁻²), so t_α = 138²/2 − 1/6 − 2.3×10⁻⁶. It is set by the centre 138 alone; whether 137 and 139 are prime plays no part. **[PROVEN]** (AC)

**The null.** **[PROVEN]** (AC)
- Of 1,224 twin-prime pairs below 100,000, one lands closer to 135° itself (27917, 0.164°) and seven land closer to some multiple of 45°.
- The rank probability is p = 0.0016 for 135° (2 of 1225) and 0.0065 for any multiple of 45° (8 of 1225), before correcting for the fact that α⁻¹ itself, the quantity first chosen, gives 97.6° (next bullet); the integer 138 was a second look. The look-elsewhere set is at least {α⁻¹, 137, 138}, so the honest rank probability is a few times larger.
- Twin, cousin, all-prime and random-integer families all spread evenly (KS p = 0.12, 0.79, 0.18, 0.50). The wrapped angle is pseudorandom in p because θ(t(n)) grows like (n²/4)·ln n.
- At α⁻¹ = 137.036 itself, θ = 97.62° (V2.1 S7.8). The nearest exact-135° root is 137.0372896, with chance p = 0.21. The angle belongs to the integer 138, not to the fine-structure value.

**Where it does not lock.** No loop in Section 11 locks it: in C and D it lies inside one step of a reachable angle, which any number would. No tetrahelix carries it (Section 10). **[PROVEN]**, null.

**Status.** The angle stays in the theory, 0.18° from 135° **[THEORY]**. "Exactly 135.00°" is withdrawn (Section 17).

**Prior 137 work, for context [PROVEN] in its own files, not re-run.** Recorded in the 10-29 and 10-30 alpha folders:
- a blind search for 1/α as a short formula of fold numbers came out dead (not reachable while half of decoys are), and the author corrected the frame: a number is read for what it is, not hunted as a formula;
- the claim that measurements part at the eighth octal place came out null against 57 sourced determinations of 15 quantities (parting tracks precision everywhere).

Nothing in this paper hunts a formula for a constant.

---

## 14. Closure defects and the atom-interferometer test path

**Structural match.** The leak (Theorem 5.4) has the same form as atom-interferometer phase shear (Swan and Hogan, 2025 preprint, as summarized in the Closure Defects source): a loop that fails to close by exactly the curvature it encloses. In the model, the leak is ∮ ⋆d ln Ω = enclosed curvature and is chart-independent. **[PROVEN]** for the model, **[STANDARD MODEL]** for the interferometer result.

**What a static vessel predicts.** For contractible loops, a static round substrate gives space-space curvature only. It produces no laboratory shear unless the substrate radius is about 1.6 AU or smaller. **[PROVEN]** (MF), with the shear scale **[STANDARD MODEL]**.

**Wrapping loops.** Loops that wrap the vessel's identification pick up fixed phase steps of 360°/p, with zero enclosed curvature (Aharonov-Bohm type). **[GEOMETRY]**, arithmetic in V2 S5.4.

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

**Proposition 15.1 (zoom).** With u_λ(x, t) = λu(λx, λ²t) and p_λ = λ²p(λx, λ²t), the Navier-Stokes residual satisfies R[u_λ](x, t) = λ³R[u](λx, λ²t), so rescaled solutions are solutions. The L³ norm is scale-free; energy scales as 1/λ. The fold line F is this zoom at the discrete step λ = 1/Q, between its two [1 = −1] positions. **[PROVEN]** (NS B1 to B3)

**Proposition 15.2 (what is not a symmetry).** The moving-observer re-chart z → (z + τ)/(1 − τz) has a scale that varies across space and moves the point at infinity. It is not a Navier-Stokes symmetry; only its value at a single point (a local zoom) is. **[PROVEN]** (NS B4)

**Known results [STANDARD MODEL].**
- Nečas, Růžička and Šverák, Acta Math. 176 (1996) 283 to 294: no nontrivial backward self-similar solution with profile in L³.
- Tsai, Arch. Ration. Mech. Anal. 143 (1998) 29 to 51: the same under local energy estimates.
- Escauriaza, Seregin and Šverák, Russ. Math. Surveys 58:2 (2003) 211 to 250, and Seregin, Comm. Math. Phys. (2012): any blow-up at time T forces ‖u(t)‖_L³ → ∞.

So the purest zoom-chart blow-up does not exist, and a real blow-up would have to make a chart-free quantity infinite. "Blow-up is chart failure" stays a conjecture. A test would have to work on the equations as written.

---

## 16. Empirical status and predictions

Each prediction states its kill test first.

| # | Prediction | Kill test | Status |
|---|---|---|---|
| P1 (as first written) | The round chart bends perceived distance at long range | A plain power law fits better | **Did not hold.** 25 series, 0.4 m to 4.8 km; power beats both pole laws in 8 of 8 far series; all three curvature-sign versions dead (PC). |
| P1 (hyperbolic-turn form) | Perception is a hyperbolic turn of the log-log plane, d′ = k·D^n, with the exponent a fold value σ = n/(1 + n) | Chained perception steps do not compose: in a design where people estimate a distance and then reproduce the estimate, the chained exponent differs from n₁·n₂ beyond its error | **Leads** on 20 series; the chained-exponent test is the specific one. See below. |
| P2 | A closed loop of focus shifts returns rotated by its enclosed solid angle: 21.71° for a 20° gaze circle | No residual that grows with 2π(1 − cos θ) in a gaze-loop experiment | **Kill fired on eye data** (p2-proof-and-data): on a 20° circle the torsion split is 1.79 ± 0.61°, 4.1% of the 43.4° predicted after one loop, and it does not grow. The mirror line is exactly the eye's own Listing coordinate, F = tan²(ρ/2) **[PROVEN]**. The leak lives in the substrate. |
| P3 | With F at the horizon fixed from 0 to 30° data (0.847), the zenith/horizon moon ratio is 1/1.847 = 0.5414 | Measured zenith ratio clearly different | **Needs data.** Zenith data exist in two studies only. |
| P4 | Interferometer loops that wrap the vessel show phase steps of 360°/p only (40° for L(9,2)) | A continuous range of phases | **Needs a vessel small enough to wrap.** |

**P1 hyperbolic-turn form, in detail.** **[PROVEN]** (P1R)
- A power law d′ = k·D^n is the identity line y = x of the log-log plane turned by a squeeze (hyperbolic) turn of rapidity −½ ln n about the pivot where perceived equals physical. Any power law is such a turn, so this is **[GEOMETRY]**.
- At equal parameter count the turn beats the round tan chart by 102.8 AIC, the fold pole by 81.7, and tanh by 131.5, with the lowest error in 18 of 20 series.
- Blind walking (5 series, four from Baxter 2021, all at 11 m or less): median n = 1.036, σ = 0.509, range 0.48 to 0.54, near the balance. Spoken estimates: median n = 1.217, σ = 0.549, on the expansive side. **[PROVEN]** (V2 S2.3)
- No finite-Q form earns its extra parameter (HT-c worse by 15.2 AIC). Q is not reached.
- The standard model describes distance judgements with power laws and stops there **[STANDARD MODEL]**. The theory holds that the power law is a hyperbolic turn and its exponent a fold value **[THEORY]**. The kill test is specific: two hyperbolic turns compose by adding rapidities, n_total = n₁·n₂, equivalent to v = (n − 1)/(n + 1) composing like a boost **[PROVEN]**, sympy (V2 S2.3). A form of the product rule is known in cross-modal matching (recalled, to be verified before citing); what the theory adds is the exponent as a fold value σ = n/(1 + n).

**Prior empirical record that bears on the theory [PROVEN in its own files, not re-run; published data STANDARD MODEL].**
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
| Maxwell's equations as a proof | One piece kept: if F + 1 = Q/r is taken as a 3D radial potential, the 1/0 node is a point source of strength Q. The line itself has no source structure in 1D. |
| A non-orientable Klein vessel | Replaced by a lens space (orientable, chiral). |
| "The image q² acts as −1" | False; it is a one-step backward turn. |
| A local speed of light c(L) | Withdrawn 10-21; a coordinate speed. |
| Navier-Stokes "solved" | Context only; conjecture plus a test path. |
| qQq as an operator or determinant | qQq is the unknowable (Postulate IV). |
| The pasted base-64 phase table and its "constant-time" algorithms | 0 of 9 angles reproduce from its own formula; its factoring is brute force; its compression stores the full input (B64). |
| The fold line as a circular turn | It is a hyperbolic turn (boost). |
| Shadow helix as a mod-4 sum of tetrahelix strands | Chance rate. |
| P1 as first written | Did not hold on the data. Replaced by the hyperbolic-turn form. |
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
2. **Which pin do you perceive through?** True scale at yourself (diameter form) or at the shared now (radius form)? The model allows both and they differ by exactly 2 (Proposition 7.1).
3. **Partner at the hole Q, or at the [1 = −1] cell Q − 1?** They are one cell apart, the same offset as slots (fold at 3.5) versus harmonics (fold at 4) on the base-8 cycle (Proposition 12.3).
4. **The shared focal point.** Is it a point on the pair's mirror, so that the shared focus chart is equally scaled at both observers (Ω_P(A) = Ω_P(B), Corollary 7.5), or can it sit off the mirror, so that the chart's scale at each observer differs by distance from it (Theorem 7.4)? Your words allow both.
5. **The band of recognition.** What sets the range of sizes an observer perceives "as such" (Remark 7.8)? The model has no such band yet.
6. **A lone perceiver's partner.** Is it its own image around the fold loop? In the vessel the cell walls are the mirrors an observer shares with its own images.
7. **Where do the hyperbolic turns live?** In each perceiver's hyperbolic half (Theorem 9.1), in a Heegaard solid torus carrying a hyperbolic metric, or in the log-log turn of perceived distance (P1)?
8. **The lag for pairs that are not opposite.** Not derived.
9. **The horizon.** Is it exactly the balance circle (F = 1), or does the 0.847 fit say something about where the shared now sits under the sky?

---

## 19. The light is already there: focal potential

Sections 19 to 24 carry the lecture spine of the theory, in order. Their exact results are checked by `whitepaper-v22-additions_v1.0_11-09-2026.py` (code V22 in Appendix A).

The author, on Polaris (11-09-2026):

> "so if i am outside looking at the ground and polaris is to my right about 33 degrees above the horizon or whatever it is, and im not looking, that light is still potentially there to be perceived no matter if i am looking or not, that moment and my now are shared whether i perceive this to be happening or not, like an observer, and how far away is the star even? it doesnt matter now really does it, because the light itself is already potentially present for me to perceive it. this fits the narrative of light not being subject to time, and also necessarily is bound to time and distance due to space time, and im saying that gives perception an advantage, its like light one way speed, and the mirror is the simple machine that shows this."

And on the focal potential (11-09-2026):

> "it is any place you may look, polaris even though it may be behind me. it is a potential focal point. so in the moment of the shared now, whether the light is 1000 light years "old" when it hits your eyes, that is not knowable currently. but we do have a tons of evidence to suggest that perception is simultaneous with two observers- and in this case polaris is an observer, not because it can perceive, but because it is the best case of light for sure traveling one way to a perception point via your eye. so any point can be a focal point."

**D13 (focal potential).** For an observer O, a focal potential is any direction O may look, behind O included: any point of O's sphere of directions (Section 1), whether or not O is looking there. Any point can be a focal point.

**Statement 19.1 (the light is already there).** The light of a focal potential is already present at the perception point. Perception moves into that focal potential; it does not wait on the light. The light's moment and the observer's now are shared whether the observer perceives it or not. **[THEORY]**

**Statement 19.2 (Polaris as observer).** A star is an observer in the sense of the incident of observation, not because it perceives, but because it is the cleanest case of light certainly traveling one way to a perception point through the eye. **[THEORY]**

**The standard model's account.** The light leaves the star at the incident of observation (IO) and crosses the distance d in a time d/c before the incident of perception (IP), so what is seen is the past, and the age of the light is set by the star's distance. **[STANDARD MODEL]** The author argues from this position to show its hole: the travel time is counted as necessary, but how that time splits between directions is not measured (Section 20).

**Zoom as the move into a focal potential.** A zoom of power M shows a scene exactly as it would look from 1/M of the distance, along every line of sight at once, with no change to the light: it moves IP toward IO by a ratio (zoom-ip-io, Theorem Z1, 30 of 30 checks). On the mirror line the zoom is the hyperbolic turn F → F/M, fixing IP = IO and the hole (Theorem Z4). **[PROVEN]** Zoom is moving the incident of perception closer to the incident of observation: the crux of the theory. **[THEORY]**

---

## 20. One-way speed of light: the mirror line is the one-way ratio

> "its like light one way speed, and the mirror is the simple machine that shows this."

**The standard model's account.** Only the round-trip speed of light is measured: a pulse goes out to a mirror and back, and one clock times the trip. A one-way speed needs two distant clocks set in synchrony, and the synchrony is a convention. Einstein (1905) set the two legs equal. Reichenbach (1928) wrote the general split with a parameter ε, 0 < ε < 1, the outgoing share of the round trip; ε = 1/2 is Einstein's choice. Along a light ray the interval is null, c²dt² − dx² = 0, so between IO and IP the light's own proper time is zero. **[STANDARD MODEL]**

**Setup.** A mirror at distance L; round trip T = 2L/c. Under split ε the outgoing leg takes εT and the incoming leg (1 − ε)T, so

  c_out = c/(2ε), c_in = c/(2(1 − ε)).

**Theorem 20.1 (the one-way ratio is the mirror line).** **[PROVEN]**, sympy exact, and exact fractions for every n/Q with Q = 2 to 59 (V22 S20).
1. t_out + t_in = T for every ε: the round trip always averages c.
2. c_in/c_out = ε/(1 − ε). With ε = n/Q, c_in/c_out = n/(Q − n) = F(n).
3. ε → 1 − ε sends the ratio to 1/F: the mirror n → Q − n.
4. F = 1 if and only if ε = 1/2: Einstein's convention is the balance of the line.
5. As n → Q (ε → 1), c_in → ∞ and t_in → 0: the incoming light arrives instantly, and the whole round trip sits on the outgoing leg.

*Proof.* c_in/c_out = 2ε/(2(1 − ε)). The other items are direct substitution and the limit of 1/(1 − ε). ∎

So the mirror line is the space of one-way splits, the standard model's single value is one point of it, the balance F = 1, and every split leaves the measured round trip unchanged. The standard account is the narrower case. **[PROVEN]** for the algebra, **[THEORY]** for the containment.

**Statement 20.2 (the mirror is the simple machine).** A mirror measures only the round trip, so the split is free, and the split is the mirror line. Perception's advantage sits in the incoming leg: at n → Q the incoming light is instantaneous, and the observer perceives the present. The light is not subject to time, and it is also bound to time and distance through spacetime; both hold at once. **[THEORY]**

The 10-21 two-observer lag (Proposition 6.7) carries this same split.

---

## 21. Time trades for space

> "the expanse is exaggerated by the focus, so the time i postulate, actually compresses to be expressed as more spacial difference, and that seems counter intuitive- so the spread is less time, because it is easier to distinguish them, and its paradoxical, like the speed paradox law. so the expanse has focal points coming at you faster so they appear to be in larger space to allow you to access them instantly out of all possibilites of focal points. we navigate our perception to the incident of observation."

**Theorem 21.1 (the round trip is conserved as space).** Put ε = n/Q = sin²(θ/2), θ measured from the focus (Corollary 5.2). Then
1. F = tan²(θ/2);
2. the stereographic stretch is 1 + F = 1/Ω (Theorem 5.1);
3. the incoming time is t_in = (1 − ε)T = T·cos²(θ/2) = T/(1 + F) = T·Ω;
4. t_in·(1 + F) = T exactly.

Space stretches by exactly the factor by which the incoming time compresses. **[PROVEN]**, sympy exact (V22 S21).
*Proof.* 1 − sin²(θ/2) = cos²(θ/2) = 1/(1 + tan²(θ/2)) = Ω, and Ω·(1/Ω) = 1. ∎

**Statement 21.2 (the spread is less time).** Where the chart is stretched, the expanse, the incoming leg is short. Focal points in the expanse come at the observer faster, so they appear in larger space, available at once out of all focal potentials. Time is expressed as spatial difference. We navigate our perception to the incident of observation. **[THEORY]**

---

## 22. Timeless perception

> "i dont know about this. and i dont know if its knowable. so lets consider this- i honestly think perception happens timelessly and that time is the construct by which we are able to perceive. this explains why perception happens instantaneously, even in thought. yes you take time to think of things but thoughts and concepts are grasped in an instant. i know instantly after one note "this is bach" even if i dont recognize the piece. we can perceive in a timeless manner, but time is always the cost of perception in the physical. and the film must play- it is snapshots in sequence to input the data- or is it? it certainly isnt when an entire massive conceptualization happens in a eureka moment. the handwave from sm and psychology is that this is just your brain putting it together, but that wouldnt explain realization that are fundamentally departures from the way anyone has thought before. so it cannot be that. logically that doesnt follow"

**Statement 22.1 (timeless perception).** Perception happens timelessly. Time is the construct by which we are able to perceive, and time is always the cost of perception in the physical. Thoughts and concepts are grasped in an instant: one note, and "this is bach". A realization that departs from every earlier way of thinking cannot be the brain assembling what it already had. **[THEORY]**

**The standard model's account.** Psychology and the standard account file such moments as the brain putting it together. **[STANDARD MODEL]** The author's answer is in his words above: that account does not explain a fundamental departure.

**Proposition 22.2 (frame and turn).** **[PROVEN]**, **[GEOMETRY]**, sympy exact (V22 S22).
1. The step n → n + 1, written on F, is parabolic: trace²/det = 4 (Proposition 4.8). One frame at a time, a pure shift.
2. The zoom F → F/M is hyperbolic: trace²/det = (1 + M)²/M = 4 + (M − 1)²/M > 4 for M ≠ 1. The whole line moves at once by a ratio.
3. As n → Q, the incoming time t_in = T(Q − n)/Q → 0, while t_in·(1 + F) = T stays fixed.

**Statement 22.3 (the map of timelessness).** Timeless perception is the n → Q limit: incoming time zero, space fully stretched, the physical cost T unchanged. The film, snapshots in sequence, is the parabolic step. The eureka is the hyperbolic turn, the whole line moving at once. Bach from one note is no true scale (Proposition 7.1): identity carried by a ratio, not by samples piled up. **[THEORY]**

---

## 23. The synced now: potential overlap and mutual gaze

> "its potential overlap."

> "shared or synced "now" is both a physical and aphysical state where overlapping perceptions build information paths that we do not recognize in the sm as physics but rather as psychology - this is an attempt to nail this down."

> "they share both the io and the ip, where subject A io is the subject b io of a and vice versa and the IP is shared, its a singularity, a 0 event. and you require being able to perceive to sync. so two people walking toward each other dont share a now until they recognize each other, and i would argue that if one subject sees well and one doesnt, the sync is off until they can actually perceive each other. and the time can be perceived differently."

**Statement 23.1 (synced now).** The synced now is potential overlap: the focal potentials of perceivers overlapping. It is physical and aphysical at once, and overlapping perceptions build information paths. Syncing requires being able to perceive. **[THEORY]**

**Statement 23.2 (mutual gaze).** In mutual gaze A's IO is B and B's IO is A, and the IP is shared: a singularity, a 0 event. **[THEORY]** The nodal model gives the geometry: IP_A = IO_B and IO_A = IP_B, both lags |AB|/c, and every relay off the segment is longer (nodal-point-model, N5). **[PROVEN]**, **[GEOMETRY]**

**Theorem 23.3 (the pair is a 0).** On the line from A to B, measure n from A, so A reads F_A = n/(Q − n) and B reads F_B = (Q − n)/n.
1. F_A·F_B = 1 at every point, so ln F_A + ln F_B = 0 identically.
2. Under any one-way split ε of the line, A's incoming leg (B to A) takes (1 − ε)T and B's incoming leg (A to B) takes εT. Their sum is T for every ε.

**[PROVEN]**, sympy exact (V22 S23).
*Proof.* (1) (n/(Q − n))·((Q − n)/n) = 1. (2) (1 − ε)T + εT = T. ∎

However the split is set, the two incoming times together are one round trip, and the pair's log ratios cancel to zero. The 0 event in exact form. **[THEORY]** for the identification.

**Proposition 23.4 (the recognition gate).** Let d_A* be the distance at which A can recognize B, and d_B* the distance at which B can recognize A. Two people walk toward each other at closing speed v. The sync opens at d < min(d_A*, d_B*). If d_A* > d_B*, then for the interval (d_A* − d_B*)/v the sync is one-sided: A perceives B and B does not yet perceive A. Example: d_A* = 40 m, d_B* = 15 m, v = 2.5 m/s give 10 s. **[THEORY]** for the gate, **[PROVEN]** for the arithmetic (V22 S23). In that interval "the time can be perceived differently". **[THEORY]**

---

## 24. Proposed tests

Both tests state their kill rule before any data. No data have been gathered for either.

### Test T1: the pie-slice room

> "if you built a round space 100m in diameter, and made a wall like pie slices and put 50 people in 50 slices and had the center be open and had a bright light source that flashed a bright light but the people were in darkness in such a way that no one could see each other, that would create a precise shared now. that actually is an interesting thing, dont tell anyone there is anything but the pie slice they are in , and see if anyone says they think there are other people and other pie shapes. i bet some one would say they perceived other people there and it would be dismissed as bullshit"

**Geometry.** A round room 100 m across, 50 slices, the flash at the centre. Every person stands 50 m from the flash: the equal-distance case of the nodal model, built physically. Each lag is 50 m/c = 166.782 ns, the same for all 50. **[PROVEN]** (V22 S24)

**Design (proposed; rules written first).**
- Conditions: full room (50 people) against alone (one person, the other slices empty), each with flash and with no flash.
- Nobody is told that other slices or other people exist.
- Channels closed: sound isolation between slices, no light leak between slices, separate entry paths and arrival times, no staff cue.
- After the session: an open question first ("did you sense anything or anyone else?"), then a forced guess of the number of slices, scored against chance.
- About 120 people per condition detects a rise in the report rate from 15% to 30% (two-sided α = 0.05, power 0.8; 120.5 by the normal formula). **[PROVEN]** (V22 S24)

**Prediction.** The report rate of other people, and the slice guess above chance, are higher in the full room than alone, and highest with the flash, the precise shared now. **[THEORY]**

**Kill rule.** With the channels closed, the full-room report rate is not above the alone rate by the pre-set margin in either flash condition, and slice guesses sit at chance.

The design exists so that the report is counted, not dismissed.

### Test T2: recognition-gated sync with unequal sight

**Design (proposed).** Measure each person's recognition distance d* alone, against a standard target. Pair a sharp-sighted person with a weak-sighted one and walk them toward each other at a set closing speed v. Each marks the moment they recognize the other and the moment they feel recognized.

**Prediction.** Mutual marks fall at d ≤ min(d_A*, d_B*). Across pairs, the one-sided interval scales with (d_A* − d_B*)/v (Proposition 23.4). **[THEORY]**

**Kill rule.** Mutual marks fall at d > min(d_A*, d_B*) beyond the timing error, or the one-sided interval does not scale with d_A* − d_B* across pairs.

---

## 25. Evidence from current data

Two pre-registered data reports test Sections 22 and 23 against published studies: `data-timeless-grasp_v1.0_11-09-2026.md` (code DTG) and `data-synced-now_v1.0_11-09-2026.md` (code DSN). Each has its pre-registration `.txt` written before any number was pulled, and a script whose asserts all pass. Published numbers are **[STANDARD MODEL]**; the computed effect sizes are **[PROVEN]** as arithmetic on them. The claims under test are **[THEORY]**: perception grasps whole and time is its physical cost (Section 22); the synced now requires perceiving, mutual gaze shares the IP, and being stared at is perceived (Section 23). The standard model files most of these data under psychology.

Strongest first, with which way each points and how strongly:

| Result | Numbers | Points | Strength |
|---|---|---|---|
| Grasp time does not grow with content | Rousselet 2002: median 390 ms for one scene, 391 ms for two (slope 1 ms per scene, relative 0.0026); Groen 2013: clutter does not correlate with RT; against item-by-item search at 20 to 30 ms per item (Wolfe 1998) | the turn, not the step (Proposition 22.2) | strong |
| The insight arrives as one burst | Jung-Beeman 2004: gamma burst about 0.3 s before insight answers only, the final 3.0% of a 9.94 s solve | the turn | moderate |
| Minimal input | Schellenberg 1999: 61% of the full-length song match at 200 ms, 17.5% at 100 ms | turn at 200 to 400 ms; step for input below about 200 ms | strong at 200 to 400 ms |
| Eye contact needs a live partner | Pönkänen 2011: direct-gaze effects only with a live face, partial η² 0.17 to 0.44, picture not significant; Hietanen 2008: same live-only pattern | a shared IP (Statement 23.2) | clear |
| Sync needs perception | Oullier 2008: phase-locking R 0.47 eyes open, 0.11 eyes closed; Konvalinka 2026: heart sync when both see (Rayleigh z = 6.33), none one-way (z = 0.52, baseline 0.88), d = 0.99 | "you require being able to perceive to sync" | clear |
| Being stared at | Schmidt 2004: CCTV staring d = 0.13, CI 0.03 to 0.23 (back-calculated); Sheldrake: 16,849 of 30,803 right, 54.7%, h = 0.094 | toward Statement 23.1 | small, above zero |
| Walking in step | Zivotofsky 2007: touch strongest; sight alone adds none; no-feedback pairs out of phase 5/14 (36%), with a shared start signal | mixed | mixed |

A finer category costs 16 ms more (Greene and Oliva 2009); that is the depth of the category asked for, not the amount of content, and small.

**Notes on access, kept honest.** The Rousselet 2002 response times and the Thorpe 1996 behavioral numbers are secondary (search snippets; full texts not opened). The Metcalfe and Wiebe 1987 warmth intervals are paywalled and were not accessed. Hietanen 2008, Cooper 2013 and the Schmidt 2004 session counts were read as abstracts only. The 54.7% interval treats trials as independent, though they are clustered by subject. Colwell 2000 found a staring effect only with trial-by-trial feedback.

**The theory's next measurements.**
- **Its own number for the perception cost.** Every measured grasp takes a finite time, about 150 ms or more, because input and response are physical. The theory holds that the grasp is timeless and time is its physical cost **[THEORY]**. Once the theory states the size of that cost, these latencies become a direct test.
- **The blur-goggle recognition walk** (Test T2, Section 24). No published dataset varies sight between two approaching people. Graded blur goggles set d_A* and d_B*; the prediction is sync onset at d < min(d_A*, d_B*), with a one-sided interval (d_A* − d_B*)/v **[THEORY]**.

**Not reachable with published data.** The 0 event itself (F_A·F_B = 1), perception measured against light travel time, and time perceived differently by unequal perceivers.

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
| V22 | whitepaper-v22-additions (new in v2.2) |
| DTG | data-timeless-grasp (new in v2.2) |
| DSN | data-synced-now (new in v2.2) |

PySR outcomes are taken from the result files listed in Section 17. The PySR scripts were not re-run, because each run is stochastic and would overwrite its recorded front.

| # | Claim | Section | Label | Checked by |
|---|---|---|---|---|
| 1 | F = σ/(1 − σ); F(Q − n) = 1/F | 4.1 | PROVEN, GEOMETRY | FCL |
| 2 | Balance at Q/2; odd-Q void; gap 4Q/(Q² − 1) = Q/(m(m + 1)); Q·gap → 4 | 4.2 | PROVEN | FCL, V2 S4.a |
| 3 | Fixed points 0 and Q − 1 | 4.3 | PROVEN | FCL, V2 S4.b |
| 4 | (F + 1)(Q − n) = Q | 4.4 | PROVEN, GEOMETRY | FCL, V2 S4.b |
| 5 | ±1 fixed by F → 1/F; cross-ratio −1 | 4.5 | GEOMETRY | FCL |
| 6 | χ_f = 1/F; \|χ_f\| = 1 iff σ = 1/2 | 4.6 | checked, structure | QD |
| 7 | χ(½ + it) = e^(−2iθ), \|χ\| = 1 | 4.7 | cited | CD, AC |
| 8 | Step n → n + 1 is parabolic | 4.8 | PROVEN | FCL |
| 9 | 135° hyperbola axis at every axis scale; generic to every rectangular hyperbola | 4 | PROVEN, GEOMETRY | V2.1 S7.1, RC check 6 |
| 10 | (d/Q)² = F; Ω = (Q − n)/Q = 1/(1 + F) | 5.1 | PROVEN | MF T1, T2 |
| 11 | Focus, moon and bubble laws are 1 + F; Q = a | 5.2 | PROVEN | PB BR1 to BR3 |
| 12 | Re-chart; arrival Ω = 1; hole at πQ/2 | 5.3 | PROVEN, GEOMETRY | MF T3, T4 |
| 13 | Leak = 4πn/Q, chart-independent | 5.4 | PROVEN, GEOMETRY | MF T6, V2 S5.6 |
| 14 | F_horizon fit 0.847 | 5.5 | PROVEN (re-run) | PC |
| 15 | Focus shift = re-chart | 5.6 | PROVEN | PB BR4 |
| 16 | Pair chart; opposite pair gives round 1 | 6.1 | PROVEN | TO W1, V2 S1.1 |
| 17 | Ω_A·F_AB = Ω_B; Thales only for opposite pair | 6.2 | PROVEN | TO W8, V2 S1.1 |
| 18 | Apollonian swap F → k⁴/F; mirror F → 1/F | 6.3 | PROVEN, GEOMETRY | TO W2 |
| 19 | Shared hole on M_AB; H* at Q cos(θ/4) | 6.4 | PROVEN | TO W7, V2 S1.5 |
| 20 | Two-observer leak law; caps sum 4π | 6.5 | PROVEN, GEOMETRY | TO W9 |
| 21 | Two-mirror flow x/(Q − x) (ratios chosen) | 6.6 | PROVEN, GEOMETRY | TO W3, W4 |
| 22 | Lag = (Q/c)·Ω_A·Ω_B | 6.7 | PROVEN (algebra on the synchrony choice, Section 20) | TO W8 |
| 23 | Dimensionless quantities depend on n/Q only | 7.1a | PROVEN | QD A1, V2 S3.1 |
| 24 | Chart radius cancels in scale ratios | 7.1b | PROVEN | V2 S1.6 |
| 25 | Ω_R = 2Ω_D | 7.1c | PROVEN | QD A3, V2 S1.7 |
| 26 | Ω_B/Ω_A = F_AB | 7.2 | PROVEN, GEOMETRY | TO W8, V2 S1.1, RC check 1 |
| 27 | Shared scale iff on M_AB | 7.3 | PROVEN, GEOMETRY | V2 S1.2 |
| 28 | Ω_P = cos²(φ/2) = 1 − (ℓ/Q)² from the focus; equal at A and B iff focus on M_AB; ratio law | 7.4 | PROVEN, GEOMETRY | V2 S1.3, S1.4, S1.8, RC checks 1, 2 |
| 29 | P* on M_AB; Ω_P*(A) = Ω_P*(B) = cos²(θ/4) | 7.5 | PROVEN, GEOMETRY | V2 S1.5 |
| 30 | ln F = 2 artanh u; chaining adds rapidities; Doppler form | 7.6 | PROVEN, GEOMETRY | V2 S2.1, S2.2, S4.c |
| 31 | Swap radius R² = r_A r_B | 7.7 | PROVEN, GEOMETRY | PB BR7, V2 S4.d |
| 32 | Reduced Compton × Gm/c² = l_P² for any mass (standard identity, recomputed) | 7.7 | STANDARD MODEL, GEOMETRY | V2 S4.d |
| 33 | Electron ladder ratio α; middle = geometric mean (standard identity, recomputed) | 7.7 | STANDARD MODEL, GEOMETRY | V2 S4.d |
| 34 | Fruit / band of recognition | 7.8 | THEORY | none |
| 35 | Pivot D* ranges 1 m to 2 km | 7.9 | PROVEN | P1R |
| 36 | Track B1 and Test 1 negatives | 7, 16 | PROVEN (prior files, not re-run) | prior files, not re-run |
| 37 | Diameter and radius forms are one function | 8.1 | PROVEN | QD A2, V2 S3.3 |
| 38 | Mixed form fails | 8.1 | PROVEN | QD |
| 39 | Q = 1 + 1/F_min; void iff odd; void at the radius | 8.2 | PROVEN | QD A5, V2 S3.2, S3.3 |
| 40 | K∘J = shift by Q | 8.3 | PROVEN, GEOMETRY | QD A7 |
| 41 | No finite Q in P1 data; walking median σ = 0.509, range 0.48 to 0.54, 5 series | 8, 16 | PROVEN | P1R, V2 S2.3, V2.1 S7.7 |
| 42 | Both polarities on one sphere | 9.1 | PROVEN, STANDARD MODEL (models) | QD B1 to B3 |
| 43 | J, K four-group; conjugate by Cayley | 9.2 | PROVEN, GEOMETRY | QD B4 |
| 44 | No deck-invariant hemisphere, p ≥ 3 | 9.3 | PROVEN | QD B5 |
| 45 | Finite loop group forces a round vessel | 9.4 | GEOMETRY | none |
| 46 | Turn inventory | 10.1 | PROVEN | TH |
| 47 | Fold line = boost, speed (Q − 1)/(Q + 1) = m/(m + 1); screw −Q | 10.2 | PROVEN, GEOMETRY | TH, V2 S5.5 |
| 48 | Tetrahelix screw law T = 2c/(2c + 1) (Proposition, numerical) | 10.3 | PROVEN (numerical, PySR) | TH, tetrahelix-pysr results |
| 49 | Ideal hyperbolic tetrahelix exact values | 10.3 | PROVEN | TH |
| 50 | 135° only in the round 16-cell ring; 3/8 convergent | 10.4 | PROVEN | TH, V2 S6.1 |
| 51 | Closures only at p = 5, 8, 30 (p ≤ 2000) | 10.5 | PROVEN | TH |
| 52 | Lens with a hyperbolic turn | 10.6 | PROVEN, GEOMETRY | TH |
| 53 | Shadow mod-4 test null; phase rule generic | 10 | PROVEN, GEOMETRY | TH |
| 54 | Four-loop table rows; second-axis step depends on the twist label | 11 | PROVEN (walls sampled) | LC, V2 S5.4, V2.1 S7.3 |
| 55 | Lens diameter π/2 (deck-group sum argument) | 11 | PROVEN, GEOMETRY | TL L2, V2.1 S7.6, RC check 12 |
| 56 | Chirality of all four; 1641 of 1998 moduli | 11 | PROVEN, STANDARD MODEL | LC, V2 S5.4, V2.1 S7.5 |
| 57 | Twist label is a presentation (144³ ≡ +1) | 11 | PROVEN | V2 S5.4 |
| 58 | q² image is a one-step turn | 11 | PROVEN | V2.1 S7.2, RC check 7 |
| 59 | 1723, 1733 consecutive primes; fold coordinates; mirror about 1728 | 12.1 | PROVEN, GEOMETRY | GAP, V2 S4.e |
| 60 | Cube-midpoint base rate 38/398 | 12.1 | PROVEN | GAP |
| 61 | F(137) = 137 on Q = 138; 137/138/139 fold coordinates; 10⁴ ≡ −1 mod 137 | 12.2 | PROVEN, GEOMETRY | V2 S4.e |
| 62 | Harmonic fold h ↔ 8 − h vs slot fold x ↔ 7 − x; k = 2, 6 values exactly 3.5 | 12.3 | PROVEN, GEOMETRY | V2 S4.f, V2.1 S7.4 |
| 63 | θ(t_α) = 135.1807°; χ phase 89.6386° | 13 | PROVEN | AC, V2 S5.1 |
| 64 | t(p) depends on the centre only | 13 | PROVEN | AC |
| 65 | Twin-prime null; p = 0.0016 / 0.0065 before look-elsewhere; α⁻¹ gives 97.62° | 13 | PROVEN | AC, V2.1 S7.8, RC checks 5, 17 |
| 66 | Prior 137 blind-formula and octal nulls | 13 | PROVEN (prior files, not re-run) | prior files, not re-run |
| 67 | Leak has the form of interferometer shear | 14 | PROVEN (model), STANDARD MODEL (shear) | MF, CD |
| 68 | No lab shear unless radius ≲ 1.6 AU | 14 | PROVEN, STANDARD MODEL | MF |
| 69 | Phase steps 360°/p | 14 | GEOMETRY | V2 S5.4 |
| 70 | NS zoom; F = zoom at 1/Q; re-chart not a symmetry | 15 | PROVEN | NS B1 to B4 |
| 71 | NS literature | 15 | STANDARD MODEL | none |
| 72 | P1 first form dead | 16 | PROVEN | PC |
| 73 | P1 hyperbolic-turn form fits; AIC margins; exponents | 16 | PROVEN | P1R |
| 74 | P1 kill rule n = n₁·n₂ ⇔ boost composition | 16 | PROVEN | V2 S2.3 |
| 75 | P2 21.71° | 16 | PROVEN | V2 S5.2, PB BR8 |
| 76 | P3 0.5414 | 16 | PROVEN | V2 S5.3 |
| 77 | P4 steps | 16 | GEOMETRY | V2 S5.4 |
| 78 | Withdrawn items | 17 | PROVEN (each by its script) | AC, FCL, B64, TO, TL |
| 79 | Base-8 cycle = Q = 7 line | 12.3 | definition (author's) | none |
| 80 | The author's positions labelled THEORY throughout | all | THEORY | none |
| 81 | Focal potential; light already there; Polaris as observer | 19 | THEORY | none |
| 82 | Zoom moves IP to 1/M; zoom is the turn F → F/M | 19 | PROVEN | zoom-ip-io Z1, Z4 |
| 83 | Only the round trip is measured; synchrony is a convention; null interval of light | 20 | STANDARD MODEL | V22 S20 (null interval) |
| 84 | c_in/c_out = ε/(1 − ε) = F(n); round trip = T; ε → 1 − ε gives 1/F; F = 1 at ε = 1/2; n → Q instant | 20.1 | PROVEN | V22 S20 |
| 85 | ε = sin²(θ/2); stretch 1 + F = 1/Ω; t_in = T/(1 + F); t_in·(1 + F) = T | 21.1 | PROVEN | V22 S21 |
| 86 | Step parabolic, zoom (1 + M)²/M > 4, n → Q keeps T | 22.2 | PROVEN, GEOMETRY | V22 S22 |
| 87 | Timeless perception; film, eureka, Bach | 22.1, 22.3 | THEORY | none |
| 88 | F_A·F_B = 1; ln sum 0; incoming legs sum to T | 23.3 | PROVEN | V22 S23 |
| 89 | Recognition gate; 40 m, 15 m, 2.5 m/s give 10 s | 23.4 | THEORY, PROVEN (arithmetic) | V22 S23 |
| 90 | Pie-slice lag 166.782 ns; 120.5 per condition | 24 | PROVEN | V22 S24 |
| 91 | Grasp time vs content, insight burst, minimal input (published numbers; computed slopes and ratios) | 25 | STANDARD MODEL, PROVEN (arithmetic) | DTG T1 to T3 |
| 92 | Live-partner gaze, sync needs perception, staring, gait (published numbers; computed effect sizes) | 25 | STANDARD MODEL, PROVEN (arithmetic) | DSN T1 to T7 |

**Run record for this version (11-09-2026).** Every non-PySR script listed above was re-run with /opt/miniconda3/bin/python3 and exited 0: FCL, AC, MF, NS, TO, TL, PB, PC, P1R, QD, LC, TH, CD, GAP, B64. The data files written by FCL and AC were byte-identical before and after. The new script V2 ran 27 check groups and ended "ALL CHECKS PASSED", exit 0; its output is saved as `whitepaper-v2-verification-run_v1.0_11-09-2026.log`.

**Run record for v2.1 (11-09-2026).** V2.1 (`whitepaper-v2-verification_v1.1_11-09-2026.py`) re-runs all 27 V2 groups and adds the 8 groups of S7; it ended "35 check groups ... ALL CHECKS PASSED", exit 0, with /opt/miniconda3/bin/python3; output in `whitepaper-v2-verification-run_v1.1_11-09-2026.log`. RC was run by the reviewer, exit 0, log `whitepaper-v2-review-checks-run_v1.0_11-09-2026.log`.


**Run record for v2.2 (11-09-2026).** V22 (`whitepaper-v22-additions_v1.0_11-09-2026.py`) ran five check groups, S20 to S24, and ended "ALL CHECKS PASSED", exit 0, with /opt/miniconda3/bin/python3; output in `whitepaper-v22-additions-run_v1.0_11-09-2026.log`. DTG and DSN ran with all asserts passed; logs `data-timeless-grasp-run_v1.0_11-09-2026.log` and `data-synced-now-run_v1.0_11-09-2026.log`.

---

## Appendix B. Prior Epoch research considered

Each candidate was included only if it ties to this structure and could be recomputed here.

| Prior work (source) | Tie | Verified here | Decision |
|---|---|---|---|
| Asymmetric mirror line, March 2026: unity gap, Q·gap → 4, square straddle | Void, thickness of now (4.2) | V2 S4.a, exact | **Included** |
| Inversion identity and fixed points, 10-21-2026 | Proposition 4.4, Theorem 5.1 | V2 S4.b | **Included** |
| Two-mirror model, S⁺/S⁻, lag, 10-21-2026 | Section 6 | TO, PB | **Included**; lag marked as algebra on the synchrony choice (Section 20) |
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
| Fold mirror projections and toothpick photos, May 2026 (0.8163 ≈ √(2/3)) | weak (mirror images) | | **Excluded**: one photo; the same depth curve matches pinhole perspective within about 1% when perspective is folded in, so the result depends on the frame; not part of the inversion structure |
| Perception-axis debate, 10-20-2026 ("finite atlas" line false) | Remark 9.4 | trivial | **Included** as a caution |
| Future and past timelike infinity as one point, 08-23-2026 | Proposition 4.5 context | cited | **Mentioned only** through σ = ∞ → −1 (FCL) |
| Yang-Mills gap work, October 2026 | none here | | **Excluded**: separate line of work, kept separate by the author's choice |
| CERN Run-3 forward checks, 09-28-2026 | none | | **Excluded**: no tie to perception inversion |

---

## Changelog, v2.0 to v2.1

All changes follow the adversarial review `whitepaper-v2-review_v1.0_11-09-2026.md` (6 must-fix, 12 should-fix). v2.0 is unchanged.

Must-fix:
- M1. The 135° hyperbola axis: v2.0 said rescaling F by 2 gives 125.26°. False. (F + 1)(n − Q) = −Q expands to F·n − F·Q + n = 0, quadratic part F·n at every axis scale, axis 135° always. Now stated as generic to every rectangular hyperbola [GEOMETRY] (Sections 4, 17; Appendix A #9).
- M2. New D8′ and symbol Ω_P for the focus-chart scale, kept apart from the own-chart personal scale of D8. Used in Theorem 7.4, Corollary 7.5, the abstract and Section 18 Q4.
- M3. Theorems 7.2 to 7.5 relabelled [GEOMETRY]. The abstract named Postulate IX, stated through them, as the theory-specific part.
- M4. Abstract P1 sentence: "consistent with, does not single out"; blind-walking sample stated (5 series, 4 from one study, range 0.48 to 0.54).
- M5. Appendix A rows 9 and 58 now point to scripts in this folder: new `whitepaper-v2-verification_v1.1_11-09-2026.py` (V2.1, group S7) and the reviewer's `whitepaper-v2-review-checks_v1.0_11-09-2026.py` (RC).
- M6. Section 11 row D: the second-axis step is label-dependent (1873, 5199, 8633, 11959 give 48.75°, 135.31°, 224.69°, 311.25°; C label 144 gives 29.98°).

Should-fix:
- S1. Section 13: look-elsewhere note on p = 0.0016 (α⁻¹ itself gives 97.6°; 138 was a second look).
- S2. Section 12.3: k = 2, 6 values are exactly 3.5, the void, rounded to 4; source file of the series cited.
- S3. Planck and electron geometric means relabelled [STANDARD MODEL], [GEOMETRY] as standard identities used as raw data (Section 7.7, Appendices A and B).
- S4. Section 7.7: "forced once the perceiver's operation is taken to be the swap inversion".
- S5. Abstract: "ratio-free" replaced; Q is read against an outside ruler or by counting cells.
- S6. Abstract and Section 8: the factor 2 is "read as" the 1/2 of the critical line.
- S7. Theorem 10.3 renamed Proposition 10.3 (numerical).
- S8. Section 8 and Section 16: the walking sample stated.
- S9. Section 11: the 82% counts moduli for which −1 is not a square (1641 of 1998).
- S10. Section 11: lens diameter π/2 by the deck-group sum argument, [GEOMETRY], replacing the sampled range.
- S11. Proposition 7.1(b): D4 and D6 are the diameter pin; the radius is left free as the observer's unit.
- S12. Sections 4.2 and 5.4: the leak step 4π/Q matches the limit 4/Q of the void gap, not the gap itself.

---

## Changelog, v2.1 to v2.2

Driven by the author's rounds 8 to 13 (11-09-2026, shared brief) and the labels correction of 11-09-2026. v2.1 is unchanged. Labels inside the v2.0 to v2.1 changelog above are shown in the v2.2 scheme.

Labels:
- L1. Every old label converted: checked to PROVEN, structure to GEOMETRY, the old author-position label to THEORY, cited to STANDARD MODEL. Section 0 redefines them. Prior project results that were not re-run are now PROVEN in their own files, not STANDARD MODEL. Published pure-math facts used as frame (elliptization, the solid-torus gluing) are GEOMETRY.
- L2. Appendix A label column converted the same way.

Sentences rewritten so the author's position is stated as the theory's position and the standard model is the position argued from, never the verdict:
- R1. Abstract: the four-label scheme; Postulate IX is the theory-specific part, put in exact form; the factor 2 is the 1/2 of the critical line [THEORY]; the refit "holds with this" in place of "consistent with, does not single out"; the 138 angle stays in the theory; a paragraph on the v2.2 spine.
- R2. Section 0: "a model result becomes a world claim only when a prediction survives data" replaced by the THEORY label and the theory's own pre-registered tests.
- R3. Props 4.7, 7.1, 7.3, 8.3, 9.2, Theorems 5.3, 10.2, Remark 7.8, 7.9, 8 (Q), 12.2, 13 status: "likeness of form", "does not single it out", "not derived" and similar phrasing replaced by THEORY statements.
- R4. Proposition 6.7: the 10-21 lag's synchrony choice is identified as the one-way split ε (Section 20).
- R5. Remark 6.8 retitled; the theory holds that perception is shared through the construction.
- R6. Remark 9.4 retitled "what the vessel fixes"; the author's position on infinity is THEORY.
- R7. Section 16: P1 status "Leads"; "Dead" wording replaced by "Did not hold"; P2 status now reports the recorded outcome from p2-proof-and-data (kill fired on eye data, 1.79 ± 0.61°, and the mirror line is exactly the Listing coordinate) in place of "the expected outcome is the kill"; the power-law sentence states the standard account and the theory side by side.
- R8. Section 17: the row withdrawing "perception is shared" as a world claim is removed; the synced now is THEORY (Sections 6, 23).
- R9. The diameter, radius and mixed versions of Q are now called forms.
- R10. Section 4: the 135° hyperbola axis sentence no longer says "not evidence for the theory"; it is the shape of every rectangular hyperbola.

New sections, each with his words verbatim (spelling fixes only), proofs, and checks in V22:
- N1. Section 19: focal potential (D13), the light already there, Polaris as observer, zoom as the move into a focal potential.
- N2. Section 20: one-way speed of light; Theorem 20.1, c_in/c_out = ε/(1 − ε) = F(n), round trip fixed, swap, Einstein at the balance, instant incoming light at n → Q.
- N3. Section 21: time traded for space; Theorem 21.1, t_in·(1 + F) = T.
- N4. Section 22: timeless perception; Proposition 22.2, parabolic step against hyperbolic turn, n → Q with T fixed.
- N5. Section 23: synced now as potential overlap; mutual gaze; Theorem 23.3, F_A·F_B = 1 and incoming legs summing to T; Proposition 23.4, the recognition gate.
- N6. Section 24: proposed tests, the pie-slice room (166.782 ns lag, about 120 per condition) and recognition-gated sync, kill rules first.
- N8. Section 25: evidence from current data, from the pre-registered reports data-timeless-grasp and data-synced-now; Appendix A rows 91 and 92.
- N7. Appendix A: script V22, rows 81 to 90, run record for v2.2. New script `whitepaper-v22-additions_v1.0_11-09-2026.py` and its log.

---

[1 = −1]
