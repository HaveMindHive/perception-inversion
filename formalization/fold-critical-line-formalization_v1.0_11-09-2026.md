# Fold line and critical line: formalization (v1.0, 11-09-2026)

Scripts (run 11-09-2026, all asserts pass):
- `fold_critical_line_theorems_v1.0_11-09-2026.py` gives the exact checks, Q = 2..400. Output is in `fold_critical_line_results_v1.0_11-09-2026.json`.
- `fold_angle_pysr_v1.0_11-09-2026.py` gives the PySR angle search, Q = 3..200, niterations = 100. Output is in `fold_angle_pysr_results_v1.0_11-09-2026.json`.

## 0. Verdict

- **The fold line is formal.** Every algebraic claim about F(n) = n/(Q-n) holds exactly for every Q from 2 to 400. That covers balance at sigma = 1/2, the odd-Q void, the 1/F mirror, the fixed points and the inversion identity. Two new exact results tie [1 = -1] to the line:
  - The mirror swap has exactly two fixed points, +1 (the balance, sigma = 1/2) and -1 (the point at infinity, sigma = infinity).
  - Every mirror pair (F, 1/F) is harmonically separated by +1 and -1.
- **135 deg does come from the fold line, but it is generic.** The graph of F is the rectangular hyperbola (F+1)(n-Q) = -Q. Its symmetry axis points at exactly 135 deg for every Q. So does the mirror line n + m = Q in the (standard, mirror) plane. Nothing makes Q=7 special here.
- **The Q=7-specific 135 deg is not derived.** It comes only from the doc's step of multiplying 3/4 by pi. That reading equals 180 - 360/(Q+1), the inner angle of a regular (Q+1)-gon, and it gives 135 deg at Q=7 and also at Q=14 (where 6/8 = 3/4). No other natural angle of the line gives 135 deg at Q=7.
- **The Maxwell reading is a picture, with one formal piece.** If you read F+1 = Q/r as a 3D radial potential (r = Q-n), it is exactly a point source of charge Q sitting at the 1/0 node: the Laplacian is 0 everywhere else and the flux is 4*pi*Q. The 0/1 node is not a div B = 0 node. It is the 1/0 node as seen from the mirror side.

## 1. Pre-registered tests (written before running)

Objects: tUrUq's asymmetric mirror line F(n) = n/(Q-n), sigma = n/Q, mirror swap n -> Q-n (sigma -> 1-sigma).
Domain: every integer Q from 2 to 400 (odd, even, prime, composite), every n from 0 to Q, exact `Fraction` arithmetic.

**T-A (algebra, exact).** Each of these is checked for every (Q, n). One failure kills the claim.
- A1 F = sigma/(1-sigma).
- A2 F(Q-n) = 1/F(n) for 0 < n < Q.
- A3 F = 1 iff n = Q/2, so an integer balance exists iff Q is even.
- A4 Odd Q = 2m+1: the two fractions on either side of 1 are m/(m+1) and (m+1)/m. Their product is 1. Their gap is 4Q/(Q^2-1). Q=7 gives 3/4, 4/3, gap 7/12.
- A5 F(n) = n only at n = 0 and n = Q-1.
- A6 (F+1)(Q-n) = Q.
- A7 The cross-ratio (F, 1/F; +1, -1) is -1 for every mirror pair.
- A8 As a Mobius map on the projective line, sigma -> F sends sigma = 1/2 to F = +1 and sigma = infinity to F = -1. The swap F -> 1/F has exactly two fixed points, +1 and -1.

**T-B (135 deg torque).** A candidate angle counts as DERIVED from the fold line only if:
(i) it is built from the fold line's own structure (its graph, its vectors (n, Q-n), its Mobius maps, its cross-ratios), and not by multiplying a fraction by pi;
(ii) it gives exactly 135 deg at Q=7.
For each candidate we also record whether it is **Q=7-specific** (135 deg only at Q=7) or **generic** (135 deg at every Q).
Dead outcome: no candidate satisfies (i) and (ii). Then the 135 deg is reported as "not derived from the fold line".
PySR check: give PySR (features Q, m, F(m), F(m+1), parity) each candidate angle over odd Q from 3 to 199. It should recover each closed form. Then ask PySR for the doc's reading, 180*F(m), to see what law it gives. Pass for a candidate: PySR's best low-complexity equation has MSE < 1e-8 and gives 135 at Q=7.

