# Track DR4: the 4D finite-volume criterion for lattice SU(2) Yang-Mills, with constants and Lean (v1.0, 11-21-2026)

Source ported: OpenAI entry 215, SHARP paper Sec. 2 (`finite-volume.tex`: Lemma 2.1 squaring, eq. (2.7) rectangle identity, Prop. 2.2). Read in the tex, not the PDF.

Tags: [exact/proved] = Lean-checked or elementary algebra written out here; [derived] = my derivation, not in Lean; [reading] = my mapping/judgement.

Files:
- Lean: `lean-gap-target/BoxRecursion.lean` (new `lean_lib` `BoxRecursion` in `lakefile.toml`; `lake build BoxRecursion` clean; every theorem below depends only on `[propext, Classical.choice, Quot.sound]`, no `sorry`).
- Numerics: `trackDR4_gaussian-check_v1.0_11-21-2026.py`, output `trackDR4_gaussian-check-output_v1.0_11-21-2026.txt`.

---

## 0. Result in one paragraph

[proved, Lean] Let lZ(a,b,c,d) = log Z on the box a×b×c×d and p_i(B) = 2 lZ(B) − lZ(2_i B) the doubling defect in axis i. Assume (H1) p_i ≥ 0 for every box and axis, (H2) the squaring lemma in every axis: p_i(B) ≤ 1/4 ⇒ p_i(2_i B) ≤ 4 p_i(B)². Then with

  **Δ4(n) = 16 lZ(n⁴) − lZ((2n)⁴),  η₄ = 2⁻¹⁰,  C₄ = 512,**

Δ4(n) ≤ η₄ ⇒ Δ4(2n) ≤ C₄ Δ4(n)² (`delta4_recursion`), hence Δ4(2ᵏn) ≤ 2⁻⁹·2^(−2ᵏ) (`delta4_iter`). If moreover lZ in axis 1 comes from a finite family of eigenvalues λ_i ≥ 0 with a positive top eigenvalue (`FiniteTransfer`), and likewise in the other three axes (with permuted arguments), then (H1),(H2) hold automatically (`nonneg_and_squaring_of_models`) and on every spatial torus (2ᵏn)³ every excited ratio obeys (λ_j/λ₁)^(2ᵏn) ≤ 2^(−2ᵏ) (`finite_volume_criterion`), i.e. λ_j/λ₁ ≤ e^(−(log 2)/n) for n ≥ 1 (`finite_volume_criterion_exp`).

[derived, not Lean] The rest of Prop. 2.2 (slab covariance bound, torus-vs-cylinder comparison, density of local vectors, positive spectral measure ⇒ full OS gap ≥ (log 2)/n in every local limit of the tori (2ᵏn)⁴) ports word for word; the last step is `GapTarget.gap_of_decay`.

[reading] What is assumed about Yang-Mills and NOT proved anywhere here: that the Wilson-action transfer matrix in each axis is positive and trace class (Luscher 1977; Osterwalder-Seiler 1978), that Z(B) = Tr(P_G K^a) with the gauge projector P_G commuting with K, and, the actual open problem, that Δ4(n) ≤ 2⁻¹⁰ for some n at the coupling of interest.

---

## 1. Setup: which axis is time

[exact] The Wilson action on a hypercubic torus is symmetric under the 24 axis permutations, so every axis can play time. For axis i and box B with side a_i in axis i, Z(B) = Tr(P_G K_i^{a_i}) where K_i acts on L²(SU(2)^{spatial links of the transverse 3-torus}) and P_G projects onto gauge-invariant states, [P_G, K_i] = 0. Writing λ_1 ≥ λ_2 ≥ … ≥ 0 for the eigenvalues of P_G K_i P_G,

  Z(B) = Σ_j λ_j^{a_i},  p_i(B) = 2 log Σ λ_j^{a_i} − log Σ λ_j^{2a_i} ≥ 0.

[reading] The final ratio statement is made for axis 1 = time with the spatial torus (2ᵏn)³ transverse to it; by the symmetry it holds for any axis. In temporal gauge on a periodic time circle one temporal link per spatial site cannot be fixed; integrating it over Haar measure is exactly the insertion of P_G, so Z = Tr(P_G K^a) is the correct trace, every eigenvalue of P_G K P_G has multiplicity counted, and all J^PC sectors are inside Δ4. No sector is treated separately.

[reading] Trace class: the Luscher kernel is continuous and positive-definite on a compact manifold, so it is trace class (Mercer). The Lean lemmas are stated for FINITE eigenvalue families; the passage to summable families is routine (each step is a termwise inequality or Σ x² ≤ (Σ x)² for nonnegative summable x) but is not formalized. See Sec. 6.

---

## 2. The squaring lemma in 4D (Lemma 2.1) — dimension-free

