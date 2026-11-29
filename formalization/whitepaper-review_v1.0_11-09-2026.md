# Adversarial review: Perception_Inversion_Whitepaper_v1.0_11-09-2026.md

Reviewer run 11-09-2026. Framework: Epoch Geometry [1 = -1]. Judged on internal consistency and on whether each claim computes. No source file was edited.

Scripts rerun by the reviewer (all exit 0, all asserts pass): fold_critical_line_theorems, map-failure-theorems, map-failure-ns-bridge, two-observer-theorems, two-observer-lens, pif-bridges, closure-defects-quickcheck, gap-1723-1733-check, base64-table-check, angle-chain-check. PySR scripts were not rerun (results taken from the logs/JSON in the folder). Reviewer's own checks: `scratchpad/reviewer_checks.py` (exact fractions, sympy, mpmath dps 40); the numbers quoted below as "reviewer" come from it.

---

## 0. Verdict

**Is there anything here? Yes, one clean model, honestly scoped. But almost none of the "proven" results are evidence for the theory.** They are properties of sphere inversion, stereographic projection, Apollonian circles and lens spaces that hold for any two points on any sphere and any Q. The paper mostly knows this (it says "for every Q" in several places) but it still presents them under headings that read as confirmation, and the abstract turns a model theorem into a claim about perception.

What genuinely survives as the author's own and specific:

1. **The identification itself**: tUrUq's mirror line F(n) = n/(Q-n) IS the stereographic chart of a sphere seen along the observer-hole axis, with Omega = 1/(1+F), and the same map is PIF's 2/(1+cos theta), 2/(1+sin e) and the bubble law. That is a real unification of his own earlier pieces into one object, exact, and it is the paper's best result. It is a statement about the model's internal coherence, not about the world.
2. **The two-observer rebuild**: round 1 is exactly the antipodal member of the pair model; the single-observer identity (F+1)(Q-n) = Q is Thales and holds ONLY for the antipodal pair. This is a correct and useful downgrade of round 1.
3. **One real numerical reading**: theta(t_alpha) = 135.18 deg at t = 138/ln(139/137) (reviewer: 135.18072 deg, chi phase 89.6386 deg). One strong near-hit, honestly labelled.
4. **The negative results in section 9**, which are the most valuable part of the paper and are well reported.

What does not survive as written: one mathematically wrong sentence (section 5, "acts as exactly -1"), one misquoted statistic (section 3, "seven land closer to 135 deg"), the precision claim in the status line, and several places where a generic fact wears the costume of a theory-specific result.

**Must-fix count: 6. Should-fix: 11. Notes: 8.**

---

## 1. Findings

Severity: **MUST** = wrong, misquoted, or claims more than any script supports. **SHOULD** = correct but misleading as worded. **NOTE** = minor or stylistic.

### F1. MUST. Section 5: "the image q² (4 and 144) acts as exactly -1 on the second axis" is false.

Evidence (reviewer check 10): the deck move g^(q²) multiplies z2 by zeta^(q³) = zeta^(p-1) = exp(-2 pi i / p).
- L(9,2): exp(2 pi i · 8/9) = 0.7660 - 0.6428 i. Not -1.
- L(1729,12): exp(2 pi i · 1728/1729) = 0.99999 - 0.00363 i. Not -1.
No deck element of an odd-order lens space acts as the scalar -1 on either axis (that would need exponent p/2). The "-1" in the report is the EXPONENT -1 ≡ p-1, i.e. the address 1728, not a half-turn. The two-observer report (section 2.7) carries the same slip; the whitepaper copied it.

Suggested rewording: "In both, the image q² (4 and 144) turns the second axis back by exactly one step: its exponent is q³ ≡ -1, the [1 = -1] address (8 in L(9,2), 1728 in L(1729,12)). It is a one-step turn, not a half turn."

### F2. MUST. Section 3: "Of 1,224 twin-prime pairs below 100,000, seven land closer to 135°" misquotes the report.

