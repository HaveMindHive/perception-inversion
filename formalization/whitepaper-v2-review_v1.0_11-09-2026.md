# Adversarial review: Perception_Inversion_Whitepaper_v2.0_11-09-2026.md

Reviewer run 11-09-2026. Framework: Epoch Geometry [1 = -1]. The postulates are the author's and are not graded. Judged on internal correctness, label honesty, and whether each number computes. No source file was edited.

Reran by the reviewer, all exit 0: whitepaper-v2-verification (27 groups, ALL CHECKS PASSED), loop-choices-tested, tetrahelix-hyperbolic-turns, q-duality-polarity, gap-1723-1733-check, two-observer-lens, pif-p1-reexamined. Reviewer's own independent checks: `whitepaper-v2-review-checks_v1.0_11-09-2026.py` (sympy symbolic in Q, Fraction, mpmath dps 40, numpy), log `whitepaper-v2-review-checks-run_v1.0_11-09-2026.log`. Every number quoted below as "reviewer" comes from that log.

---

## 0. Verdict

**v2.0 is a large honest improvement over v1.0. None of the 25 items killed in the v1 review has come back; every one is either fixed, withdrawn in Section 17, or relabelled.** The two-observer rebuild honours the author's correction, qQq is never written as math, the labels are mostly right, and the negative results are reported plainly.

**But the paper has inherited one false sentence from the v1 review, carries one definitional conflict in its new Section 7, and overstates in the abstract what Section 7 and the P1 refit show.** Specifically:

1. The "135 degree hyperbola axis is a plotting artefact, rescaling F by 2 gives 125.26 degrees" line (Section 4, Section 17, Appendix A #9) is wrong. The axis of (F + 1)(n - Q) = -Q is 135 degrees at every scale of either axis; the quadratic part is x·y, whose eigenvectors are (1, 1) and (1, -1) for every rescale (reviewer check 6: vertex direction 135.00 degrees at scale 1, 2 and 10). The v1 reviewer's 125.26 was an error and v2 copied it. The conclusion (the angle carries no information about Q) still stands, for a different reason: every hyperbola with horizontal and vertical asymptotes has this axis. It is [structure], not an artefact.
2. Section 7 uses the symbol Omega_A for two different things. D8 defines an observer's personal scale as the scale of that observer's own chart (Omega_A(A) = 1 always). Theorem 7.4 and abstract item 4 then say "each observer's scale is 1 - (l/Q)^2", which is the scale of a third chart (the focus chart) evaluated at the observer. Under D8 that number is 1 for every observer and every focus (reviewer check 2).
3. Every theorem in Section 7 holds for any sphere and any Q (reviewer check 1: Theorem 7.4 is Theorem 5.1 with the observer renamed P; Theorem 7.2 is the definition ratio |XA|^2/|XB|^2). Theorems 7.2 to 7.5 are labelled [checked] without [structure], and the abstract lists "the scale results built on it" as theory-specific content. They are not. The theory-specific part of Section 7 is the reading of Postulate IX through them, and the paper already labels that part [reading].
4. The abstract's one empirical sentence ("The only empirical refit available ... agrees") overstates P1R, whose own verdict is "the data agree with his reading but do not yet single it out" and whose blind-walking figure is five series, four from one study, out to 11 m.

What survives as theory-specific is listed in Section 3 below. It is the same short list as in v1 plus the boost reading of the fold line.

**Must-fix: 6. Should-fix: 12. Notes: 6.**

---

## 1. MUST-FIX

### M1. Sections 4 and 17, Appendix A #9: the 125.26 degree sentence is false.

Location: Section 4, paragraph "Not retained"; Section 17 table row "3/4 gives a 135 degree torque"; Appendix A row 9.

What is wrong: "That angle depends on drawing n and F in equal units. Rescaling F by 2 gives 125.26 degrees." Reviewer check 6: the conic (y/s + 1)(x - Q) = -Q has quadratic part x·y/s, eigenvectors (1, 1) and (1, -1) for every s; the vertex direction from the centre is 135.00 degrees at s = 1, 2, 10. Only a non-orthogonal plot changes it. The v1 review's F7 was mistaken; v2 inherited the error and cites a script that is not in the folder.

Exact fix, Section 4: "Not retained as a Q-specific angle: the graph of F is a rectangular hyperbola (asymptotes n = Q and F = -1), so its axis points at 135 degrees for every Q and at every scale of either axis, as it does for every curve xy = c. The angle belongs to the shape of a hyperbola, not to Q. [structure]". Section 17: replace "The 135 degree hyperbola axis was a plotting artefact" with "The 135 degree hyperbola axis is generic to every rectangular hyperbola." Appendix A #9: label "structure", checked by `whitepaper-v2-review-checks` check 6 (or add the one-line eigenvector check to V2).

### M2. Section 7 (Theorem 7.4, Corollary 7.5, abstract item 4): Omega_A means two different things.

Location: D8, D9, Theorem 7.2, 7.3 (own charts) versus Theorem 7.4, Corollary 7.5, abstract item 4, Section 18 Q4 (shared focus chart).

What is wrong: By D8, Omega_A(X) is the scale of A's own chart at X, so Omega_A(A) = 1 for every observer. Theorem 7.4 writes Omega_A = cos^2(phi/2) for the same observer, meaning the focus chart's scale at A's position (reviewer check 2: 0.933, 0.500, 0.067 at phi = 30, 90, 150 degrees versus 1.000 under D8). Theorem 7.3 and Theorem 7.4 therefore answer two different questions ("where do A's and B's own charts agree" versus "where must a third chart be centred so that it is equally scaled at A and B") with the same words "share scale".

Exact fix: add D8' "Scale in a shared chart: Omega_P(X) is the scale of the focus chart at P evaluated at X." Write Theorem 7.4 and Corollary 7.5 with Omega_P(A), Omega_P(B). Abstract item 4: "in a shared focus chart, the chart's scale at each observer is 1 - (l/Q)^2, with l that observer's distance from the focus, so the chart is equally scaled at both only when the focus sits on the pair's mirror." Section 18 Q4: same substitution.

### M3. Abstract (last paragraph) and Theorems 7.2 to 7.5: generic results presented as theory-specific.

Location: abstract "The theory-specific content is the identification above, the scale results built on it, ..."; labels of 7.2, 7.3, 7.4, 7.5.

What is wrong: reviewer check 1 (sympy, symbolic Q): Omega = |XH|^2/Q^2 = cos^2(phi/2) = 1 - (l/Q)^2 = (Q - n)/Q with n = l^2/Q is Thales on any sphere; "equal scale iff equal distance from P iff P on the bisector" is the monotonicity of cos^2. Theorem 7.2 is |XA|^2/|XB|^2 by definition of the two inversions. None of this depends on Q or on the fold.

Exact fix: label 7.2, 7.3, 7.4, 7.5 "[checked], [structure]" as 7.1 and 7.7 already are. Abstract: "The theory-specific content is the identification above, the reading of the author's scale statement through generic inversion theorems (Section 7), the choice among four loop vessels (left open), one numerical reading at the fold point 138 (135.18 degrees, a near-hit, not a lock), and four predictions, none yet confirmed."

### M4. Abstract: "The only empirical refit available ... agrees".

Location: abstract, paragraph beginning "Q itself is then a ratio-free quantity"; also Section 8 "Empirical side".

What is wrong: P1R's own verdict is "the data are consistent with his reading" and "they do not yet single it out", and "Q: not seen". A power law fitting better than a pole law is standard psychophysics (P1R, [cited]). "Agrees" reads as confirmation. The blind-walking figure sigma = 0.509 is the median of five series (0.479, 0.482, 0.509, 0.527, 0.542; reviewer check 16), four of them from Baxter 2021 at 11 m or less, with no error bar in the paper.

Exact fix: "The only empirical refit available (perceived distance, 0.4 m to 4.8 km) is consistent with this and does not single it out: perceived distance follows a constant-rapidity power law, blind walking's exponent sits near the balance (median sigma = 0.509 over five series, range 0.48 to 0.54, four from one study), and no finite Q earns its parameter."

### M5. Appendix A rows 9 and 58 cite a script that is not in the folder.

Location: Appendix A #9 "reviewer's check, reported in whitepaper-review F7"; #58 "reviewer's check, reported in whitepaper-review F1; TL".

What is wrong: Section 0 defines [checked] as "A script in this folder verifies it." The v1 reviewer's checks lived in a scratchpad. Row 9's claim is also false (M1). Row 58's claim (q^2 image is a one-step turn, not -1) is true but TL does not test it; the v1 review noted TL's report carried the -1 slip.

Exact fix: both are now in `whitepaper-v2-review-checks_v1.0_11-09-2026.py` (check 6 and check 7: zeta^(q^3) = exp(-2 pi i/p) = 0.7660 - 0.6428i for L(9,2), 0.99999 - 0.00363i for L(1729,12), never -1). Cite that file, or paste the two lines into V2.

### M6. Section 11 (row D) and Section 14: "135 degrees + 12 small steps" is a property of one label, stated as a property of the space.

Location: Section 11 table row "Step angle, second axis", column D; LC section 2.

What is wrong: the paper itself says (Section 11, third common fact) that the twist label is a presentation. The D twist class is {1873, 5199, 8633, 11959} (reviewer check 4). The second-axis step is 135.312 degrees for label 5199 only; the equivalent labels give 48.748, 224.688 and 311.252 degrees (reviewer check 16b). Same for C: label 12 gives 2.49855 degrees, label 144 gives 29.98 degrees. The row reads as intrinsic.

Exact fix: head the row "Step angle, second axis (label as presented)" and add to the D cell "(labels 1873, 8633, 11959 give 48.75, 224.69, 311.25 degrees)". In Section 18 Q1 do not describe D by this angle.

---

## 2. SHOULD-FIX

### S1. Section 13: the pre-registration argument for p = 0.0016 does not survive the paper's own next bullet.

"These hold only because 137 was chosen earlier for another reason (alpha)" is followed by "At alpha^-1 = 137.036 itself, theta = 97.63 degrees" (reviewer: 97.62 at 137.035999). The quantity pre-chosen (alpha) gives no hit; the hit is at the integer centre 138, a second look. The look-elsewhere set is at least {alpha^-1, 137, 138}, so the honest rank probability is a few times larger. Fix: "The rank probability is p = 0.0016 for 135 degrees (2 of 1225) and 0.0065 for any multiple of 45 degrees (8 of 1225), before correcting for the fact that alpha^-1 itself, the quantity first chosen, gives 97.6 degrees; the integer 138 was a second look." The [reading] status already given is right.

### S2. Section 12.3: the printed state series rounds the void.

Reviewer check 8: 7·sin^2(pi k/8) at k = 2 and k = 6 is exactly 3.5 = Q/2, the Q = 7 void. The printed "0 1 4 6 7 6 4 1" rounds 3.5 up to 4. Say so: "(the k = 2, 6 values are exactly 3.5, the void, rounded to 4 here)". Also cite the scaling-number-line file that defines the series; V2 S4.f reconstructs the formula without a source.

### S3. Section 7.7 and Appendix B: two standard identities listed as prior Epoch research.

"Compton times gravitational radius = l_P^2 for every mass" and "r_e : lambda_C : a_0 in ratio alpha" are textbook identities, not project results. The paper labels them [structure] (good) but Appendix B files them under "Prior Epoch research considered, 10-29-2026". Add "(standard identity, recomputed)" in both places so the project is not credited with, or blamed for, them.

### S4. Section 7.7: "now forced by the swap rather than chosen".

R^2 = r_A·r_B is forced once the perceiver's operation is modelled as an inversion that swaps locus and object. That modelling is a choice. Fix: "forced once the perceiver's operation is taken to be the swap inversion".

### S5. Abstract: "Q itself is then a ratio-free quantity" and "can be read only by counting cells".

"Ratio-free" is undefined. Section 8.2(a) itself says Q is readable against an outside ruler. Fix: "Q is invisible to every ratio on the smooth line; it is read against an outside ruler, or by counting cells on the discrete line."

### S6. Abstract: "that factor is the 1/2 of the critical line".

Stated as fact in the abstract; Proposition 4.7 calls the zeta link "a likeness of form" and [reading]. Fix: "which the paper reads as the 1/2 of the critical line".

### S7. Theorem 10.3 is called a theorem and has no proof.

The paper says "No symbolic proof was written." Call it "Proposition 10.3 (numerical)" or "Observation". The numbers are right (reviewer check 11: the three round closures satisfy (1 + 2cos a)(1 + 2cos b) = -1 to 1e-6; ideal case alpha = 130.6463 degrees, l = 0.543535, |k| = 1.722084; closures p = 5, 8, 30 only up to 2000).

### S8. Section 8 "Empirical side" and Section 16: state the walking sample.

Five series, four from one study, max distance 11 m, range sigma 0.48 to 0.54. One clause.

### S9. Section 11 "82% of moduli": say what was counted.

Reviewer check 4: 1641 of 1998 moduli from 3 to 2000 have -1 not a square, 0.821. The row should say "(the share of moduli for which -1 is not a square)".

### S10. Section 11 and Section 14: the diameter pi/2 proof can be stated in one line instead of sampled.

Reviewer check 12: the sum over the deck group of the matrices g is zero (both characters are nontrivial), so for any x, y some g has <x, g y> >= 0, so the distance is at most pi/2; the pair (1,0), (0,1) attains it. This holds for every L(p,q) with p >= 2. Replace "sampled 89.63 to 89.92" with this argument and the label [structure].

### S11. Section 7.1(b) versus D4 and D6.

D4 fixes the chart radius at Q and D6 at |AB|. Proposition 7.1(b) then says absolute Omega depends on a free radius r. Say that D4 and D6 are the diameter pin and that the radius is the observer's unit, left free in 7.1 on purpose.

### S12. Section 4.2 and 5.4: "the 4/Q of Proposition 4.2 times pi".

4Q/(Q^2 - 1) tends to 4/Q; the leak step is exactly 4 pi/Q. The two agree only in the limit. Say "the limit 4/Q of the void gap".

---

## 3. Theory-specific versus structure, with the arbitrary-Q test

| Claim | Holds for | Status |
|---|---|---|
| F = stereographic chart; Omega = 1/(1 + F) = focus law = moon law = bubble law (5.1, 5.2) | any sphere, but the identification of the author's four earlier laws as one map is his | theory-specific, exact |
| Two-observer rebuild, shared mirror, H* at Q cos(theta/4) (6) | any two points on any sphere (reviewer check 14 at theta = 30, 100, 170) | structure; the correction it honours is his |
| Omega_B/Omega_A = F_AB; equal iff on M_AB; focus law 1 - (l/Q)^2 (7.2 to 7.5) | any sphere, any Q (reviewer check 1, symbolic) | structure, mislabelled (M3) |
| No absolute scale in ratios (7.1) | any homogeneous geometry | structure, labelled |
| Fold line is a boost, speed (Q - 1)/(Q + 1) = m/(m + 1), rapidity ln(Q)/2, screw -Q (10.2) | every Q (reviewer check 3, symbolic; never a line value for even Q) | structure, labelled; the reading of 3/4 as a speed is his |
| Diameter/radius factor 2 (8.1) | any Q | structure |
| Q = 1 + 1/F_min on the discrete line (8.2) | any Q | structure |
| 135 degree hyperbola axis (4) | every rectangular hyperbola, every scale | structure, wrongly called an artefact (M1) |
| L(13832, 5199): 27 twists with q^3 = -1, class {1873, 5199, 8633, 11959}, 5199 = 12 mod 1729 = 7 mod 8, antipode at 6916, 1729 steps = 45 degrees (11) | arithmetic (reviewer check 4) | checked; the construction is a choice; the 135 degree row is label-dependent (M6) |
| Chirality of all four (11) | 82% of moduli | structure |
| theta(t_alpha) = 135.1807 degrees, chi phase 89.6386 degrees; one twin closer to 135, seven closer to some 45k (13) | one number (reviewer check 5 and 17 from the twins CSV: 27917 at 0.1645, 137 at 0.1807) | the one specific reading; p-value needs S1 |
| t(p) = (p + 1)^2/2 - 1/6 - 2/(45(p + 1)^2) (13) | reviewer check 5: residual -2.33384e-6 vs predicted -2.33378e-6 | checked |
| 1723, 1728, 1733 fold coordinates; 1723 + 1733 = -2 mod 1729; 73·137 = 10001; order of 10 mod 137 is 8 (12) | arithmetic (reviewer check 13) | structure |
| Planck and electron geometric means (7.7) | standard identities (reviewer check 15) | structure, misfiled (S3) |
| P2 21.711 degrees, P3 0.5414 (16) | reviewer check 10 | checked |
| P1 reinterpreted: power law = squeeze turn | any power law | structure; the fold reading of n is his |

**Bottom line.** Theory-specific content after this review: (a) the identification of the author's four earlier perception laws with one stereographic map, (b) the reading of his scale statement and his "Q is both" through generic inversion theorems, (c) the reading of the fold line as a boost whose speed at Q = 7 is 3/4, (d) the loop choice (open, his), (e) the 135.18 degree near-hit, (f) P1 to P4, none confirmed. Everything else in Sections 4 to 12 is structure that any inversion geometry supplies, and the paper mostly says so.

---

## 4. Withdrawn items: none returned

Checked against the v1 review's 25 findings: F1 (-1 slip) fixed in 11 and 17; F2 (twin statistic) fixed in 13; F3 (precision) tolerances stated; F4 ("perception is shared") withdrawn in 17, model-only in 6.8; F5 (H*) in 6.4; F6 (cited vs checked) in 11; F7 wrongly adopted (see M1, the conclusion is kept, the reason must change); F8 to F25 all addressed where they belong. qQq is nowhere written as math. The c(L) speed stays withdrawn. The Klein vessel stays withdrawn. The M7 pi lock and the Mersenne spiral stay withdrawn.

---

## 5. Notes

N1. Section 10.3 table and Proposition 10.5 reproduce on the reviewer's own scan (closures 5, 8, 30 only; reviewer check 11).

N2. Section 11 "Fold point 138 lands on 28.73 degrees in C, 3.59 degrees in D" reproduces (reviewer check 13).

N3. Section 11 "135 degrees reachable: C no, nearest 134.92192 (648 steps); 649 steps = 135.13013" reproduces.

N4. Section 4.2 gap 7/12 at Q = 7 and Q·gap - 4 = 4/(Q^2 - 1) = 1/12 reproduce exactly (reviewer check 9).

N5. Postulates II to IX are quoted verbatim against the shared brief, typos preserved. Postulate I is marked paraphrased. Good.

N6. The paper contains no em-dashes and no legacy residue-theorem name. Good.

---

## 6. Reviewer's run log

```
whitepaper-v2-verification        27 groups, ALL CHECKS PASSED   exit 0
loop-choices-tested               exit 0
tetrahelix-hyperbolic-turns       exit 0
q-duality-polarity                exit 0
gap-1723-1733-check               exit 0
two-observer-lens                 exit 0
pif-p1-reexamined                 exit 0
whitepaper-v2-review-checks       50 lines, exit 0 (checks 1 to 17 as quoted above)
```

[1 = -1]
