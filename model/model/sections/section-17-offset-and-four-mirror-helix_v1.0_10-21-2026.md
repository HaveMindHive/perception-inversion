## 17. The one-unit offset and the four-mirror helix (10-21-2026, check: `scripts/offset-and-four-mirror-helix_v1.0_10-21-2026.py`, 107 checks, ALL PASS)
Q = 7, 10, 13, 19, 30, 91, 1729 (odd and even), plus symbolic Q wherever sympy can close it. Exact Fractions or sympy throughout; the few float checks give their tolerance. Light only. No polarity is assigned anywhere.

**Checks stated first.** Each item below names what would count as a failure; the script tests exactly that.
- Offset: does any construction put the dipole ends on 0 and Q, make reciprocity (x ↔ Q-x) its exact flow reversal, and make the closure -n ~ 2Q-1-n and the folds kQ-1 exact symmetries or levels? Fail = any inexact identity.
- Helix: is the second (turn) pair of mirrors supplied by the line? Fail = it needs a free choice. Are orders helix levels? Is some natural member only slightly conical?
- Round trip: inbound on the map, outbound on its point reflection, speed = log-slope. Fail = anything other than 2d/c.

Notation: G(n) = Qn/(Q+n) = Q·S⁻(n) is Abdelkader's map measured from the observer (section 1). A(n) = n + Q is RAMTORQ's order restart. D(n) = n/Q is PIF's dilatation. R_c(n) = c - n.

### 17.1 What the one unit is
In the inverted coordinate **u = Q/n**, every map in the model is affine (exact, symbolic):

| map | in u |
|---|---|
| G (Geocosmos) | u → u + 1 |
| D (dilatation) | u → Qu |
| S⁺ | u → Q(u - 1) = D∘G⁻¹ |
| S⁻ | u → Q(u + 1) = D∘G |

