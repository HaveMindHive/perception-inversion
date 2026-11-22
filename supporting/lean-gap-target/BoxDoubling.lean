import Mathlib

/-!
# Box doubling: the finite-box gap number Δ4 (11-21-2026)

Port of the finite-volume criterion of OpenAI, "Sharp mass bounds for the two-dimensional
O(4) model" (2D O(n) gap, Prop. 2.2) to the
4D torus. Here: the parts that are pure algebra, proved with no assumptions.

* `delta4_decomp`: Δ4(n) = 16 log Z(n⁴) − log Z((2n)⁴) splits into one doubling defect per
  direction, 8 p₁ + 4 p₂ + 2 p₃ + p₄.
* `sum_sq_le_sq_sum`, `purity_defect_nonneg`: for a positive transfer operator with
  eigenvalues λᵢ ≥ 0 (finite truncation), each doubling defect
  p = 2 log Tr Kⁿ − log Tr K²ⁿ is ≥ 0. With RP in every axis this gives Δ4 ≥ 0.
* `two_mul_le_purity_gap`: the purity defect controls every pair of eigenvalue weights,
  2 aᵢ aⱼ ≤ (Σ a)² − Σ a², the step that turns "Δ small" into "λ₂/λ₁ small".
The 4D recursion Δ4(2n) ≤ C₄ Δ4(n)² is proved in BoxRecursion.lean (finite eigenvalue family)
and BoxRecursionSummable.lean (summable family). A bound making Δ4 small is not proved here;
StrongCoupling.lean checks the numerical end of the strong-coupling bound.
-/

noncomputable section
open Finset

namespace BoxDoubling

-- lZ a b c d = log Z on a box with sides (a, b, c, d).
variable (lZ : ℕ → ℕ → ℕ → ℕ → ℝ)

/-- Doubling defect in direction 1..4 of the box (a, b, c, d). -/
def p1 (a b c d : ℕ) : ℝ := 2 * lZ a b c d - lZ (2 * a) b c d
def p2 (a b c d : ℕ) : ℝ := 2 * lZ a b c d - lZ a (2 * b) c d
def p3 (a b c d : ℕ) : ℝ := 2 * lZ a b c d - lZ a b (2 * c) d
def p4 (a b c d : ℕ) : ℝ := 2 * lZ a b c d - lZ a b c (2 * d)

/-- Δ4(n) = 16 log Z(n⁴) − log Z((2n)⁴): the volume term cancels since (2n)⁴ = 16 n⁴. -/
def delta4 (n : ℕ) : ℝ := 16 * lZ n n n n - lZ (2 * n) (2 * n) (2 * n) (2 * n)

theorem delta4_decomp (n : ℕ) :
    delta4 lZ n = 8 * p1 lZ n n n n + 4 * p2 lZ (2 * n) n n n
      + 2 * p3 lZ (2 * n) (2 * n) n n + p4 lZ (2 * n) (2 * n) (2 * n) n := by
  unfold delta4 p1 p2 p3 p4; ring

/-- Purity: for nonnegative weights, Σ aᵢ² ≤ (Σ aᵢ)². -/
theorem sum_sq_le_sq_sum {ι : Type*} (s : Finset ι) (a : ι → ℝ) (ha : ∀ i ∈ s, 0 ≤ a i) :
    ∑ i ∈ s, a i ^ 2 ≤ (∑ i ∈ s, a i) ^ 2 := by
  rw [sq, sum_mul]
  refine sum_le_sum fun i hi => ?_
  rw [sq]
  exact mul_le_mul_of_nonneg_left (single_le_sum ha hi) (ha i hi)

/-- One doubling defect is ≥ 0: 2 log Tr Kⁿ − log Tr K²ⁿ ≥ 0 for eigenvalues λᵢ ≥ 0
(Tr K²ⁿ = Σ (λᵢⁿ)², Tr Kⁿ = Σ λᵢⁿ). -/
theorem purity_defect_nonneg {ι : Type*} (s : Finset ι) (lam : ι → ℝ) (n : ℕ)
    (hl : ∀ i ∈ s, 0 ≤ lam i) (hpos : 0 < ∑ i ∈ s, (lam i ^ n) ^ 2) :
    0 ≤ 2 * Real.log (∑ i ∈ s, lam i ^ n) - Real.log (∑ i ∈ s, (lam i ^ n) ^ 2) := by
  have h := sum_sq_le_sq_sum s (fun i => lam i ^ n) fun i hi => pow_nonneg (hl i hi) n
  have hS : 0 < ∑ i ∈ s, lam i ^ n := by
    rcases (sum_nonneg fun i hi => pow_nonneg (hl i hi) n).lt_or_eq with h' | h'
    · exact h'
    · rw [← h'] at h; nlinarith
  rw [← Real.log_rpow hS, sub_nonneg]
  exact Real.log_le_log hpos (by simpa [Real.rpow_two] using h)

/-- The purity gap bounds every pair of weights: 2 aᵢ aⱼ ≤ (Σ a)² − Σ a² for i ≠ j. -/
theorem two_mul_le_purity_gap {ι : Type*} [DecidableEq ι] (s : Finset ι) (a : ι → ℝ)
    (ha : ∀ i ∈ s, 0 ≤ a i) {i j : ι} (hi : i ∈ s) (hj : j ∈ s) (hij : i ≠ j) :
    2 * (a i * a j) ≤ (∑ k ∈ s, a k) ^ 2 - ∑ k ∈ s, a k ^ 2 := by
  have hj' : j ∈ s.erase i := mem_erase.2 ⟨hij.symm, hj⟩
  have hsplit : ∑ k ∈ s, a k = a i + ∑ k ∈ s.erase i, a k := (add_sum_erase s a hi).symm
  have hsplit2 : ∑ k ∈ s, a k ^ 2 = a i ^ 2 + ∑ k ∈ s.erase i, a k ^ 2 :=
    (add_sum_erase s (fun k => a k ^ 2) hi).symm
  have hrest := sum_sq_le_sq_sum (s.erase i) a fun k hk => ha k (mem_of_mem_erase hk)
  have hle : a j ≤ ∑ k ∈ s.erase i, a k :=
    single_le_sum (fun k hk => ha k (mem_of_mem_erase hk)) hj'
  rw [hsplit, hsplit2]
  nlinarith [ha i hi, ha j hj]

end BoxDoubling
