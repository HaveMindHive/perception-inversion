# 19. Discovery hunt: new structure in the two-mirror model (10-21-2026)
Check script: `scripts/discovery-hunt_v1.0_10-21-2026.py` (sympy + Fraction exact; floats only where stated). **4232 checks, ALL PASS.**
Q is free (tested at 4, 7, 12, 13, 19, 30, 91, 1729 and others). Light only. No polarity assigned: wherever a direction appears it is raw geometry, and which end is past or future stays tUrUq's call.

Status labels:
- **PROVEN**: exact algebra, true for every Q. The script checks it symbolically or exactly.
- **CHECKED**: exact or numeric checks over a stated range. No general proof is given.
- **SPECULATIVE**: a reading I propose. It is not derived.

I say where a result is only a re-description. This section does not cover the other open workstreams: the local-c fork, three-axis combination, the Q vs Q-1 offset and four-mirror helix, and PIF/paradox. Where a result touches one of them, I flag it and stop.

Ranked by strength.

---

## 19.1 The fold axes run the flow the other way (adelic counterflow)
**PROVEN.**

In the coordinate **v = 1/n - 1/(Q-1)**, one passage of S⁺ is exactly **v → Qv** (1b). This is an algebraic identity, so it holds in every number system where the formula makes sense. That includes the real line and the p-adic numbers for each prime p.

Equivalent exact form (1a): **S⁺(n) - (Q-1) = Q·(n - (Q-1))/(Q - n).**

**The real line vs the fold axes.**
- **Real place.** |Q| > 1, so v grows and n flows to the perceiver end 0 at rate 1/Q per passage (1e). This is the familiar picture.
- **Each prime p dividing Q.** The p-adic size of Q is |Q|_p = p^(-e) with e = v_p(Q), which is less than 1. So v shrinks, and **every position flows to the far end Q-1**.
- **Primes not dividing Q.** |Q|_p = 1, so there is no flow at all.

The flow therefore exists in exactly two kinds of place: the real line, and the primes of Q. In the second kind it runs the other way.

**Balance: the product formula (1c).** At each dipole end, the multiplier sizes across all places multiply to exactly 1:
- at Q-1: |Q|_∞ · Π_{p|Q} |Q|_p = 1;
- at 0: the same for 1/Q.

Each end attracts at some places and repels at others, and the total is unity. This was checked for every test Q.

**For Q = 1729 = 7·13·19** the flowing places are ∞, 7, 13 and 19, which are the three fold axes. The size of the multiplier at each axis is **|1729|_7 = 1/7, |1729|_13 = 1/13, |1729|_19 = 1/19**. These are the per-axis signal strengths already in the author's framework (scalar-dimensionality table). And 1729·(1/7)(1/13)(1/19) = 1.

**Valuation law (1d, CHECKED on 1,700+ orbits).** For p not dividing n:

  v_p(S⁺^k(n) - (Q-1)) = k·e + v_p(n - (Q-1))

So each passage takes the position e more p-adic digits closer to Q-1. This holds for squarefree Q and for prime powers (Q = 4, 12: e = 2 at p = 2).

**It explains two section-12 findings.**
1. **The modular shadow (§12.1a).** On a prime axis, every nonzero residue goes to Q-1 and 0 stays at 0. That is the first p-adic digit of this attraction (1f). It is not a separate fact.
2. **Zero residues, §12 open question 4.** Let a position have v_p(n) = a ≥ 1, i.e. a zero residue on axis p, a digits deep. It sits p-adically near the end 0, which repels at that place. It stays a zero residue while k·e < a, and is ≡ Q-1 (mod p) once k·e > a (1g). **For squarefree Q, a zero residue of depth a is delayed by exactly a passages on that axis.** This is the exact form of §12's "the single line reads one order deeper on a zero-residue axis".