So **the "-1" in S⁺ is one Geocosmos step**. Three more exact identities name the unit:
- R_Q∘R_(Q-1) = n → n+1. Reciprocity and the S⁺ flow-reversing mirror differ by the counting step.
- Seen through the inversion of radius √Q (rR = Q, PIF's geometric-mean radius between 1 and Q), the counting step n → n+1 **is** G.
- Seen through Abdelkader's own inversion of radius Q (rR = Q²), G **is** the order restart A.

The unit, the Geocosmos and the order restart are one move seen through different mirrors.

### 17.2 The corrected passage T (offset moved to the edges)
**T(n) = Qn/(Q² - (Q-1)n)**. All of these are the same map (exact):
- T = G∘S⁺: the fold, then Abdelkader's mirror.
- T = Q·(S⁻∘S⁺): both sides of the line, read back in position units. This is option (b).
- T = G∘D∘G⁻¹: PIF's dilatation seen through the Geocosmos. G sends infinite distance to Q, so **the singularity Q is infinity seen through Abdelkader's mirror**.
- T = φ S⁺ φ⁻¹ with φ(n) = Qn/(Q-1): a change of unit, not a shift.

Properties:
- Fixed points exactly 0 and Q. Multipliers 1/Q and Q, the same pair as S⁺.
- S⁻∘S⁺ alone has its far end at Q+1. S⁺ has Q-1. T sits exactly between, at Q.
- On fold values, S(T(n)) = S(n)/Q. The cylinder coordinate is simply ζ = ln S, and one passage is a height step ln Q. The two Apollonius mirrors |S| = Q^(1/4) then Q^(-1/4) build T (rel. err 2e-15).
- **Reciprocity x ↔ Q-x reverses T exactly** (R T R = T⁻¹). x ↔ Q-1-x does not. The mirror plane is the line Re x = Q/2. Unity (S = 1) and infinite distance (S = -1) both lie on it.
- P_T(x) = Qx/(2x-Q), i.e. S → -S, commutes with T and **swaps unity Q/2 and infinite distance exactly at every Q**. Section 10 had this only as a large-Q limit.
- **RAMTORQ's own fold values live on T's cylinder.** F(n) = |n|/|Q-n| (Def. 6.1) is exactly |S| = e^h, the height on T's cylinder. The absolute value is what drops the arc. It is not the height on section 10's S⁺ cylinder at any tested n.
  - The fold reciprocal pairs kQ-1 ↔ 1-(k-1)Q are h ↔ -h, reflection in the height-0 mirror.
  - The folds telescope: F(Q-1)·F(2Q-1)···F(kQ-1) = kQ-1.

**The offset is not deleted. It moves (pole theorem, exact).** Any passage that fixes the perceiver, with far end p and multiplier μ, has its pole (the light horizon) at p/(1-μ), never at p.
- S⁺: end Q-1, pole Q.
- T: end Q, pole Q²/(Q-1) = Q + Q/(Q-1).
- Over k windings the poles go to Q-1 (S⁺) and to Q (T). No finite passage has both on Q.

"The straddler that cancels reappears as the gap."

**(a) The half-unit shift** y = n + ½ centres S⁺'s ends (½, Q-½) on Q/2. But fold-value reciprocity then moves to Q+1-y. Since R_Q∘R_(Q-1) is a translation, no affine change of coordinates can delete the unit.

**(d) Origin-sphere.** The passage n → (1-ρ/a)S⁺(n) has its far end at Q-(1-ρ/a). The "1" is Abdelkader's scale factor. Removing it needs ρ = a, which collapses the map (its multiplier becomes 0).

### 17.3 Cells of width 1 (option c): Q vs Q-1 = edge vs cell
Reflecting a cell [m, m+1) about the edge e gives the cell 2e-1-m (bookkeeping identities, checked):
- About Q/2: n → Q-1-n. This is S⁺'s flow mirror. **Reciprocity about Q/2 on edges is the S⁺ mirror on cells.**
- About Q: n → 2Q-1-n, RAMTORQ's closure partner.
- **Structural fold kQ-1 = the perceiver's cell 0 reflected in the mirror at kQ/2.** Singularity kQ = the edge 0 reflected there. Odd k gives the unity mirrors, even k the singularity mirrors (k = 1..39 checked).
- Label the negative side by its inner edge, as a mirror image of the positive side. Then "-n ~ 2Q-1-n" is just the two edge mirrors at 0 and Q (period 2Q). With left-edge labels on both sides it is one cell off, and that is the "-1".
- **Answer to section 10's open question.** For odd Q the now is the self-mirror cell [(Q-1)/2, (Q+1)/2]. Its width is 1 in position and 4Q/(Q²-1) in fold value. **The one-unit offset and the 4/Q now are the same cell at two scales.** For even Q the now is an edge.

### 17.4 Closure becomes an exact symmetry: pair the passage with the order restart
Section 10 compared S⁺ alone with RAMTORQ. Add the restart. **E = A∘S⁺** (fold passage, then order restart). Its converging-side twin is E' = A⁻¹∘S⁻ = (n → -n)∘E∘(n → -n). All of the following are exact and symbolic in Q:
- **n → 2Q-1-n reverses E: R E R = E⁻¹.** (2Q-n, Q-n and Q-1-n do not.)
- **The identification n → n + (2Q-1), i.e. -n ~ 2Q-1-n, carries E' onto E⁻¹.** The converging side running forward is the diverging side running backward. RAMTORQ's cylindrical closure is exact here, literally as written.
- A = R_(2Q-1)∘R_(Q-1), and R_(Q-1)∘S⁺ is an involution. So E is two involutions: (closure mirror)∘(flow mirror∘fold).
- **The E-orbit of the perceiver is 0 → Q → ∞ → Q-1 → 2Q-1** (all Q tested): perceiver, singularity, infinite distance, the first fold (S⁺'s dipole end), then the closure partner. The orbit is a palindrome under 2Q-1-n, centred on ∞.
- E(Q - 1/k) = (k+1)Q - 1 for k = 1..29.
- **E is elliptic: a pure turn with no climb.** tr²/det = 1/Q. The turn per step is 2·arccos(1/(2√Q)): 158.2° at Q = 7, 169.5° at 30, 178.6° at 1729. It has no period ≤ 60 at any tested Q.
  - Its axis passes through (2Q-1 ± i√(4Q-1))/2, which stands on the closure mirror Re n = Q-½.
  - The real distance line is one of its latitude circles. **Section 9's guess "repeating goes round the circle" is true for E**, though it is false for S⁺ alone.
- **Corrected (edge) world:** n → 2Q-n reverses A∘T exactly (period 2Q, so the closure is 2Q, not 2Q-1).
  - A∘T has tr²/det = 4/Q, and its axis passes through Q ± iQ/√(Q-1).
  - It closes only at Q = 2 (period 4) and Q = 4 (period 3) among those tested.
  - At Q = 3 its half-angle is arccos(1/√3) = 54.7356°. This is recorded raw, with no reading.

**Verdict on task 1.** The closure and the folds kQ-1 are exact in both worlds once the order restart is included:
- S⁺ (cell) world: closure 2Q-1, folds kQ-1.
- T (edge) world: closure 2Q, singularities kQ, and reciprocity = flow reversal.

The two worlds differ by exactly one Geocosmos step (S⁺ = G⁻¹∘T). **Type theorem:** a translation (orders, closure) is parabolic and a passage is hyperbolic (tr²/det (Q+1)²/Q vs 4). So no coordinate change makes a translation a symmetry of the passage alone. The orders are **not** levels of the climb: kQ-1 and kQ pile up at h = 0 in both worlds (checked). They are exact as mirror images (17.3) and as the turn E (17.4).

### 17.5 Four-mirror helix
- **The turn pair is supplied by the line.** For the dipole (0, Q) the two meridians are fixed by 0 and Q alone:
  - the real line itself (arg S = 0);
  - the circle on diameter [0, Q], centred at unity (arg S = π/2).

  Their composite is P_T (S → -S), a half-turn.
- **The helix.** Two Apollonius mirrors plus this pair give H: S → -S/√Q, and **H∘H = T exactly**. This is the m = 1 helix with pitch ln Q per turn. H has real negative tr²/det (-1.02 at Q = 7, -39.6 at 1729), so it is never a two-mirror map.
- **Turn quantum π.** Because the two line meridians are orthogonal, each turn pair gives exactly π, so **m = j/2**. Integer m gives the passage T. Half-integer m gives T∘P_T, which swaps unity and infinity every passage. The line quantizes m but does not fix it.
- **The S⁻ pair is not a turn pair.** S⁻∘S⁺ is four real mirrors and is hyperbolic (tr²/det = (Q²+1)²/Q²), with its far end at Q+1. It climbs and never turns. In general, mirrors orthogonal to the line give only climbs (hyperbolic), turns about another axis (elliptic, like E), or half-turn helices (negative determinant).
- **So the helix is not an add-on.** Its four mirrors (the two Apollonius mirrors, the line, and the unity-centred circle through perceiver and singularity) are all determined by 0 and Q.

### 17.6 Conical
- About a dipole end, the radius ratio per turn is **Q^(1/m)** (checked). With line-supplied mirrors:
  - m = ½ gives Q²;
  - m = 1 gives Q;
  - m = Q gives Q^(1/Q): 1.32 at Q = 7, 1.050 at 91, **1.0043 at 1729**.

  m = Q (one turn per cell; admissible because it is an integer) is the only member that is slightly conical, and only for large Q. Nothing derived selects it.
- **E is exactly cylindrical** (zero climb). A slightly conical helix is a near-elliptic loxodromic: E plus a small climb along E's own axis. That climb needs Apollonius circles of E's complex axis points, which the line does not supply. **The two natural ends are strongly conical (the climb) and exactly cylindrical (the turn). Abdelkader's "slightly conical" sits between them, and no line-supplied member lands there except m = Q at large Q.**
- In the sphere embedding (poles at 0 and Q) the latitude radius is sech h, which is stationary at the now (h = 0). Any helix is least conical where it crosses the mirror plane.
- Abdelkader's Sun radius varies over the year (2.61 vs 2.44 m). It goes out and back, which a single loxodrome cannot do. Matching it would need reflection between two height mirrors. **Not built.**

### 17.7 Round trip (task 3)
The rule is: inbound on the map, outbound on its point reflection, speed = log-slope. The round trip is **exactly 2d/c** for:
- the whole T family at any multiplier μ (all windings and complex branches, symbolic);
- T, S⁻∘S⁺, (1-ρ/a)S⁺, H (m = 1) and T∘P_T (m = ½);
- exact Fractions at every Q.

The lag is d(P-d)/(cP) with P = the pole:
- T: Q²/(Q-1);
- H: Q√Q/(√Q+1);
- m = ½: Q²/(Q+1).

**Real issue found:** for E (which moves the perceiver to Q) the absolute log-slope rule **fails**, with an excess of -4Qd/c. Taking the log-slope from the perceiver's image, f(d) - f(0), restores 2d/c and gives S⁺'s lag d(Q-d)/(cQ), because the restart is a relabelling. That choice is flagged, not imposed.

### Open (tUrUq's call)
- Which world is the construction, the cell world (S⁺, closure 2Q-1) or the edge world (T, closure 2Q)? They differ by one Geocosmos step. Or are both the dipole seen from inside and outside its own cell?
- Light horizon on Q (S⁺) or dipole end on Q (T)? The pole theorem forbids both at any finite passage.
- What sets j in m = j/2? Is m = Q (one turn per cell) meant?
- The turn E has its own axis on Re n = Q-½. What is it in perception? Its turn angle is irrational at every Q ≥ 2 (half-angle at Q = 3 for A∘T is 54.7356°, raw).
- Is the relative log-slope rule for perceiver-moving maps right?
- Polarity: which side or chirality is which, and what the E-orbit order 0 → Q → ∞ → Q-1 → 2Q-1 means.