[proved, Lean `pur_nonneg`, `tail_le`, `pur_double`, `ratio_pow_le_two_pur`] For a finite family λ_j ≥ 0 with top index i₀, λ_{i₀} > 0, λ_j ≤ λ_{i₀}: put t_n = Σ_{j≠i₀} (λ_j/λ_{i₀})^n and p(n) = 2 log Σ λ_j^n − log Σ λ_j^{2n}. Then

1. p(n) = 2 log(1 + t_n) − log(1 + t_{2n}) and t_{2n} ≤ t_n, so log(1 + t_n) ≤ p(n), so t_n ≤ e^{p} − 1.
2. e^p − 1 ≤ p e^p (from e^{−p} ≥ 1 − p), and e^p ≤ e^{1/4} ≤ 2 when p ≤ 1/4 (via log 2 > 0.693). So t_n ≤ p e^p ≤ 2p.
3. t_{2n} ≤ t_n² (Σ x² ≤ (Σ x)², `BoxDoubling.sum_sq_le_sq_sum`), so p(2n) ≤ 2 log(1+t_{2n}) ≤ 2 t_{2n} ≤ 2 t_n² ≤ 2 p² e^{2p} ≤ 4p² (e^{2p} ≤ e^{1/2} ≤ 2).
4. (λ_j/λ_{i₀})^n ≤ t_n ≤ 2p for every j ≠ i₀.

Note on 4: it holds for every j ≠ i₀, including a hypothetical degenerate λ_j = λ_{i₀}; then 1 ≤ 2p forces p ≥ 1/2, so Δ4 ≤ η₄ also proves the top eigenvalue is simple in the gauge-invariant sector. [derived]

This is identical to the 2D paper. Nothing in it depends on dimension.

---

## 3. What the rectangle identities become in 4D

[exact, pure algebra] For any box B and any two axes i ≠ j,

  **p_i(2_j B) = 2 p_i(B) − 2 p_j(B) + p_j(2_i B).**

Check: both sides equal 2 lZ(2_j B) − lZ(2_i 2_j B). In 2D this is eq. (2.7) with (i,j) = (time, space) and its mirror; in 4D there are 12 ordered pairs. With p_j(B) ≥ 0 it gives the one-sided form used in the chain:

  (R) p_i(2_j B) ≤ 2 p_i(B) + p_j(2_i B).

[exact, `delta4_decomp` and `corner1..4`] Δ4(n) decomposes in ANY order of the axes. For the order (σ₁,σ₂,σ₃,σ₄):

  Δ4(n) = 8 p_{σ₁}(n⁴) + 4 p_{σ₂}(2_{σ₁} n⁴) + 2 p_{σ₃}(2_{σ₂}2_{σ₁} n⁴) + p_{σ₄}(2_{σ₃}2_{σ₂}2_{σ₁} n⁴).

Since every term is ≥ 0, the last term in each order is ≤ Δ4(n). Taking σ₄ = i gives the four **corner bounds**

  p_i(C_i) ≤ Δ4(n),  C_i = box with side n in axis i and 2n in the other three.

In 2D this is "p(r,2r) = Δ − 2q(r,r) ≤ Δ" and "q(2r,r) ≤ Δ".

---

## 4. The recursion chain and the constants

[exact; Lean `delta4_recursion`] Write Δ = Δ4(n). Define, for axis i,

  X_i = p_i(4n,…,4n [axes < i], n [axis i], 2n,…,2n [axes > i]),  Y_i = p_i(4n,…,4n [axes < i], 2n,…,2n [axes ≥ i]).

Then Δ4(2n) = 8 Y₁ + 4 Y₂ + 2 Y₃ + Y₄ (`delta4_decomp` at 2n), and Y_i ≤ 4 X_i² by squaring in axis i whenever X_i ≤ 1/4. The X_i are reached from the corners by doubling axes 1,…,i−1 in turn, each step by (R), and the correction term p_j(2_i ·) that (R) produces is exactly Y_j:

  X_i ≤ 2^{i−1} Δ + Σ_{j<i} 2^{i−1−j} Y_j.

So the chain is

| | bound used in Lean | leading order |
|---|---|---|
| X₁ = p₁(n,2n,2n,2n) | ≤ Δ | Δ |
| Y₁ = p₁((2n)⁴) | ≤ 4Δ² | 4Δ² |
| X₂ = p₂(4n,n,2n,2n) | ≤ 2Δ + Y₁ ≤ (513/256)Δ | 2Δ |
| Y₂ = p₂(4n,2n,2n,2n) | ≤ 4X₂² ≤ 17Δ² | 16Δ² |
| X₃ = p₃(4n,4n,n,2n) | ≤ 4Δ + 2Y₁ + Y₂ ≤ (4121/1024)Δ | 4Δ |
| Y₃ = p₃(4n,4n,2n,2n) | ≤ 4X₃² ≤ 66Δ² | 64Δ² |
| X₄ = p₄(4n,4n,4n,n) | ≤ 8Δ + 4Y₁ + 2Y₂ + Y₃ ≤ (8308/1024)Δ | 8Δ |
| Y₄ = p₄(4n,4n,4n,2n) | ≤ 4X₄² ≤ 265Δ² | 256Δ² |
| Δ4(2n) | ≤ 32 + 68 + 132 + 265 = 497 Δ² ≤ **512 Δ²** | **480 Δ²** |