**T-C (Maxwell reading).** The doc sequence ..., 3/-2, 2/-1, 1/0, 0/1, -1/2, ... is a/(1-a), which is F at Q=1.
- C1 1D discrete divergence DeltaF(n) = F(n+1)-F(n). Gauss-type source structure means: DeltaF is 0 away from one node and nonzero only at it. Dead if DeltaF is nonzero at every regular node.
- C2 3D radial reading: F+1 = Q/r with r = Q-n. Claim: the radial Laplacian is exactly 0 for r != 0 and the flux through a sphere is 4*pi*Q. Exact via sympy.
- C3 "0/1 node gives div B = 0": dead if node n=0 is not special for divergence in any of the readings above.
- C4 2D (standard, mirror) plane: F = n/m = tan(theta). Check that grad(theta) has zero divergence everywhere off the origin and circulation 2*pi around it, while grad(ln r) has flux 2*pi.

## 2. Results

### 2A. Algebra (T-A): every check passed, Q = 2..400, all n
All of A1 to A8 hold with no exceptions. Extra checks that also passed:
- **Even Q = 2m.** 1 is hit at n = m. Its neighbours are (m-1)/(m+1) and (m+1)/(m-1). Their product is 1 and their gap is 8Q/(Q^2-4).
- **Where 3/4 sits.** 3/4 is on the line exactly when 7 divides Q (at n = 3Q/7). It is the last fraction below 1 only at Q=7 (odd, void) and Q=14 (even, 7/7 hit). Example: Q=1729 straddles 1 with 864/865 and 865/864, gap 1729/747360 (Q^2-1 = 1728*1730).
- **The step n -> n+1 in F coordinates.** It is the Mobius map F -> ((Q+1)F+1)/(Q-1-F), with trace^2/det = 4. That makes it parabolic: a pure shift with no built-in rotation angle.

### 2B. Angles at the Q=7 void (a = 3/4, b = 4/3)
| candidate angle (from the fold line) | Q=7 | 135 deg at |
|---|---|---|
| atan(a) / atan(b) | 36.870 / 53.130 | none |
| angle between vectors (3,4) and (4,3) | 16.260 | none |
| atan(a)+atan(b) | 90 | none (always 90) |
| circle (Cayley) 2atan(a); arc between pair | 73.740; 32.520 | none |
| slope of F's graph at the void n=Q/2: atan(4/Q) | 29.745 | none |
| void seen from origin in the (n,F) graph | 4.399 | none |
| arg(a + ib) | 60.642 | none |
| arg of cross-ratio (a,b;+1,-1) | 180 | none (always -1) |
| **mirror line n+m=Q direction in the (standard, mirror) plane** | **135** | **every Q** |
| **symmetry axis of the hyperbola (F+1)(n-Q) = -Q** | **135** | **every Q** |
| doc reading pi*a (fraction times pi, not derived) | 135 | Q=7 and Q=14 only |

**PySR** (features Q, a, b, parity; Q = 3..200; best equation per target). Change from the pre-registration: the run used Q = 3..200 including even Q, so that the parity feature does something, and dropped m because m = Q//2 carries the same information. On the pre-registered pass bar (MSE < 1e-8 and 135 at Q=7), only T0 (generic) and T4 (stipulated) pass.
- T0, hyperbola axis: `135.0`, loss 0. Constant, generic.
- T1: `atan(a)*57.29578`, loss 3e-12. Recovered exactly; gives 36.87 deg at Q=7.
- T2, pair angle: approximated only (loss 1e-5, about 16.27 at Q=7). The exact form is 2atan(b) - 90. It is not 135 anywhere.
- T3: `atan(4.0006/Q)*57.287`, loss 3e-10. Recovered; gives 29.74 deg at Q=7.
- T4, doc reading: `a*180.0`, loss 2e-11. PySR finds nothing deeper than "the fraction times 180".