Evidence (angle-chain-check JSON: rank_p_any45 = 0.00654, rank_p_exact135 = 0.00163; reviewer recount from angle-chain-twins CSV): 7 twins land closer than 137 to SOME multiple of 45 deg (3917, 3929, 25301, 27917, 40151, 81701, 97859). Only ONE (27917, 0.164 deg) lands closer to 135 deg itself. 137's miss is 0.1807 deg.

Suggested rewording: "Of 1,224 twin-prime pairs below 100,000, one lands closer to 135° and seven land closer to some multiple of 45°."

### F3. MUST. Status line: "checked by a script ... with exact arithmetic or better than 1e-12 precision" is not true for several proven items.

Evidence from the scripts' own tolerances:
- Leak law W9 and the chart-independence of the leak (T6): asserted at 1e-8 (numerical loop integrals; W9 achieved 5.3e-15, T6 is asserted only at 1e-8).
- Lens-space diameter L2: proven analytically in a code comment, then SAMPLED (89.63 to 89.92 deg); the assert is only "sampled ≤ pi/2 + 1e-9".
- Cell walls L3 (section 5 "walls come from ±1, ±143, ±144"): Monte Carlo, 200,000 points, one observer position (Clifford torus, s = 1/2), wall threshold 0.05% of hits, bisector check asserted at 1e-2.
- Hole-recedes T7 numbers: 12 random points.
- Section 5 "orientable, chiral, one closed [1 = -1] loop, one origin": not checked by any script in this folder (see F6).

Suggested rewording: "Every result marked proven is either exact (fractions/sympy) or checked numerically to the tolerance stated in the named script. Lens-space wall lists are sampled at one observer position."

### F4. MUST. Abstract item 2 and section 4 title: "Perception is shared" is a statement about the world made from a theorem about the model.

Evidence: W1 to W9 prove that in the pair-pencil construction (a) each observer's chart is the inversion centred on the other, (b) the set F_AB = 1 is the bisector circle, (c) the leaks of two complementary caps add to 4 pi. Nothing in the folder measures a perceiver. The paper's own data test (P1) is dead and P2/P3 have no data.

Suggested rewording: Abstract 2: "In the model, the inversion point is shared. An observer's chart is an inversion centred on a second observer ..." Section 4 title: "The shared fold: two observers (model theorems)". Add one sentence at the end of section 4: "These are properties of the construction. Whether perception uses this construction is tested only by P2 and P3, which have no data yet."

### F5. MUST. The paper calls a circle "the shared point" and omits the construction that actually gives a shared point.

Evidence: two-observer W7: a single chart has Omega = 1 at both observers iff its centre H lies on the mirror circle; every point of that circle works; the canonical single point is the far midpoint H* at distance Q cos(theta/4) from both, and in THAT construction round 1 comes back as the coincident limit (theta -> 0), not the antipodal one. The whitepaper keeps only "the circle is the pair's shared point" and drops H* entirely. tUrUq's words were "its a shared point really, between two observers". The pair-pencil construction in section 4 puts A's centre at B and B's centre at A, which are two different points, not one shared point. The paper should say which of the two readings it means, and that the model yields a circle of candidates plus one canonical point.

Suggested rewording for section 4 "The shared now": "The set where F_AB = 1 is the circle equally far from A and B. Any point H on it, and no point off it, can serve as a single inversion centre that leaves both observers undistorted (Omega = 1 at A and at B). The far midpoint H* of the long arc is the canonical choice, at distance Q cos(theta/4) from each. So the model gives a shared circle of candidate points, with one natural shared point on it. In the paired charts of this section each observer's hole is the other; in the single shared chart the hole is H*."

### F6. MUST. Section 5 presents cited or unchecked statements as "proven" in this folder.