The (513/256) etc. use Δ ≤ 2⁻¹⁰ to absorb the Δ² corrections. The six rectangle steps used are (i,j) = (2,1), (3,1), (3,2), (4,1), (4,2), (4,3), each needing one p ≥ 0 hypothesis. Every squaring is admissible: the largest pre-squaring defect is X₄ ≤ 8.12 Δ ≤ 8.12·2⁻¹⁰ < 1/4.

**Constants:** C₄ = 512, η₄ = 2⁻¹⁰. Smallness is preserved because C₄ η₄ = 1/2 < 1: Δ4(2n) ≤ 512 Δ² ≤ Δ/2. Induction (`delta4_iter`):

  Δ4(2ᵏn) ≤ (1/512)(512 η₄)^{2ᵏ} = 2⁻⁹ · 2^(−2ᵏ).

Compare 2D: 2 Y₁ + Y₂ with leading 8 + 16 = 24, the paper's 44 after their crude 2Δ + 4Δ² ≤ 3Δ. General d by the same chain: leading C_d = Σ_{i=1}^d 2^{d+i} = 2^{2d+1} − 2^{d+1} (24, 112, 480 for d = 2, 3, 4). [derived]

**Ratio bound** (`finite_volume_criterion`): on the box m⁴, m = 2ᵏn, the standard decomposition gives 8 p₁(m⁴) ≤ Δ4(m), so by Sec. 2 item 4

  (λ_j/λ₁)^m ≤ 2 p₁(m⁴) ≤ Δ4(m)/4 ≤ 2⁻¹¹ · 2^(−2ᵏ) ≤ 2^(−2ᵏ) = (2^(−1/n))^m,

hence λ_j/λ₁ ≤ 2^(−1/n) = e^(−(log 2)/n) for every excited j (`finite_volume_criterion_exp`, needs n ≥ 1 to take the m-th root). Same rate as 2D; the 4D chain only costs a factor 2⁻¹¹ instead of 2⁻⁷ in the slack, which is irrelevant.

---

## 5. Does n have to be even?

[exact] No part of Secs. 2-4 needs it: n is an arbitrary natural number in Lean (n ≥ 1 only for the m-th root). [reading] The 2D paper's "n ≥ 4 even" is used only in the second half of Prop. 2.2, where the square torus of side w = 2ᵏn is compared with the cylinder by splitting the time circle at w/2 and using p(w/2, w) ≤ Δ(w/2); for k ≥ 1, w/2 = 2^{k−1}n is a controlled box and the limit k → ∞ is all that is needed, so evenness of n itself is a convenience, not a requirement. For the Wilson action the same split works (Z = Tr(P_G K^a) for every a ≥ 1); reflection positivity through site planes is what the transfer-matrix positivity encodes, and no mid-link reflection is needed for Δ4.

---

## 6. Where the 2D argument does and does not port

| Step | Ports? | Note |
|---|---|---|
| Positive trace-class transfer operator, Z = Tr K^a | yes, as hypothesis | Luscher 1977 (temporal gauge, positive kernel from the character expansion of e^{β Re tr U}); P_G commutes with K. Not formalized. |
| p_i ≥ 0, squaring lemma | yes, proved | Finite families in Lean; trace-class version is a limit (open in Lean, routine on paper). |
| Rectangle identity | yes, proved | 12 ordered pairs in 4D, 6 used. Pure algebra. |
| Corner bounds | new in 4D | 24 axis orders; 4 used. In 2D they are two lines of the proof. |
| Recursion constant | changes | 44 → 512 (leading 24 → 480). η = 2⁻¹⁰ still works since 512·2⁻¹⁰ = 1/2. No obstruction. |
| Ratio bound on spatial tori (2ᵏn)³ | yes, proved | Rate (log 2)/n unchanged. |
| Slab covariance bound, cylinder vs torus, dense vectors, spectral measure ⇒ full OS gap | yes, derived | Verbatim with gauge-invariant local observables; OS reconstruction for lattice gauge theory is Osterwalder-Seiler. Last step = `gap_of_decay`. Not formalized beyond that. |
| Anything making Δ4 small | **no** | 2D uses Theorem 3.1 (Ward identity for local spin rotations + non-abelian variance gain). No gauge analogue exists (trackOM Sec. 5c). This is the open problem; the criterion reduces it to one number per coupling. |