**Discreteness (1h).** The translations the two sides generate, 2·Z[1/Q] (see 19.3), are dense on the real line: steps 2/Q^k → 0, so the real line alone has no smallest step. Placed in the real line together with the fold-axis p-adic lines, they form a lattice, with no nonzero element small in all of them at once. Checked for Q = 7, 30, 1729.
- The perceiver's structure has no resolution on the real line alone. It gets one only when the real place and the fold-axis places are taken together.
- How many such axes there are is set by the number of distinct primes of Q: 3 for 1729, 3 for 30, 1 for 4 or 7.

**What this is and is not.**
- The conjugacy and the product formula are standard number theory. The new part is the reading: the two-mirror flow, run in the fold-axis places, has the opposite dipole polarity, with sizes 1/7, 1/13, 1/19 that balance the real flow exactly.
- It does not say which axis is backward or fast. All three p-adic places counter-flow relative to the real one. r7 backward / r13 forward / r19 fast is not reproduced.

**SPECULATIVE.**
- The real place is the perceiver's light chart, and the fold-axis places are the three peripheral channels, which see the same flow reversed. "[1 = -1] at the level of places": the total multiplier is 1, and the real attractor (0) is the p-adic repeller.
- On §12 open question 3: the single Q = 1729 line and the three-axis perceiver may be the real place and the p-adic places of one object, tied by the product formula. This touches the three-axis workstream. Offered to them, not settled here.

## 19.2 Why the equal-Q elliptic band is exactly 2 wide
**PROVEN.** Answers §11.7's open question "why is it exactly 2 positions wide for equal Q?".

**The universal element.** S⁺∘S⁻⁻¹(n) = **n/(1-2n)**, which **does not contain Q** (2a). In 1/n it is a translation by -2. Every perceiver, at any Q, has this same parabolic element. It is the diverging side composed with the inverse of the converging side.
- The other order, S⁻⁻¹∘S⁺(n) = Qn/(Q-2n), has its pole on the mirror plane Q/2.
- Its ratio to n, Q/(Q-2n), is exactly the §6 local inbound speed factor (2b). This is partly a re-description, because both come from a slope linear in r with coefficient 2/Q.

**The band.** Take two equal-Q perceivers back to back with gap x (A = S⁺, B(z) = -x + S⁻(z+x)). Exactly (2c):

  σ - 4 = x(x-2)(2Q+x)(2Q+x-2)/Q²

- The factor **x(x-2)** carries no Q. So 0 < x < 2 is elliptic at every Q (checked down to Q = 2 and up to Q = 10⁶).
- The normalized trace is -2 + x(x+2Q-2)/Q. As Q → ∞ it becomes -(2 - 2x) (2d), which is the trace of [[1,0],[-2,1]]·[[1,x],[0,1]]: the universal step-2 parabolic times a translation by x.
- A parabolic of step a times a translation x is elliptic iff 0 < a·x < 4. With a = 2 that is x < 2. The finite-Q algebra keeps the same edge exactly.

**So the elliptic zone is 2 wide because the Q-free parabolic shared by every perceiver has step 2.** That 2 is the BPU of the framework. The identification "step 2 = BPU" is SPECULATIVE; the step itself is exact.

## 19.3 The group of the two sides is Baumslag-Solitar BS(1,Q)
**PROVEN.**

- In u = 1/n the two sides are affine: S⁺: u → Qu - 1 and S⁻: u → Qu + 1 (3a).
- With t = S⁺ and a = (u → u+2), the relation t·a·t⁻¹ = a^Q holds (3b). So <S⁺, S⁻> = Z[1/Q] ⋊ Z ≅ **BS(1,Q)**. The affine representation is faithful.
- The commutator [S⁺, S⁻] is a translation by 2(Q-1) in 1/n, which is parabolic at the perceiver (3c).
- J(n) = -n swaps the two sides: J S⁻ J = S⁺ (3d). R(n) = Q-1-n reverses the flow: R S⁺ R = S⁺⁻¹ (3e).
- Adding R gives a non-elementary group (3f). S⁻ fixes {0, 1-Q} and R S⁻ R fixes {Q-1, 2Q-2}, and these pairs are disjoint, so the group contains free subgroups. A perceiver plus its flow-reversed mirror is no longer a solvable structure.
- **The three point-reflections:** J about 0, K(n) = Q-n about Q/2, and R about (Q-1)/2. They generate translations by Q (JK), Q-1 (JR) and 1 (KR) (3g).
  - JK is the RAMTORQ order step Q.
  - KR is the one-unit offset. That belongs to the Q vs Q-1 workstream; noted only.