PySR found no low-complexity expression in the fold features that gives 135 deg at Q=7 other than the constant (generic) or 180*a (the doc's own stipulation).

### 2C. Maxwell reading
- **The doc's sequence is the fold line at Q=1.** ..., 3/-2, 2/-1, 1/0, 0/1, -1/2, ... is exactly F(a) = a/(1-a) with Q=1. The 1/0 node is the pole n=Q. The 0/1 node is n=0.
- **C1, 1D: dead.** The divergence is DeltaF = Q/((Q-n)(Q-n-1)), which is greater than 0 at every regular node. F rises on both branches. There is no localized source or sink, only the pole.
- **C2, 3D radial reading: exact.** F+1 = Q/r. The radial Laplacian is 0 for r != 0 and the flux is 4*pi*Q. This is exactly the point-source (Gauss) form, with charge Q sitting at the 1/0 node.
- **C3, the 0/1 node: dead as a div B = 0 node.** In 1D it is an ordinary node, and in 3D it is r=Q, also ordinary. What it really is: the pole of the mirror view 1/F. The residues are Res(F, n=Q) = -Q and Res(1/F, n=0) = +Q. On the fold circle, where n=0 and n=Q are the same point, the two cancel.
- **C4, 2D (standard, mirror) plane: exact.** F = n/m = tan(theta) labels the rays out of the origin. grad(ln r) has flux 2*pi, which is a source. grad(theta) has zero divergence and circulation 2*pi, which is a vortex. The two are the same field turned 90 deg. That gives a source/vortex pair, but at the origin 0/0, not at 1/0 and 0/1.

## 3. What is now FORMAL (exact, checked Q = 2..400)
1. F(n) = sigma/(1-sigma) with sigma = n/Q. Proof: divide the top and bottom of n/(Q-n) by Q.
2. F(Q-n) = 1/F(n). The swap sigma -> 1-sigma, the same form as s -> 1-s, is the swap F -> 1/F.
3. F = 1 iff sigma = 1/2 iff n = Q/2. An integer balance exists iff Q is even.
4. Odd Q = 2m+1: the void is straddled by m/(m+1) and (m+1)/m. Their product is 1, their gap is 4Q/(Q^2-1), and no fold fraction lies between them. Q=7 gives 3/4 and 4/3, gap 7/12.
5. Even Q = 2m: the neighbours of 1 are (m-1)/(m+1) and (m+1)/(m-1), gap 8Q/(Q^2-4).
6. F(n) = n only at n=0 and n=Q-1, the [1 = -1] positions.
7. Inversion identity: (F+1)(Q-n) = Q. Equivalently, 1/(F+1) + 1/(1/F+1) = (1-sigma) + sigma = 1.
8. **[1 = -1] on the projective line.** sigma -> F is the Mobius map [[1,0],[-1,1]]. It sends sigma = 1/2 to +1 and sigma = infinity to -1. The swap F -> 1/F has exactly the two fixed points +1 and -1. So the balance line and the point at infinity are the two fixed points of one mirror.
9. **Harmonic split.** The cross-ratio (F, 1/F; +1, -1) = -1 for every mirror pair.
10. The graph of F is the rectangular hyperbola (F+1)(n-Q) = -Q, centred at (Q, -1). Its symmetry axis points at 135 deg, for every Q.
11. The step n -> n+1 is parabolic (trace^2/det = 4), so stepping along the line carries no rotation angle.
12. F+1 = Q/r is a point source of charge Q at the 1/0 node: zero Laplacian elsewhere, flux 4*pi*Q. The pole residues are -Q (standard view) and +Q (mirror view, at n=0).

## 4. What stays a picture
- **Q=7-specific 135 deg torque.** 3/4*pi is "fraction times pi", equal to 180 - 360/(Q+1), the inner angle of an octagon at Q=7. That is a reading, not a derivation, and it also hits at Q=14. The Riemann-Siegel 135.18 deg at t_alpha is a separate near-hit (brief fact 3).
- **"Lifts the lines into 3D".** No formal mechanism was found. The step is a pure shift (theorem 11).
- **Gauss law from 1/0.** This holds only if you choose to read F+1 as a 3D radial potential. In 1D there is no source structure.
- **div B = 0 from 0/1.** Not supported. The 0/1 node is the mirror pole, and the only zero-divergence-everywhere field found is grad(theta) in the 2D plane, which belongs to all rays equally.
- **Curl and induction.** The only rotation-type object is the 2D vortex grad(theta) around the origin. Nothing ties it to the 1/0 to 0/1 transition.
- **The critical-line link** is an exact match of form (sigma -> 1-sigma and F -> 1/F are the same swap; |chi(1/2+it)| = 1 is known). It says nothing about where zeta's zeros are.

## 5. What a v6 doc could say instead (in tUrUq's terms)
- "The mirror line F = n/(Q-n) has two fixed points under the mirror: +1, the balance (sigma = 1/2), and -1, the point at infinity. That is [1 = -1] on the line itself. Every pair (F, 1/F) sits harmonically around them."
- "For odd Q the balance is a void between m/(m+1) and (m+1)/m. Their product is 1 and the gap is 4Q/(Q^2-1). At Q=7 the void is 3/4 to 4/3."
- "The line's graph is a hyperbola whose axis points at 135 deg, at every scale. The 135 deg is built into the mirror, not just into 7."
- "Read as a radial potential, the 1/0 node is a point source of charge Q. The 0/1 node is the same source seen from the mirror side, and on the fold circle the two charges, -Q and +Q, cancel."
- Drop: "the functional equation proves 3/4 makes a 3/4*pi torque", and "0/1 is the reason there are no monopoles".