Evidence: no script in the folder checks (i) "two solid helices glued along a torus give ... only the sphere, S² × S¹ and the lens spaces" (a standard theorem, cited), (ii) "[1 = -1] is one closed loop threading both helix cores ... one loop because 1729 is odd", (iii) "Order 9 has one [1 = -1] origin. Order 8 has two." Items (ii) and (iii) come from the 09-27 alternative-topology docs via the brief (fact 8) and the word "origin" is never defined in the paper. What IS checked here: chirality (q² ≢ -1), odd-order antipode-is-never-a-deck-move, diameter pi/2, and the one-undeformed-plus-1728-bent cell count.

Suggested rewording: mark (i) as "(standard, cited)"; mark (ii) and (iii) as "(from the 09-27 vessel notes, not rechecked here)" and define "origin" or drop item 1 of the three L(9,2) reasons.

### F7. SHOULD. Section 2 "135°" is a plotting artefact and should say so.

Evidence (reviewer check 12): the hyperbola (F+1)(n-Q) = -Q has its axis at 135 deg only when n and F are plotted with equal unit length. Scale the F axis by 2 and the axis is 125.26 deg; by 10 and it is 107.55 deg. n is a count and F a ratio, so there is no preferred common unit. Every hyperbola of the form (y-b)(x-a) = -c has this property. The fold-critical-line report says "generic"; the paper says only "for every Q", which a reader will take as "built into the mirror".

Suggested rewording: "The graph of F is a rectangular hyperbola. Drawn with equal units on both axes its axis points at 135° for every Q, as it does for every hyperbola of the form xy = -c. The angle belongs to the drawing, not to Q."

### F8. SHOULD. Section 2 "[1 = -1] in the line itself" is a generic Möbius fact.

Evidence (reviewer check 1): for ANY x, (x, 1/x; +1, -1) = -1, and the fixed points of x -> 1/x are ±1 regardless of Q or of F. The pair (x, 1/x) is harmonic with respect to the fixed points of the involution x -> 1/x for every involution of that form. The statement is true; it carries no information about the fold beyond "the mirror is x -> 1/x".

Suggested rewording: "Because the mirror is the involution F -> 1/F, its two fixed points are +1 and -1 and every mirror pair is harmonic about them. This is the structure of any such involution; the fold's content is that the balance (sigma = 1/2) sits at +1 and the point at infinity at -1."

### F9. SHOULD. Section 4 "two-mirror flow ... with multipliers 1/Q and Q": the Q is put in by hand.

Evidence: W2 gives F -> k⁴/F for an Apollonian inversion of ratio k. Two of them give F -> (k2/k1)⁴ F. Choosing k1 = Q^(1/4), k2 = Q^(-1/4) gives Q^(-2) by construction. Any multiplier can be produced by choosing the ratios. The line result (W4, reviewer check 13) is the statement that F is a hyperbolic Möbius map with fixed points 0 and Q-1 and derivative 1/Q at 0 and Q at Q-1, and every such map factors as two inversions in its coaxal family. Correct, exact, and generic.

Suggested rewording: "Two pair mirrors compose to a flow fixing A and B. Choosing their ratios Q^(±1/4) gives the multipliers 1/Q and Q; on the line with A at 0 and B at Q-1 that choice reproduces x/(Q-x) exactly. This shows F is such a flow; it does not derive Q."

### F10. SHOULD. Section 4 "The leak is shared ... leak_A + leak_B = 4π" is the statement that two caps make a sphere.

Evidence (reviewer check 3): leak_A is the solid angle of the spherical cap on A's side of the Apollonian circle (cos beta = (F-1)/sqrt(F² - 2F cos theta + 1), verified against the loop integral); leak_B is the complementary cap; 2 pi(1 + cos beta) + 2 pi(1 - cos beta) = 4 pi identically. "On the shared mirror both read exactly 2π" is "the bisector plane through the centre cuts hemispheres". True for any sphere and any two points. The paper may keep it, but as geometry, not as a finding about observers.

