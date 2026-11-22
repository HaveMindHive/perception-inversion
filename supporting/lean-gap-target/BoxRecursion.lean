import Mathlib
import BoxDoubling

/-!
# Box recursion: the 4D finite-volume criterion, abstract part (11-21-2026)

4D port of OpenAI, "Sharp mass bounds for the two-dimensional O(4) model" (SHARP), Sec. 2
(Lemma 2.1 squaring, eq. (2.7) rectangle
identity, Prop. 2.2 finite-volume criterion). Everything here is proved with no `sorry`
and no new axioms; what is *assumed* is stated as hypotheses:

* `FiniteTransfer lZ ι`: in one direction (time), log Z(a,b,c,d) = log Σᵢ λᵢ(b,c,d)^a for a
  finite family of eigenvalues λᵢ ≥ 0 with a strictly positive top eigenvalue. This is the
  finite truncation of "positive trace-class transfer operator" (RP + Luscher positivity for
  the Wilson action). Four such models (one per axis, via permuted arguments) give
  `Nonneg lZ` and `Squaring lZ`.
* Nothing about the Wilson action itself is proved here.

Proved:
* `pur_double`, `ratio_pow_le_two_pur`: the squaring lemma (Lemma 2.1) for finite families.
* `delta4_recursion`: Nonneg ∧ Squaring → Δ4(n) ≤ η₄ = 2⁻¹⁰ → Δ4(2n) ≤ C₄ Δ4(n)², C₄ = 512.
* `delta4_iter`: Δ4(2ᵏn) ≤ 2⁻⁹ · 2^(−2ᵏ).
* `finite_volume_criterion`: (λ₂/λ₁)^(2ᵏn) ≤ 2^(−2ᵏ) on the spatial torus (2ᵏn)³, i.e.
  λ₂/λ₁ ≤ e^{−(log 2)/n} (`finite_volume_criterion_exp`).
-/

noncomputable section
open Finset BoxDoubling

namespace BoxRecursion

/-! ## Part 1. Squaring lemma for a finite family of nonnegative eigenvalues -/

section Eigen
variable {ι : Type*} [DecidableEq ι] (s : Finset ι) (lam : ι → ℝ) (i₀ : ι)

/-- `Tr Kⁿ` for a finite eigenvalue family. -/
def trS (n : ℕ) : ℝ := ∑ i ∈ s, lam i ^ n

/-- Doubling defect (purity) `2 log Tr Kⁿ − log Tr K²ⁿ`. -/
def pur (n : ℕ) : ℝ := 2 * Real.log (trS s lam n) - Real.log (trS s lam (2 * n))

/-- Excited trace tail `Σ_{i ≠ i₀} (λᵢ/λ₁)ⁿ`. -/
def tail (n : ℕ) : ℝ := ∑ i ∈ s.erase i₀, (lam i / lam i₀) ^ n

variable {s lam i₀}

theorem tail_nonneg (hl : ∀ i ∈ s, 0 ≤ lam i) (hpos : 0 < lam i₀) (n : ℕ) :
    0 ≤ tail s lam i₀ n :=
  sum_nonneg fun i hi => pow_nonneg (div_nonneg (hl i (mem_of_mem_erase hi)) hpos.le) n