Nothing in the port fails. What does not port is the input, not the criterion.

---

## 7. Numerical sanity check (cheap, exact)

[exact] `trackDR4_gaussian-check_v1.0_11-21-2026.py`: massive free scalar on the d-torus, d = 2, 3, 4, where log Z is a closed-form mode sum and the transfer matrix in every axis is positive and trace class (Gaussian kernel). Checked:

- Δ_d = Σ_i 2^{d−1−i} p_i on 40 random boxes/dimensions/masses: max |difference| 1.8e−15; all p_i ≥ 0.
- 4D: whenever Δ4(n) ≤ 2⁻¹⁰ (m = 2, n = 8; m = 3, n = 6, 8) the ratio Δ4(2n)/Δ4(n)² is 0.001-0.004, inside 512 by five orders of magnitude, and λ₂/λ₁ = e^{−ω₀} (cosh ω₀ = 1 + m²/2) is below e^{−(log 2)/n} as the theorem requires. Same in 2D (ratio 0.06-0.10 vs 44) and 3D (0.01).
- The one negative Δ4(16) = −7e−10 at m = 3 is double-precision cancellation (16·log Z with |log Z| ~ 10⁵), not a sign violation; the script's tolerance is 1e−9.

[reading] As in the 2D Ising check (trackOM: 0.13-0.48 vs 44), the recursion constant is a worst case; real models sit far inside it. The threshold is sufficient, not sharp.

Not done: a 4D Z₂ or SU(2) exact transfer matrix (transverse 2³ torus already has 2²⁴ states for Z₂); Monte-Carlo Δ4 for SU(2) is a separate measurement track (trackDB). Neither is needed to test the algebra, which is dimension-free and tested here in three dimensions.

---

## 8. Lean inventory (`BoxRecursion.lean`, namespace `BoxRecursion`)

All: `#print axioms` = `[propext, Classical.choice, Quot.sound]`.

| Theorem | Statement |
|---|---|
| `tail_le` | p ≤ 1/4 ⇒ t_n ≤ p e^p ∧ t_n ≤ 2p |
| `pur_double` | p(n) ≤ 1/4 ⇒ p(2n) ≤ 4 p(n)² |
| `ratio_pow_le_two_pur` | p(n) ≤ 1/4 ⇒ (λ_j/λ₁)^n ≤ 2 p(n), all j ≠ top |
| `Nonneg lZ`, `Squaring lZ` | the two box hypotheses (H1), (H2) |
| `C4 = 512`, `eta4 = 1/1024` | constants |
| `delta4_nonneg`, `corner1..4` | 0 ≤ Δ4, p_i(C_i) ≤ Δ4 |
| `delta4_recursion` | Nonneg → Squaring → Δ4(n) ≤ η₄ → Δ4(2n) ≤ C₄ Δ4(n)² |
| `delta4_iter` | … → Δ4(2ᵏn) ≤ (1/512)(1/2)^(2ᵏ) |
| `FiniteTransfer lZ ι` | structure: finite eigenvalue family realizing lZ in axis 1 |
| `FiniteTransfer.p1_nonneg`, `.p1_squaring`, `.ratio_pow_le` | (H1), (H2), ratio bound for axis 1 from the model |
| `nonneg_and_squaring_of_models` | four models (axes permuted) ⇒ Nonneg ∧ Squaring |
| `finite_volume_criterion` | four models, Δ4(n) ≤ η₄ ⇒ ∀k ∀j≠top on (2ᵏn)³: (λ_j/λ₁)^(2ᵏn) ≤ (1/2)^(2ᵏ) |
| `finite_volume_criterion_exp` | same with n ≥ 1: λ_j/λ₁ ≤ exp(−log 2 / n) |

Honest list of hypotheses vs theorems: the finite eigenvalue models (RP + positivity + trace class, finite truncation) are HYPOTHESES; the recursion, constants, iteration and ratio bound are THEOREMS. Nothing about the Wilson measure is in Lean.

---

## 9. Still open

1. [open, analytic] Any proof that Δ4(n) ≤ 2⁻¹⁰ at some n for SU(2) Wilson at a given β_W outside the strong-coupling cluster-expansion region. This is the whole gap problem restated as one number; see trackOM Sec. 5c.
2. [open, Lean, routine] Trace-class (summable) version of `FiniteTransfer`; the OS half of Prop. 2.2 (slab bound ⇒ gap via `gap_of_decay`) as a Lean statement with the cylinder/torus comparison.
3. [open, Lean, not routine] Positivity and trace class of the Wilson transfer matrix; Z = Tr(P_G K^a).
4. [not attempted] Sharpening C₄ below 512 or raising η₄; no reason to, the slack is five orders of magnitude in every tested model.