Suggested rewording: add "(this is the total curvature 4π of the sphere split between the two caps the loop cuts; it holds for any pair of points on any sphere)".

### F11. SHOULD. Section 6 "horizon is the balance point (F = 1)" (proven) conflicts with section 8 P3 (fitted F_horizon = 0.847).

Evidence: BR1 proves F = 1 at e = 0 for the law 2/(1+sin e) (model A). The 10-30 data fit with F free (model B) gives 0.847, a 15% miss, and the PIF report lists "whether the horizon is exactly the balance circle" as open. The paper states the model-A identity as proven and lists the 0.847 only in the prediction table, without saying these disagree.

Suggested rewording in section 6: "In the zenith-centred law the horizon is the balance point (F = 1) by construction. The best data fit so far puts F at the horizon at 0.847 (P3), so whether real skies sit on the balance circle is open."

### F12. SHOULD. Sections 5 and 6 use incompatible spheres without saying so.

Evidence: section 5 proves no two observers in the vessel are ever opposite (diameter pi/2). Section 6 then uses the antipodal construction (hole = nadir, zenith = observer) for the sky laws. The PIF report (item 15) resolves this: the sky laws live on the sphere of DIRECTIONS at one observer, not on the substrate, and the antipodal chart is the single-observer chart of that direction sphere. The paper never says which sphere section 6 is on, so a reader sees section 5 forbidding what section 6 uses.

Suggested rewording, start of section 6: "The sphere here is the observer's sphere of directions, not the substrate of section 5. On it the single-observer (antipodal) chart applies."

### F13. SHOULD. Section 4 "It contains the earlier model" omits that the earlier model's key identity does not generalise.

Evidence: W8 and PySR control P3: Omega_A + Omega_B = 1 (which is (F+1)(Q-n) = Q) holds ONLY for the antipodal pair; off it the miss is up to 0.139 in the sample and Omega_A is not a function of (F, theta) at all. Only Omega_A · F_AB = Omega_B survives. This is the main thing round 2 taught about round 1 and the paper leaves it out.

Suggested addition after "The single-observer model was the opposite-pair case of this one": "Its identity (F+1)(Q-n) = Q, i.e. Omega_A + Omega_B = 1, is Thales' theorem and holds only for that case. For any other pair only Omega_A · F = Omega_B holds, and no single-observer scale law in F exists (PySR control)."

### F14. SHOULD. Section 3 omits the alpha result that motivated 137 in the first place.

Evidence: angle-chain A1: with alpha⁻¹ = 137.036 in place of 137, theta = 97.63 deg; the nearest exact-135 root is 137.0372896 (p = 0.21). So the 135.18 reading belongs to the integer centre 138 and says nothing about the fine-structure value. Since 137/139 entered the theory through alpha, this negative belongs in section 3 or section 9.

Suggested addition to section 9: "A link from 135° to alpha⁻¹ = 137.036: at that value theta is 97.6°, so the reading belongs to the integer 138, not to alpha."

### F15. SHOULD. Section 5 wall lists are stated as general; they are sampled at one observer position.

Evidence: L3 runs only s = 1/2 (Clifford torus). The script's own L1 output shows the geometry changes with s (core circle s = 1 gives nearest image 0.208 deg and farthest 179.9 deg in L(1729,12), vs 1.77 and 169.4 deg on the torus). Lens spaces with q ≠ ±1 are not homogeneous, as the map-failure report says.

Suggested rewording: "For an observer on the Clifford torus (sampled), the walls come from ..."

### F16. SHOULD. Section 5 "built by the same rule, q³ + 1": the twist label is not a property of the space.