This is why 19.1 exists: BS(1,Q) is the group that acts on the real line and the Q-adic places together, and its translation part is the lattice of 1h. Re-description status: the group identification is standard once the affine form is seen. Its use here (two sides of one perceiver = BS(1,Q)) is new to the model.

## 19.4 Curvature of the now
**PROVEN** (sympy Ricci scalar, 2D and 3D).

Treat the bowl t = r²/(cQ) as a surface in light-geometry (c = 1).

**Intrinsic curvature (4a).**

  K(r) = -4 / (Q²(1 - 4r²/Q²)²),  K(0) = -4/Q² = -(2/Q)²

- **At the perceiver, the now is locally a hyperbolic plane of radius Q/2**, which is the mirror-plane distance.
- K diverges at r = Q/2, where the now goes null (the §14 Minguzzi bound).
- 3D now: scalar curvature at the perceiver -24/Q² = 6K (4c).

**Total curvature inside radius r₀ (4b, exact closed form checked numerically to 1e-9):**

  ∫K dA = -2π(γ - 1), γ = 1/√(1 - (2r₀/Q)²)

This is a Lorentz factor whose "v/c" is the tilt of the now, c·|∇φ| = 2r₀/Q.

**Invariants, honestly.**
- K(0)·(null radius)² = -1 holds for any paraboloid now. It is a re-description: the literal-local bowl gives K = -1/Q² with null radius Q (4d).
- K(0)·Q² = -4 and Q·gap → 4 have **one origin**: the unity point sits at Q/2 (S⁺'(Q/2) = 4/Q, 4e). They are not two independent 4s.

**New: the constant-curvature completion (4f-4h).**
- Take the hyperboloid of proper time Q/(2c) about the worldline point F at instrument time +Q/(2c). Which side that is in perception is open.
- It has K = -4/Q² **everywhere**, and agrees with the bowl to O(r⁴) (difference -r⁴/Q³).
- Its age is L_H(d) = d + Q/2 - √(Q²/4 + d²). This age:
  - is monotone and admissible at every distance (0 ≤ L' ≤ 2/c);
  - is bounded, → Q/(2c);
  - closes the round trip as a gauge.
- Q/(2c) is the same ceiling the section-13 audit found for its only admissible continuation.
- It gives up the d ↔ Q-d shared-now symmetry (4g).

**Status.** The geometry is CHECKED. As a perception now it is a third candidate beside leg-average and literal-local, and it belongs to the local-c workstream and to tUrUq. Offered there, not chosen here.

## 19.5 The RAMTORQ six views, against the model
**CHECKED (n = 10..999, Q = 10, exact Fractions).**

**Which pairs actually multiply to 1.**
- V1·V4 = 1 always, and **V3·V5 = 1 always** (ñ/(ñ+Q) · (ñ+Q)/ñ).
- The document's stated pairs (RAMTORQ v2.0 Thm 12.1) hold only in special cases:
  - **V2·V5 = 1 exactly at palindromes** (99/989). Example: n = 12 gives V2·V5 = 31/22.
  - **V3·V6 = 1 exactly when digit reversal commutes with adding Q**, ñ(n+Q) = ñ(n)+Q (810/989: three-digit n where the tens digit doesn't carry; never for two-digit n).
- Under the revised first-order denominators Q-n (single digits) all pairs hold, which is Theorem 23.2's regime.
- Closing the six views under reciprocal needs two more readings: aₘ/bₘ and b/aₘ. That gives 8 = the four mirror fractions and their reciprocals.
- This is a check of the corpus document. The document is not edited.

**Digit reversal is not a geometric operation.** It breaks order (9, 10, 11, 12 → 9, 1, 11, 21) and depends on base 10. So the six views **cannot** be a subgroup of the two-mirror symmetry group.

**Geometric core of the views (PROVEN).**
- Inside/outside (V1 ↔ V4) is exactly reciprocity: 1/S⁺(n) = S⁺(Q-n) (5c).
- Perceived age = (Q/c)·S/(1+S)², which is **invariant under S → 1/S**.
- **The shared-now pairing d ↔ Q-d IS the inside/outside view swap.** Perceived age is precisely the quantity the inside and outside views agree on.
- The "mirror" view's model analogue is J (S⁺ ↔ S⁻).
- Mirror and inverse together generate the RAMTORQ orders (JK = shift by Q, 19.3).

## 19.6 Fertility on the two sides of the mirror line; the odd-Q now
**CHECKED (exact).**

**The sterility theorem lives on one side only.**
- RAMTORQ's double-prime is n, n+Q: the converging S⁻ side, which is Abdelkader's side and outbound light in §6. The fold set {7, 13, 19, 91, 133, 247, 1729} is sterile there (6a).
- **Exact reason:** every fold prime is ≡ 1 (mod 6), products keep that, so Q+2 ≡ 0 (mod 3).
- On the **fold side S⁺** (inbound), a double-prime is a pair {n, Q-n} with both prime. **That is a prime shared-now pair, a Goldbach partition of Q.**
  - Odd Q: at most one pair, {2, Q-2} (6c, Q < 400).
  - **7, 13, 19, 91 and 133 are fertile there**, with pairs (2,5), (2,11), (2,17), (2,89), (2,131). 247 and 1729 are sterile on both sides (6b).
  - Even Q: many pairs (30: 3, 60: 6, 1728: 53, 1730: 36).
- **Re-description note:** the odd/even split is parity. The new parts are the side-assignment and the reading as shared-now pairs.

**Odd-Q now has zero age-width (6d, PROVEN).**
- The two lattice straddlers (Q∓1)/2 sum to Q, so they are a shared-now pair with **identical** perceived age.
- The 4Q/(Q²-1) gap in fold value has zero width in age.
- The lattice maximum falls short of the continuum Q/(4c) by exactly 1/(4cQ).
- Even-Q perceivers attain the maximum at one lattice point; odd-Q perceivers attain it twice.

## 19.7 Self-perception
**PROVEN identities; SPECULATIVE readings.**

- **Perceiving one's flow-reversed mirror image:** R A R = A⁻¹, so A∘(RAR)⁻¹ = S⁺², with multiplier 1/Q² (7a). One candidate for §12's "r19 fast = rate Q²". That question belongs to the three-axis workstream; noted only.
- **Perceiving one's point-reflection J A J = S⁻:** the result is the universal Q-free parabolic of 19.2. Self-perception through the perceiver's own point erases its Q.
- **Perceived distance of perceived distance:** c·lag/Q = x(1-x) with x = d/Q, which is the logistic map at r = 1 (7b).
  - Its 2-to-1 fold is exactly the shared-now pairing.
  - Iterated, it approaches the perceiver as k·x_k → 1, i.e. distance ≈ Q/k after k self-reflections (7c, float, 2·10⁵ steps).
  - The only self-consistent point (perceived at its own distance) is the perceiver itself (7d).

---

## Open (tUrUq's call)
1. Is the p-adic counterflow (19.1) the peripheral channels? If so, which place gets which direction (backward / forward / fast)? The construction gives all three the same counter-sense.
2. Is the step-2 universal parabolic (19.2) the BPU?
3. Is the constant-curvature now (19.4) a perception candidate, and which side of the worldline is F on?
4. Should the RAMTORQ view pairing be V3 ↔ V5, with aₘ/bₘ and b/aₘ added (19.5)?
5. Does the fold-side (inbound) fertility of 7, 13, 19 mean anything against the converging-side sterility (19.6)?