theorem tail_two_mul_le (hl : ∀ i ∈ s, 0 ≤ lam i) (hpos : 0 < lam i₀)
    (hmax : ∀ i ∈ s, lam i ≤ lam i₀) (n : ℕ) :
    tail s lam i₀ (2 * n) ≤ tail s lam i₀ n := by
  refine sum_le_sum fun i hi => ?_
  have hi' := mem_of_mem_erase hi
  exact pow_le_pow_of_le_one (div_nonneg (hl i hi') hpos.le)
    ((div_le_one hpos).2 (hmax i hi')) (by omega)

theorem tail_two_mul_le_sq (hl : ∀ i ∈ s, 0 ≤ lam i) (hpos : 0 < lam i₀) (n : ℕ) :
    tail s lam i₀ (2 * n) ≤ tail s lam i₀ n ^ 2 := by
  unfold tail
  have h := sum_sq_le_sq_sum (s.erase i₀) (fun i => (lam i / lam i₀) ^ n)
    fun i hi => pow_nonneg (div_nonneg (hl i (mem_of_mem_erase hi)) hpos.le) n
  simpa [← pow_mul, mul_comm] using h

theorem trS_eq (h0 : i₀ ∈ s) (hpos : 0 < lam i₀) (n : ℕ) :
    trS s lam n = lam i₀ ^ n * (1 + tail s lam i₀ n) := by
  unfold trS tail
  rw [← add_sum_erase s _ h0, mul_add, mul_one, mul_sum]
  congr 1
  refine sum_congr rfl fun i _ => ?_
  rw [div_pow]
  field_simp

theorem trS_pos (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀) (n : ℕ) :
    0 < trS s lam n := by
  rw [trS_eq h0 hpos]
  have := tail_nonneg hl hpos (s := s) (i₀ := i₀) n
  positivity

theorem pur_eq (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀) (n : ℕ) :
    pur s lam n = 2 * Real.log (1 + tail s lam i₀ n) - Real.log (1 + tail s lam i₀ (2 * n)) := by
  have t1 := tail_nonneg hl hpos (s := s) (i₀ := i₀) n
  have t2 := tail_nonneg hl hpos (s := s) (i₀ := i₀) (2 * n)
  unfold pur
  rw [trS_eq h0 hpos, trS_eq h0 hpos,
    Real.log_mul (pow_pos hpos _).ne' (by positivity),
    Real.log_mul (pow_pos hpos _).ne' (by positivity), Real.log_pow, Real.log_pow]
  push_cast
  ring

theorem pur_nonneg (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀)
    (hmax : ∀ i ∈ s, lam i ≤ lam i₀) (n : ℕ) :
    Real.log (1 + tail s lam i₀ n) ≤ pur s lam n ∧ 0 ≤ pur s lam n := by
  have t1 := tail_nonneg hl hpos (s := s) (i₀ := i₀) n
  have t2 := tail_nonneg hl hpos (s := s) (i₀ := i₀) (2 * n)
  have hle := tail_two_mul_le hl hpos hmax (s := s) (i₀ := i₀) n
  rw [pur_eq hl h0 hpos]
  have hlog : Real.log (1 + tail s lam i₀ (2 * n)) ≤ Real.log (1 + tail s lam i₀ n) :=
    Real.log_le_log (by positivity) (by linarith)
  have hnn : 0 ≤ Real.log (1 + tail s lam i₀ n) := Real.log_nonneg (by linarith)
  constructor <;> linarith

/-- `e^x − 1 ≤ x e^x`. -/
theorem exp_sub_one_le (x : ℝ) : Real.exp x - 1 ≤ x * Real.exp x := by
  have h := Real.add_one_le_exp (-x)
  have hprod : Real.exp (-x) * Real.exp x = 1 := by rw [← Real.exp_add]; simp
  have hpos := Real.exp_pos x
  nlinarith [mul_le_mul_of_nonneg_right h hpos.le]

/-- `e^{1/2} ≤ 2` (from `log 2 > 0.69`). -/
theorem exp_half_le_two : Real.exp (1 / 2) ≤ 2 := by
  have := Real.log_two_gt_d9
  calc Real.exp (1 / 2) ≤ Real.exp (Real.log 2) := Real.exp_le_exp.2 (by linarith)
    _ = 2 := Real.exp_log (by norm_num)

/-- Lemma 2.1, first half: `tail ≤ p e^p ≤ 2p` when `p ≤ 1/4`. -/
theorem tail_le (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀)
    (hmax : ∀ i ∈ s, lam i ≤ lam i₀) (n : ℕ) (hp : pur s lam n ≤ 1 / 4) :
    tail s lam i₀ n ≤ pur s lam n * Real.exp (pur s lam n) ∧
      tail s lam i₀ n ≤ 2 * pur s lam n := by
  obtain ⟨h1, h2⟩ := pur_nonneg hl h0 hpos hmax (s := s) (i₀ := i₀) n
  have t1 := tail_nonneg hl hpos (s := s) (i₀ := i₀) n
  have hexp : 1 + tail s lam i₀ n ≤ Real.exp (pur s lam n) := by
    calc 1 + tail s lam i₀ n = Real.exp (Real.log (1 + tail s lam i₀ n)) :=
          (Real.exp_log (by positivity)).symm
      _ ≤ Real.exp (pur s lam n) := Real.exp_le_exp.2 h1
  have hA : tail s lam i₀ n ≤ pur s lam n * Real.exp (pur s lam n) := by
    have := exp_sub_one_le (pur s lam n); linarith
  have hE : Real.exp (pur s lam n) ≤ 2 := by
    calc Real.exp (pur s lam n) ≤ Real.exp (1 / 2) := Real.exp_le_exp.2 (by linarith)
      _ ≤ 2 := exp_half_le_two
  exact ⟨hA, by nlinarith⟩

/-- Lemma 2.1, second half: `p(2n) ≤ 4 p(n)²` when `p(n) ≤ 1/4`. -/
theorem pur_double (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀)
    (hmax : ∀ i ∈ s, lam i ≤ lam i₀) (n : ℕ) (hp : pur s lam n ≤ 1 / 4) :
    pur s lam (2 * n) ≤ 4 * pur s lam n ^ 2 := by
  obtain ⟨hA, -⟩ := tail_le hl h0 hpos hmax (s := s) (i₀ := i₀) n hp
  obtain ⟨-, hp0⟩ := pur_nonneg hl h0 hpos hmax (s := s) (i₀ := i₀) n
  have t1 := tail_nonneg hl hpos (s := s) (i₀ := i₀) n
  have t2 := tail_nonneg hl hpos (s := s) (i₀ := i₀) (2 * n)
  have t4 := tail_nonneg hl hpos (s := s) (i₀ := i₀) (2 * (2 * n))
  have hsq := tail_two_mul_le_sq hl hpos (s := s) (i₀ := i₀) n
  rw [pur_eq hl h0 hpos]
  have hlog2 : Real.log (1 + tail s lam i₀ (2 * n)) ≤ tail s lam i₀ (2 * n) := by
    have := Real.log_le_sub_one_of_pos (x := 1 + tail s lam i₀ (2 * n)) (by positivity)
    linarith
  have hlog4 : 0 ≤ Real.log (1 + tail s lam i₀ (2 * (2 * n))) := Real.log_nonneg (by linarith)
  -- e^{2p} ≤ 2
  have hE2 : Real.exp (pur s lam n) * Real.exp (pur s lam n) ≤ 2 := by
    rw [← Real.exp_add]
    calc Real.exp (pur s lam n + pur s lam n) ≤ Real.exp (1 / 2) :=
          Real.exp_le_exp.2 (by linarith)
      _ ≤ 2 := exp_half_le_two
  -- tail n ^ 2 ≤ (p e^p)^2 = p^2 e^{2p} ≤ 2 p^2
  have hsq2 : tail s lam i₀ n ^ 2 ≤ 2 * pur s lam n ^ 2 := by
    have hpe : 0 ≤ pur s lam n * Real.exp (pur s lam n) := by positivity
    have := mul_le_mul hA hA t1 hpe
    have hp2 : 0 ≤ pur s lam n ^ 2 := sq_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left hE2 hp2]
  linarith

/-- Lemma 2.1, eigenvalue form: every excited ratio satisfies `(λⱼ/λ₁)ⁿ ≤ 2 p(n)`. -/
theorem ratio_pow_le_two_pur (hl : ∀ i ∈ s, 0 ≤ lam i) (h0 : i₀ ∈ s) (hpos : 0 < lam i₀)
    (hmax : ∀ i ∈ s, lam i ≤ lam i₀) (n : ℕ) (hp : pur s lam n ≤ 1 / 4)
    {j : ι} (hj : j ∈ s) (hji : j ≠ i₀) :
    (lam j / lam i₀) ^ n ≤ 2 * pur s lam n := by
  obtain ⟨-, hB⟩ := tail_le hl h0 hpos hmax (s := s) (i₀ := i₀) n hp
  have hj' : j ∈ s.erase i₀ := mem_erase.2 ⟨hji, hj⟩
  have : (lam j / lam i₀) ^ n ≤ tail s lam i₀ n :=
    single_le_sum (fun i hi => pow_nonneg (div_nonneg (hl i (mem_of_mem_erase hi)) hpos.le) n) hj'
  linarith

end Eigen

/-! ## Part 2. Abstract 4D recursion from the two box properties -/

section Abstract
variable (lZ : ℕ → ℕ → ℕ → ℕ → ℝ)

/-- Every doubling defect is ≥ 0 (consequence of RP / positive transfer operator in each axis). -/
def Nonneg : Prop := ∀ a b c d,
  0 ≤ p1 lZ a b c d ∧ 0 ≤ p2 lZ a b c d ∧ 0 ≤ p3 lZ a b c d ∧ 0 ≤ p4 lZ a b c d

/-- Squaring lemma in each axis (consequence of a positive trace-class transfer operator). -/
def Squaring : Prop := ∀ a b c d,
  (p1 lZ a b c d ≤ 1 / 4 → p1 lZ (2 * a) b c d ≤ 4 * p1 lZ a b c d ^ 2) ∧
  (p2 lZ a b c d ≤ 1 / 4 → p2 lZ a (2 * b) c d ≤ 4 * p2 lZ a b c d ^ 2) ∧
  (p3 lZ a b c d ≤ 1 / 4 → p3 lZ a b (2 * c) d ≤ 4 * p3 lZ a b c d ^ 2) ∧
  (p4 lZ a b c d ≤ 1 / 4 → p4 lZ a b c (2 * d) ≤ 4 * p4 lZ a b c d ^ 2)

/-- The 4D recursion constant. Leading order is 480 = Σ_{i=1}^4 2^{4+i}; 512 absorbs the
higher-order terms for Δ ≤ η₄. -/
def C4 : ℝ := 512
/-- The 4D smallness threshold, 2⁻¹⁰ (same as the 2D paper). -/
def eta4 : ℝ := 1 / 1024

variable {lZ}

theorem delta4_nonneg (hN : Nonneg lZ) (n : ℕ) : 0 ≤ delta4 lZ n := by
  obtain ⟨h1, -, -, -⟩ := hN n n n n
  obtain ⟨-, h2, -, -⟩ := hN (2 * n) n n n
  obtain ⟨-, -, h3, -⟩ := hN (2 * n) (2 * n) n n
  obtain ⟨-, -, -, h4⟩ := hN (2 * n) (2 * n) (2 * n) n
  rw [delta4_decomp]; linarith

/-- Corner bounds: Δ4 decomposes in any order of the axes, so the last defect in each order
is ≤ Δ4. The last box has side n in the chosen axis and 2n in the other three. -/
theorem corner1 (hN : Nonneg lZ) (n : ℕ) : p1 lZ n (2 * n) (2 * n) (2 * n) ≤ delta4 lZ n := by
  obtain ⟨-, -, -, h4⟩ := hN n n n n
  obtain ⟨-, -, h3, -⟩ := hN n n n (2 * n)
  obtain ⟨-, h2, -, -⟩ := hN n n (2 * n) (2 * n)
  unfold delta4 p1 p2 p3 p4 at *; linarith

theorem corner2 (hN : Nonneg lZ) (n : ℕ) : p2 lZ (2 * n) n (2 * n) (2 * n) ≤ delta4 lZ n := by
  obtain ⟨-, -, h3, -⟩ := hN n n n n
  obtain ⟨-, -, -, h4⟩ := hN n n (2 * n) n
  obtain ⟨h1, -, -, -⟩ := hN n n (2 * n) (2 * n)
  unfold delta4 p1 p2 p3 p4 at *; linarith

theorem corner3 (hN : Nonneg lZ) (n : ℕ) : p3 lZ (2 * n) (2 * n) n (2 * n) ≤ delta4 lZ n := by
  obtain ⟨-, -, -, h4⟩ := hN n n n n
  obtain ⟨h1, -, -, -⟩ := hN n n n (2 * n)
  obtain ⟨-, h2, -, -⟩ := hN (2 * n) n n (2 * n)
  unfold delta4 p1 p2 p3 p4 at *; linarith

theorem corner4 (hN : Nonneg lZ) (n : ℕ) : p4 lZ (2 * n) (2 * n) (2 * n) n ≤ delta4 lZ n := by
  obtain ⟨h1, -, -, -⟩ := hN n n n n
  obtain ⟨-, h2, -, -⟩ := hN (2 * n) n n n
  obtain ⟨-, -, h3, -⟩ := hN (2 * n) (2 * n) n n
  unfold delta4 p1 p2 p3 p4 at *; linarith

/-- Prop. 2.2 recursion in 4D: if Δ4(n) ≤ η₄ then Δ4(2n) ≤ C₄ Δ4(n)². -/
theorem delta4_recursion (hN : Nonneg lZ) (hS : Squaring lZ) (n : ℕ)
    (h : delta4 lZ n ≤ eta4) : delta4 lZ (2 * n) ≤ C4 * delta4 lZ n ^ 2 := by
  unfold eta4 at h
  unfold C4
  have hΔ0 := delta4_nonneg hN n
  have c1 := corner1 hN n
  have c2 := corner2 hN n
  have c3 := corner3 hN n
  have c4 := corner4 hN n
  -- X1 = p1(n,2n,2n,2n) ≤ Δ ; Y1 = p1((2n)^4) ≤ 4Δ²
  have X1_0 := (hN n (2 * n) (2 * n) (2 * n)).1
  have Y1 : p1 lZ (2 * n) (2 * n) (2 * n) (2 * n) ≤ 4 * delta4 lZ n ^ 2 := by
    have := (hS n (2 * n) (2 * n) (2 * n)).1 (by linarith)
    nlinarith [mul_le_mul c1 c1 X1_0 hΔ0]
  have Y1_0 := (hN (2 * n) (2 * n) (2 * n) (2 * n)).1
  -- X2 = p2(4n,n,2n,2n) ≤ 2 p2(2n,n,2n,2n) + Y1 ≤ 2Δ + 4Δ²
  have X2_0 := (hN (2 * (2 * n)) n (2 * n) (2 * n)).2.1
  have X2 : p2 lZ (2 * (2 * n)) n (2 * n) (2 * n) ≤ 2 * delta4 lZ n + 4 * delta4 lZ n ^ 2 := by
    have r := (hN (2 * n) n (2 * n) (2 * n)).1   -- p1(2n,n,2n,2n) ≥ 0
    unfold p1 p2 at *; linarith
  have X2' : p2 lZ (2 * (2 * n)) n (2 * n) (2 * n) ≤ (513 / 256) * delta4 lZ n := by
    nlinarith
  have Y2 : p2 lZ (2 * (2 * n)) (2 * n) (2 * n) (2 * n) ≤ 17 * delta4 lZ n ^ 2 := by
    have := (hS (2 * (2 * n)) n (2 * n) (2 * n)).2.1 (by linarith)
    nlinarith [mul_le_mul X2' X2' X2_0 (by positivity : (0:ℝ) ≤ (513 / 256) * delta4 lZ n)]
  have Y2_0 := (hN (2 * (2 * n)) (2 * n) (2 * n) (2 * n)).2.1
  -- X3 = p3(4n,4n,n,2n) ≤ 4Δ + 2 Y1 + Y2
  have X3a : p3 lZ (2 * (2 * n)) (2 * n) n (2 * n) ≤
      2 * delta4 lZ n + p1 lZ (2 * n) (2 * n) (2 * n) (2 * n) := by
    have r := (hN (2 * n) (2 * n) n (2 * n)).1   -- p1(2n,2n,n,2n) ≥ 0
    unfold p1 p3 at *; linarith
  have X3_0 := (hN (2 * (2 * n)) (2 * (2 * n)) n (2 * n)).2.2.1
  have X3 : p3 lZ (2 * (2 * n)) (2 * (2 * n)) n (2 * n) ≤ 4 * delta4 lZ n + 25 * delta4 lZ n ^ 2 := by
    have r := (hN (2 * (2 * n)) (2 * n) n (2 * n)).2.1   -- p2(4n,2n,n,2n) ≥ 0
    unfold p2 p3 at *; linarith
  have X3' : p3 lZ (2 * (2 * n)) (2 * (2 * n)) n (2 * n) ≤ (4121 / 1024) * delta4 lZ n := by
    nlinarith
  have Y3 : p3 lZ (2 * (2 * n)) (2 * (2 * n)) (2 * n) (2 * n) ≤ 66 * delta4 lZ n ^ 2 := by
    have := (hS (2 * (2 * n)) (2 * (2 * n)) n (2 * n)).2.2.1 (by linarith)
    nlinarith [mul_le_mul X3' X3' X3_0 (by positivity : (0:ℝ) ≤ (4121 / 1024) * delta4 lZ n)]
  have Y3_0 := (hN (2 * (2 * n)) (2 * (2 * n)) (2 * n) (2 * n)).2.2.1
  -- X4 = p4(4n,4n,4n,n) ≤ 8Δ + 4 Y1 + 2 Y2 + Y3
  have X4a : p4 lZ (2 * (2 * n)) (2 * n) (2 * n) n ≤
      2 * delta4 lZ n + p1 lZ (2 * n) (2 * n) (2 * n) (2 * n) := by
    have r := (hN (2 * n) (2 * n) (2 * n) n).1
    unfold p1 p4 at *; linarith
  have X4b : p4 lZ (2 * (2 * n)) (2 * (2 * n)) (2 * n) n ≤
      4 * delta4 lZ n + 2 * p1 lZ (2 * n) (2 * n) (2 * n) (2 * n)
        + p2 lZ (2 * (2 * n)) (2 * n) (2 * n) (2 * n) := by
    have r := (hN (2 * (2 * n)) (2 * n) (2 * n) n).2.1
    unfold p2 p4 at *; linarith
  have X4_0 := (hN (2 * (2 * n)) (2 * (2 * n)) (2 * (2 * n)) n).2.2.2
  have X4 : p4 lZ (2 * (2 * n)) (2 * (2 * n)) (2 * (2 * n)) n ≤
      8 * delta4 lZ n + 116 * delta4 lZ n ^ 2 := by
    have r := (hN (2 * (2 * n)) (2 * (2 * n)) (2 * n) n).2.2.1
    unfold p3 p4 at *; linarith
  have X4' : p4 lZ (2 * (2 * n)) (2 * (2 * n)) (2 * (2 * n)) n ≤ (8308 / 1024) * delta4 lZ n := by
    nlinarith
  have Y4 : p4 lZ (2 * (2 * n)) (2 * (2 * n)) (2 * (2 * n)) (2 * n) ≤ 265 * delta4 lZ n ^ 2 := by
    have := (hS (2 * (2 * n)) (2 * (2 * n)) (2 * (2 * n)) n).2.2.2 (by linarith)
    nlinarith [mul_le_mul X4' X4' X4_0 (by positivity : (0:ℝ) ≤ (8308 / 1024) * delta4 lZ n)]
  -- assemble: Δ4(2n) = 8 Y1 + 4 Y2 + 2 Y3 + Y4
  rw [delta4_decomp]
  linarith

/-- Iterating the recursion: Δ4(2ᵏ n) ≤ 2⁻⁹ · 2^(−2ᵏ). -/
theorem delta4_iter (hN : Nonneg lZ) (hS : Squaring lZ) (n : ℕ) (h : delta4 lZ n ≤ eta4) (k : ℕ) :
    delta4 lZ (2 ^ k * n) ≤ (1 / 512) * (1 / 2) ^ (2 ^ k) := by
  induction k with
  | zero => unfold eta4 at h; norm_num; linarith
  | succ k ih =>
    have hk : (1 / 2 : ℝ) ^ (2 ^ k) ≤ 1 / 2 :=
      pow_le_of_le_one (by norm_num) (by norm_num) (by positivity)
    have hsmall : delta4 lZ (2 ^ k * n) ≤ eta4 := by unfold eta4; linarith
    have hrec := delta4_recursion hN hS (2 ^ k * n) hsmall
    have h0 := delta4_nonneg hN (2 ^ k * n)
    have hsq : delta4 lZ (2 ^ k * n) ^ 2 ≤ ((1 / 512) * (1 / 2) ^ (2 ^ k)) ^ 2 :=
      pow_le_pow_left₀ h0 ih 2
    rw [show 2 ^ (k + 1) * n = 2 * (2 ^ k * n) by ring, pow_succ, pow_mul]
    unfold C4 at hrec
    nlinarith

end Abstract

/-! ## Part 3. A finite transfer model in one axis, and the ratio bound -/

/-- Finite transfer model in the first axis: `log Z(a,b,c,d) = log Σᵢ λᵢ(b,c,d)^a` with
λᵢ ≥ 0 and a strictly positive maximal eigenvalue `top`. Finite truncation of a positive
trace-class transfer operator (RP + Luscher positivity for the Wilson action: assumed). -/
structure FiniteTransfer (lZ : ℕ → ℕ → ℕ → ℕ → ℝ) (ι : Type*) [DecidableEq ι] where
  s : ℕ → ℕ → ℕ → Finset ι
  lam : ℕ → ℕ → ℕ → ι → ℝ
  top : ℕ → ℕ → ℕ → ι
  nonneg : ∀ b c d, ∀ i ∈ s b c d, 0 ≤ lam b c d i
  top_mem : ∀ b c d, top b c d ∈ s b c d
  top_pos : ∀ b c d, 0 < lam b c d (top b c d)
  top_max : ∀ b c d, ∀ i ∈ s b c d, lam b c d i ≤ lam b c d (top b c d)
  trace : ∀ a b c d, lZ a b c d = Real.log (∑ i ∈ s b c d, lam b c d i ^ a)

namespace FiniteTransfer
variable {lZ : ℕ → ℕ → ℕ → ℕ → ℝ} {ι : Type*} [DecidableEq ι]

theorem p1_eq_pur (M : FiniteTransfer lZ ι) (a b c d : ℕ) : p1 lZ a b c d = pur (M.s b c d) (M.lam b c d) a := by
  unfold p1 pur trS; rw [M.trace, M.trace]

theorem p1_nonneg (M : FiniteTransfer lZ ι) (a b c d : ℕ) : 0 ≤ p1 lZ a b c d := by
  rw [M.p1_eq_pur]
  exact (pur_nonneg (M.nonneg b c d) (M.top_mem b c d) (M.top_pos b c d) (M.top_max b c d) a).2

theorem p1_squaring (M : FiniteTransfer lZ ι) (a b c d : ℕ) (h : p1 lZ a b c d ≤ 1 / 4) :
    p1 lZ (2 * a) b c d ≤ 4 * p1 lZ a b c d ^ 2 := by
  rw [M.p1_eq_pur, M.p1_eq_pur] at *
  exact pur_double (M.nonneg b c d) (M.top_mem b c d) (M.top_pos b c d) (M.top_max b c d) a h

theorem ratio_pow_le (M : FiniteTransfer lZ ι) (a b c d : ℕ) (h : p1 lZ a b c d ≤ 1 / 4) {j : ι} (hj : j ∈ M.s b c d)
    (hji : j ≠ M.top b c d) :
    (M.lam b c d j / M.lam b c d (M.top b c d)) ^ a ≤ 2 * p1 lZ a b c d := by
  rw [M.p1_eq_pur] at *
  exact ratio_pow_le_two_pur (M.nonneg b c d) (M.top_mem b c d) (M.top_pos b c d)
    (M.top_max b c d) a h hj hji

end FiniteTransfer

/-- Four finite transfer models, one per axis (axes 2,3,4 via permuted arguments), give the
two abstract box properties. -/
theorem nonneg_and_squaring_of_models {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : FiniteTransfer lZ ι₁)
    (M2 : FiniteTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : FiniteTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : FiniteTransfer (fun a b c d => lZ d b c a) ι₄) :
    Nonneg lZ ∧ Squaring lZ := by
  have e2 : ∀ a b c d, p2 lZ a b c d = p1 (fun a b c d => lZ b a c d) b a c d := fun _ _ _ _ => rfl
  have e3 : ∀ a b c d, p3 lZ a b c d = p1 (fun a b c d => lZ c b a d) c b a d := fun _ _ _ _ => rfl
  have e4 : ∀ a b c d, p4 lZ a b c d = p1 (fun a b c d => lZ d b c a) d b c a := fun _ _ _ _ => rfl
  refine ⟨fun a b c d => ⟨M1.p1_nonneg a b c d, ?_, ?_, ?_⟩,
    fun a b c d => ⟨M1.p1_squaring a b c d, ?_, ?_, ?_⟩⟩
  · rw [e2]; exact M2.p1_nonneg b a c d
  · rw [e3]; exact M3.p1_nonneg c b a d
  · rw [e4]; exact M4.p1_nonneg d b c a
  · rw [e2, e2]; exact M2.p1_squaring b a c d
  · rw [e3, e3]; exact M3.p1_squaring c b a d
  · rw [e4, e4]; exact M4.p1_squaring d b c a

/-- Prop. 2.2 in 4D (finite-dimensional form). If Δ4(n) ≤ η₄, then on every spatial torus
(2ᵏn)³ the time transfer matrix has `(λ₂/λ₁)^(2ᵏ n) ≤ 2^(−2ᵏ)`, i.e. λ₂/λ₁ ≤ 2^(−1/n). -/
theorem finite_volume_criterion {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : FiniteTransfer lZ ι₁)
    (M2 : FiniteTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : FiniteTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : FiniteTransfer (fun a b c d => lZ d b c a) ι₄)
    (n : ℕ) (h : delta4 lZ n ≤ eta4) (k : ℕ) :
    let m := 2 ^ k * n
    ∀ j ∈ M1.s m m m, j ≠ M1.top m m m →
      (M1.lam m m m j / M1.lam m m m (M1.top m m m)) ^ m ≤ (1 / 2) ^ (2 ^ k) := by
  intro m j hj hji
  obtain ⟨hN, hS⟩ := nonneg_and_squaring_of_models M1 M2 M3 M4
  have hΔ := delta4_iter hN hS n h k
  -- p1(m⁴) ≤ Δ4(m)/8
  have hp : p1 lZ m m m m ≤ delta4 lZ m / 8 := by
    obtain ⟨-, h2, -, -⟩ := hN (2 * m) m m m
    obtain ⟨-, -, h3, -⟩ := hN (2 * m) (2 * m) m m
    obtain ⟨-, -, -, h4⟩ := hN (2 * m) (2 * m) (2 * m) m
    have := delta4_decomp lZ m
    linarith
  have hpow : (0:ℝ) ≤ (1 / 2) ^ (2 ^ k) := by positivity
  have hpow1 : (1 / 2 : ℝ) ^ (2 ^ k) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  have hp14 : p1 lZ m m m m ≤ 1 / 4 := by linarith
  have := M1.ratio_pow_le m m m m hp14 hj hji
  linarith

/-- The same, in the paper's form: λ₂/λ₁ ≤ e^{−(log 2)/n} on every spatial torus (2ᵏn)³. -/
theorem finite_volume_criterion_exp {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : FiniteTransfer lZ ι₁)
    (M2 : FiniteTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : FiniteTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : FiniteTransfer (fun a b c d => lZ d b c a) ι₄)
    (n : ℕ) (hn : 0 < n) (h : delta4 lZ n ≤ eta4) (k : ℕ) :
    let m := 2 ^ k * n
    ∀ j ∈ M1.s m m m, j ≠ M1.top m m m →
      M1.lam m m m j / M1.lam m m m (M1.top m m m) ≤ Real.exp (-(Real.log 2) / n) := by
  intro m j hj hji
  have hx := finite_volume_criterion M1 M2 M3 M4 n h k j hj hji
  have hm : m ≠ 0 := by positivity
  have hx0 : 0 ≤ M1.lam m m m j / M1.lam m m m (M1.top m m m) :=
    div_nonneg (M1.nonneg m m m j hj) (M1.top_pos m m m).le
  -- compare m-th powers: e^{-(log 2)/n} ^ m = 2^(-2^k) = (1/2)^(2^k)
  have hE : Real.exp (-(Real.log 2) / n) ^ m = (1 / 2 : ℝ) ^ (2 ^ k) := by
    rw [← Real.exp_nat_mul, show (1 / 2 : ℝ) = Real.exp (-(Real.log 2)) by
      rw [Real.exp_neg, Real.exp_log (by norm_num)]; norm_num, ← Real.exp_nat_mul]
    congr 1
    simp only [m]
    push_cast
    field_simp
  rw [← hE] at hx
  exact (pow_le_pow_iff_left₀ hx0 (Real.exp_pos _).le hm).1 hx

end BoxRecursion