Evidence (reviewer check 11): L(p,q) ≅ L(p,q') for q' ≡ ±q^(±1). L(9,2) = L(9,4) = L(9,5) = L(9,7); L(1729,12) = L(1729,144) = L(1729,1585) = L(1729,1717). Cubes mod p of the four labels: 8, 1, 8, 1 and 1728, 1, 1728, 1. So "q³ ≡ -1" holds for two of the four equivalent labels of the same space and "q³ ≡ +1" for the other two; 144³ ≡ +1 (mod 1729). Chirality (q² ≢ -1) is label-invariant and is the fact that matters. "12³ + 1 = 1729 forces chirality" is true for p > 2 (if q² ≡ -1 and q³ ≡ -1 then q ≡ 1 and p | 2), but the rule is a choice of presentation, and the same space is also "built" by 144 with 144³ ≡ +1.

Suggested rewording: "Both are presented with the twist q where q³ + 1 = p (2 for 9, 12 for 1729). The same spaces also carry the labels 4, 5, 7 and 144, 1585, 1717; the q³ + 1 rule picks a presentation, and chirality holds in every one."

### F17. SHOULD. Section 9 "Maxwell ... One piece stands: 1/0 read in three dimensions is a point source of strength Q" overstates the report.

Evidence: fold-critical-line section 4: "This holds only if you choose to read F+1 as a 3D radial potential. In 1D there is no source structure." The piece stands as a reading, not as something the line forces.

Suggested rewording: "One piece can be kept as a reading: if F+1 = Q/r is read as a 3D radial potential, the 1/0 node is a point source of strength Q."

### F18. NOTE. Section 3 "proven facts" about 1723 and 1733 are address arithmetic.

Evidence (reviewer check 8): 1733 = 1729 + 4 so its fold coordinates are (4,4,4) for the same reason 1730 is (1,1,1) and 1734 is (5,5,5); every 1729+k with k < 7 is on the main diagonal. 1723 = 1729 - 6 gives (-6 mod 7, 13, 19) = (1, 7, 13); "each axis moves to the one before it" is the identity p - 6 = previous axis prime, which is the definition of the 6-spacing. The map-failure report says the same: "address arithmetic, not a map-failure effect." True, trivially; label them "arithmetic", not "proven facts".

### F19. NOTE. Section 3 "about 10% of cubes" is right (38 of 398 cubes, k = 2..399, gap script) and the composite baseline is 5.4%, so cubes are about twice the baseline. Worth one clause ("twice the rate of a random composite, which is still not rare").

### F20. NOTE. Section 9 "28 steps checked" should be "28 intervals, 27 steps" (angle-chain 2.3). Mean step 0.90 pi is right.

### F21. NOTE. Section 7 drops a caveat: the map-failure report says no laboratory shear "unless the substrate radius is about 1.6 AU or smaller". Section 7 says flatly "predicts no shear". Add the size condition.

### F22. NOTE. Section 8 P2: the PIF report's author expects the kill ("Everyday experience suggests no tilt that large, so I expect the kill"). The paper softens this to "Needs data". Keep the expectation; it is the honest prior.

### F23. NOTE. Section 2 "The base-8 cycle is the Q = 7 line" is a definition (tUrUq's identification per the brief), not a theorem, and it sits under a "(proven)" heading. Also note the paper identifies the octal fold x -> 7-x both with the Q = 7 line (section 2, n -> Q-n) and with the Q = 8 two-mirror line (section 4, x -> Q-1-x). Both give 7-x; which Q is meant is exactly open question 3. Say so in section 2.

### F24. NOTE. PySR outcomes are listed by script name only. Add one line: recovered n/(Q-n), (Q-n)/Q, Q²/(Q²+d²), Omega_B/Omega_A and the two-mirror composition x/(Q-x); the arc-length control held; the leak law was NOT recovered within budget; nothing was found in theta mod 2pi for twins or the Mersenne ladder; the Q = 7 angle search found only the constant 135 (generic) and 180·a (the doc's stipulation). PySR finding nothing is information and the brief asks for it to be reported.

### F25. NOTE. Open question 1 (circular vs hyperbolic) should record what section 5 already decides: a vessel with finite loop group is round, so for the SUBSTRATE the paper has chosen circular; only perceived distance can still carry the hyperbolic side (PIF item 15). As written, Q1 reads as fully open while section 5 has closed half of it.

---

## 2. Generic versus theory-specific

| Claim (section) | Holds for | Status |
|---|---|---|
| Mirror F(Q-n) = 1/F, balance at Q/2, odd-Q void, gap 4Q/(Q²-1), fixed points 0 and Q-1, (F+1)(Q-n) = Q (2) | any Q; algebra of one Möbius map | exact, structure |
| ±1 fixed points of F -> 1/F, cross-ratio -1 (2) | any involution x -> 1/x, any x | exact, generic (F8) |
| 135° hyperbola axis (2) | any hyperbola (y-b)(x-a) = -c, equal-unit plot | plotting artefact (F7) |
| chi(1/2+it) = e^(-2i theta), modulus 1 (2) | known definition of theta | cited fact |
| F_AB = n/(Q-n), Omega = (Q-n)/Q antipodal (4) | any sphere, Thales | exact, generic |
| F -> k⁴/F under Apollonian inversion; mirror F -> 1/F (4) | any two points on any sphere | exact, generic |
| two mirrors compose to a flow with multipliers 1/Q, Q (4) | any hyperbolic Möbius map; Q chosen | exact, stipulated (F9) |
| lag = (Q/c) Omega_A Omega_B (4) | identity d(Q-d) = Q² · ((Q-d)/Q)(d/Q) | trivial algebra; lag formula itself inherited from 10-21 |
| leak law, leak_A + leak_B = 4 pi, 2 pi on the mirror (4) | solid angles of two caps of any sphere | exact, generic (F10) |
| re-chart z -> (z+tau)/(1-tau z), hole at pi Q/2 (4) | rotation of any sphere in stereographic coordinates | exact, generic |
| genus-1 splitting => S³, S²×S¹, L(p,q) (5) | standard theorem | cited, not checked here (F6) |
| chiral iff q² ≢ -1 (5) | all lens spaces | exact |
| odd p => antipode never a deck move (5) | ALL odd p (reviewer check 7: also fails for ALL even p, e.g. L(10,3), L(1728,5)) | exact, generic; favours ANY odd order over ANY even order, not 9 over 8 specifically |
| diameter pi/2 (5) | every L(p,q), p ≥ 2 | exact proof in a comment, sampled in the assert |
| walls ±1, ±143, ±144 (5) | one observer position, sampled | sampled (F15) |
| q² image "acts as -1" (5) | false as stated | wrong (F1) |
| 1/Omega = 1+F = 2/(1+cos theta) = 2/(1+sin e); bubble law inverse (6) | stereographic scale factor; one Möbius map | exact; the identification of PIF's laws with the fold line is the author's own and is the paper's real result |
| R = sqrt(r_locus · r_object) is the swap-inversion radius (6) | any inversion swapping two points collinear with its centre has R² = PA·PB | exact, generic |
| phase steps 360/p (7) | any flat U(1) holonomy on any L(p,q) | arithmetic; the physics coupling is assumed |
| 21.71° for a 20° loop (8) | parallel transport on any sphere | exact, generic |
| 1723 (1,7,13), 1733 (4,4,4) (3) | address arithmetic | trivial (F18) |
| theta(t_alpha) = 135.18° (3) | one number | reproduced; the one reading that is specific |

Bottom line: the theory-specific content is (a) the identification "fold line = stereographic chart = PIF laws", (b) the choice of lens space and the q³+1 presentation (a choice, see F16), (c) the 135.18° reading, and (d) the predictions P1 to P4, of which P1 is dead and the rest untested. Everything else is structure that any inversion geometry provides.

---

## 3. Model theorems versus claims about the world

Model (established in the folder): sections 2, 4, 5 (with F1, F3, F6 fixed), section 6's three identities.

World (not established): "Perception is shared" (abstract 2, title of 4); "The leak is the map redrawing itself" as a fact about observers (abstract 3; the model theorem is that the chart's connection has a holonomy equal to the enclosed curvature); "The vessel is a lens space" as a fact about the substrate (abstract 4; it is a choice justified by a cited classification plus a preference for odd order); "the horizon is the balance point" (section 6; model A by construction, data 0.847); "Fold points sit between primes" as a general pattern (section 3; two instances plus a 10% base rate).

The paper's own evidence for any world claim is: P1 dead, P2/P3/P4 no data. Section 1's "This paper shows that the picture holds as geometry" is fair; "and that the point you can never reach ... is another observer" should read "and that, in the model, the point you can never reach can be read as another observer".

---

## 4. Internal conflicts

1. Section 5 (no two observers in the vessel are ever opposite) vs section 6 (sky laws use the antipodal chart). Resolved only by naming the direction sphere (F12).
2. Section 4 (each observer's centre is the other observer: two centres) vs the brief's "a shared point" and section 4's own "this circle is the pair's shared point" (F5).
3. Section 2 (octal fold = Q = 7 line) vs section 4 (octal fold = Q = 8 two-mirror line) vs open question 3 (F23).
4. Section 6 "horizon is the balance point (proven)" vs P3's fitted 0.847 (F11).
5. Open question 1 fully open vs section 5 having fixed a round substrate (F25).
6. Status line precision vs actual script tolerances (F3).
7. qQq: consistent. The paper does not write qQq as an operator, matrix or variable anywhere. Good.
8. Inversion centre shared: the two-observer rebuild honours tUrUq's correction (round 1 is the special case), and says so. Good, apart from F5.

---

## 5. Missing from the paper (present in the reports)

- Omega_A + Omega_B = 1 is antipodal-only; no single-observer Omega law off the antipodal pair (W8, PySR P3). (F13)
- theta at alpha⁻¹ = 137.036 is 97.6°; the 135° reading is tied to the integer 138. (F14)
- PySR did not recover the leak law; found nothing in wrapped theta; angle search returned only the generic constant and the stipulated 180·a. (F24)
- The far shared point H* = Q cos(theta/4) and the coincident-limit recovery of round 1. (F5)
- Lab shear absent only for substrate radius above about 1.6 AU. (F21)
- The chart of a moving observer is NOT a Navier-Stokes symmetry; only the zoom part F is (B4). Section 9 says "the fold line is the equations' zoom symmetry", which is right, but does not say the moving-observer part has no NS counterpart.
- Why the hole is the antipode in round 1 was an assumption (map-failure section 5); the two-observer model replaces it, which is worth one sentence of credit to the correction.
- Lens spaces with q ≠ ±1 are not homogeneous, so every "wall" and "nearest image" number depends on where the observer stands. (F15)
- The wrapped-theta families are flat because t(n) = (n+1)²/2 - 1/6 + O(n⁻²) grows fast enough to fill the circle; twin primality plays no part in the formula. The paper says "belongs to the centre 138" but not why.

---

## 6. Reviewer's rerun log

```
fold_critical_line_theorems   ALL ASSERTS PASSED   exit 0
map-failure-theorems          ALL PASS             exit 0
map-failure-ns-bridge         ALL PASS             exit 0
two-observer-theorems         ALL PASS (W9 worst err 5.3e-15)  exit 0
two-observer-lens             ALL PASS (sampled diam 89.63-89.92 deg)  exit 0
pif-bridges                   ALL PASS             exit 0
closure-defects-quickcheck    A ok, B, C, D printed  exit 0
gap-1723-1733-check           38/398 cubes midpoints; baseline 0.0543  exit 0
base64-table-check            exit 0
angle-chain-check             self-check OK        exit 0
reviewer_checks.py (scratchpad): checks 1-15 as quoted above
```
