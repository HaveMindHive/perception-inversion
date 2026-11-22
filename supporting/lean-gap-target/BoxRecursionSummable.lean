import Mathlib
import BoxRecursion

/-!
# Box recursion with a summable (trace-class) eigenvalue family (11-22-2026)

Closes the "finite family" gap in `BoxRecursion.FiniteTransfer` (raised in an internal
review):

* the eigenvalues of the transfer operator in one axis form an arbitrary family
  `lam : ι → ℝ` (ι may be infinite), `lam ≥ 0`, with `Summable (lam ^ a)` for every `a ≥ 1`
  (trace class of Kᵃ), and a top eigenvalue `lam top > 0` dominating all others;
* `lZ a b c d = log Σ' lam(b,c,d)ᵢ ^ a` is assumed ONLY when all four sides are ≥ 1.
  There is no `a = 0` identity (Tr K⁰ = ∞ for the real operator).

Since the trace identity says nothing at a zero side, the abstract box properties are
applied to the truncation `trunc lZ` (set to 0 on any box with a zero side). `trunc lZ`
agrees with `lZ` on every box the recursion touches (sides n, 2n, 4n, times 2ᵏ, n ≥ 1),
and satisfies the unrestricted `Nonneg` and `Squaring`, so `delta4_iter` is reused as is.
No `sorry`, no new axioms.
-/

noncomputable section
set_option linter.unusedSectionVars false
open BoxDoubling BoxRecursion

namespace BoxRecursionSummable

/-! ## Part 1. Squaring lemma for a summable family -/

section Eigen
variable {ι : Type*} [DecidableEq ι]

/-- Spectral hypotheses on one eigenvalue family. -/
structure Spec (lam : ι → ℝ) (i₀ : ι) : Prop where
  nonneg : ∀ i, 0 ≤ lam i
  pos : 0 < lam i₀
  max : ∀ i, lam i ≤ lam i₀
  summable : ∀ a, 1 ≤ a → Summable fun i => lam i ^ a

/-- `Tr Kⁿ = Σ' λᵢⁿ`. -/
def trT (lam : ι → ℝ) (n : ℕ) : ℝ := ∑' i, lam i ^ n

/-- Doubling defect `2 log Tr Kⁿ − log Tr K²ⁿ`. -/
def purT (lam : ι → ℝ) (n : ℕ) : ℝ := 2 * Real.log (trT lam n) - Real.log (trT lam (2 * n))

/-- Excited tail `Σ'_{i ≠ i₀} (λᵢ/λ₁)ⁿ`. -/
def tailT (lam : ι → ℝ) (i₀ : ι) (n : ℕ) : ℝ :=
  ∑' i, if i = i₀ then 0 else (lam i / lam i₀) ^ n

/-- Purity for nonnegative summable families: `Σ' yᵢ² ≤ (Σ' yᵢ)²`. -/
theorem tsum_sq_le_sq_tsum {y : ι → ℝ} (hy0 : ∀ i, 0 ≤ y i) (hy : Summable y)
    (hy2 : Summable fun i => y i ^ 2) : ∑' i, y i ^ 2 ≤ (∑' i, y i) ^ 2 := by
  calc ∑' i, y i ^ 2 ≤ ∑' i, y i * ∑' j, y j :=
        Summable.tsum_le_tsum (fun i => by
          rw [sq]; exact mul_le_mul_of_nonneg_left (hy.le_tsum i fun j _ => hy0 j) (hy0 i))
          hy2 (hy.mul_right _)
    _ = (∑' i, y i) ^ 2 := by rw [tsum_mul_right, sq]

variable {lam : ι → ℝ} {i₀ : ι}

namespace Spec
variable (H : Spec lam i₀)
include H

theorem ratio_nonneg (i : ι) (n : ℕ) : 0 ≤ (lam i / lam i₀) ^ n :=
  pow_nonneg (div_nonneg (H.nonneg i) H.pos.le) n

theorem ite_nonneg (i : ι) (n : ℕ) : 0 ≤ if i = i₀ then (0 : ℝ) else (lam i / lam i₀) ^ n := by
  split_ifs
  · exact le_rfl
  · exact H.ratio_nonneg i n

theorem ratio_summable {n : ℕ} (hn : 1 ≤ n) : Summable fun i => (lam i / lam i₀) ^ n := by
  simpa only [div_pow] using (H.summable n hn).div_const (lam i₀ ^ n)

theorem tail_summable {n : ℕ} (hn : 1 ≤ n) :
    Summable fun i => if i = i₀ then (0 : ℝ) else (lam i / lam i₀) ^ n :=
  Summable.of_nonneg_of_le (H.ite_nonneg · n)
    (fun i => by split_ifs <;> [exact H.ratio_nonneg i n; exact le_rfl]) (H.ratio_summable hn)

theorem tail_nonneg (n : ℕ) : 0 ≤ tailT lam i₀ n := tsum_nonneg (H.ite_nonneg · n)

theorem tail_two_mul_le {n : ℕ} (hn : 1 ≤ n) : tailT lam i₀ (2 * n) ≤ tailT lam i₀ n := by
  refine Summable.tsum_le_tsum (fun i => ?_) (H.tail_summable (by omega)) (H.tail_summable hn)
  split_ifs
  · exact le_rfl
  · exact pow_le_pow_of_le_one (div_nonneg (H.nonneg i) H.pos.le)
      ((div_le_one H.pos).2 (H.max i)) (by omega)

theorem tail_two_mul_le_sq {n : ℕ} (hn : 1 ≤ n) : tailT lam i₀ (2 * n) ≤ tailT lam i₀ n ^ 2 := by
  have e : tailT lam i₀ (2 * n) =
      ∑' i, (if i = i₀ then (0 : ℝ) else (lam i / lam i₀) ^ n) ^ 2 := by
    unfold tailT; congr 1; funext i; split_ifs <;> ring
  rw [e]
  refine tsum_sq_le_sq_tsum (H.ite_nonneg · n) (H.tail_summable hn) ?_
  convert H.tail_summable (n := 2 * n) (by omega) using 1
  funext i; split_ifs <;> ring

theorem tr_eq {n : ℕ} (hn : 1 ≤ n) : trT lam n = lam i₀ ^ n * (1 + tailT lam i₀ n) := by
  have e : ∑' i, (lam i / lam i₀) ^ n = 1 + tailT lam i₀ n := by
    rw [(H.ratio_summable hn).tsum_eq_add_tsum_ite i₀, div_self H.pos.ne', one_pow]; rfl
  unfold trT
  rw [← e, ← tsum_mul_left]
  congr 1; funext i
  rw [div_pow]; field_simp
  exact (mul_div_cancel_right₀ _ (pow_pos H.pos n).ne').symm

theorem pur_eq {n : ℕ} (hn : 1 ≤ n) :
    purT lam n = 2 * Real.log (1 + tailT lam i₀ n) - Real.log (1 + tailT lam i₀ (2 * n)) := by
  have t1 := H.tail_nonneg n
  have t2 := H.tail_nonneg (2 * n)
  unfold purT
  rw [H.tr_eq hn, H.tr_eq (by omega),
    Real.log_mul (pow_pos H.pos _).ne' (by positivity),
    Real.log_mul (pow_pos H.pos _).ne' (by positivity), Real.log_pow, Real.log_pow]
  push_cast
  ring

theorem pur_nonneg {n : ℕ} (hn : 1 ≤ n) :
    Real.log (1 + tailT lam i₀ n) ≤ purT lam n ∧ 0 ≤ purT lam n := by
  have t1 := H.tail_nonneg n
  have t2 := H.tail_nonneg (2 * n)
  have hle := H.tail_two_mul_le hn
  rw [H.pur_eq hn]
  have hlog : Real.log (1 + tailT lam i₀ (2 * n)) ≤ Real.log (1 + tailT lam i₀ n) :=
    Real.log_le_log (by positivity) (by linarith)
  have hnn : 0 ≤ Real.log (1 + tailT lam i₀ n) := Real.log_nonneg (by linarith)
  constructor <;> linarith

/-- Lemma 2.1, first half: `tail ≤ p e^p ≤ 2p` when `p ≤ 1/4`. -/
theorem tail_le {n : ℕ} (hn : 1 ≤ n) (hp : purT lam n ≤ 1 / 4) :
    tailT lam i₀ n ≤ purT lam n * Real.exp (purT lam n) ∧ tailT lam i₀ n ≤ 2 * purT lam n := by
  obtain ⟨h1, h2⟩ := H.pur_nonneg hn
  have t1 := H.tail_nonneg n
  have hexp : 1 + tailT lam i₀ n ≤ Real.exp (purT lam n) := by
    calc 1 + tailT lam i₀ n = Real.exp (Real.log (1 + tailT lam i₀ n)) :=
          (Real.exp_log (by positivity)).symm
      _ ≤ Real.exp (purT lam n) := Real.exp_le_exp.2 h1
  have hA : tailT lam i₀ n ≤ purT lam n * Real.exp (purT lam n) := by
    have := exp_sub_one_le (purT lam n); linarith
  have hE : Real.exp (purT lam n) ≤ 2 := by
    calc Real.exp (purT lam n) ≤ Real.exp (1 / 2) := Real.exp_le_exp.2 (by linarith)
      _ ≤ 2 := exp_half_le_two
  exact ⟨hA, by nlinarith⟩

/-- Lemma 2.1, second half: `p(2n) ≤ 4 p(n)²` when `p(n) ≤ 1/4`. -/
theorem pur_double {n : ℕ} (hn : 1 ≤ n) (hp : purT lam n ≤ 1 / 4) :
    purT lam (2 * n) ≤ 4 * purT lam n ^ 2 := by
  obtain ⟨hA, -⟩ := H.tail_le hn hp
  obtain ⟨-, hp0⟩ := H.pur_nonneg hn
  have t1 := H.tail_nonneg n
  have t2 := H.tail_nonneg (2 * n)
  have t4 := H.tail_nonneg (2 * (2 * n))
  have hsq := H.tail_two_mul_le_sq hn
  rw [H.pur_eq (by omega)]
  have hlog2 : Real.log (1 + tailT lam i₀ (2 * n)) ≤ tailT lam i₀ (2 * n) := by
    have := Real.log_le_sub_one_of_pos (x := 1 + tailT lam i₀ (2 * n)) (by positivity)
    linarith
  have hlog4 : 0 ≤ Real.log (1 + tailT lam i₀ (2 * (2 * n))) := Real.log_nonneg (by linarith)
  have hE2 : Real.exp (purT lam n) * Real.exp (purT lam n) ≤ 2 := by
    rw [← Real.exp_add]
    calc Real.exp (purT lam n + purT lam n) ≤ Real.exp (1 / 2) :=
          Real.exp_le_exp.2 (by linarith)
      _ ≤ 2 := exp_half_le_two
  have hsq2 : tailT lam i₀ n ^ 2 ≤ 2 * purT lam n ^ 2 := by
    have hpe : 0 ≤ purT lam n * Real.exp (purT lam n) := by positivity
    have := mul_le_mul hA hA t1 hpe
    have hp2 : 0 ≤ purT lam n ^ 2 := sq_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left hE2 hp2]
  linarith

/-- Lemma 2.1, eigenvalue form: every excited ratio satisfies `(λⱼ/λ₁)ⁿ ≤ 2 p(n)`. -/
theorem ratio_pow_le_two_pur {n : ℕ} (hn : 1 ≤ n) (hp : purT lam n ≤ 1 / 4)
    {j : ι} (hji : j ≠ i₀) : (lam j / lam i₀) ^ n ≤ 2 * purT lam n := by
  obtain ⟨-, hB⟩ := H.tail_le hn hp
  have h := (H.tail_summable hn).le_tsum j fun k _ => H.ite_nonneg k n
  simp only [if_neg hji] at h
  unfold tailT at hB
  linarith

end Spec
end Eigen

/-! ## Part 2. Summable transfer model, truncation, and the criterion -/

/-- Summable transfer model in the first axis: for each spatial box (b, c, d) a family of
eigenvalues `lam ≥ 0` (any index type, possibly infinite) with `Σ' lamᵃ < ∞` for every
`a ≥ 1` (Kᵃ trace class) and a dominant top eigenvalue `> 0`; and
`log Z(a,b,c,d) = log Σ' lamᵢ(b,c,d)ᵃ` only when all four sides are ≥ 1. -/
structure SummableTransfer (lZ : ℕ → ℕ → ℕ → ℕ → ℝ) (ι : Type*) where
  lam : ℕ → ℕ → ℕ → ι → ℝ
  top : ℕ → ℕ → ℕ → ι
  nonneg : ∀ b c d i, 0 ≤ lam b c d i
  top_pos : ∀ b c d, 0 < lam b c d (top b c d)
  top_max : ∀ b c d i, lam b c d i ≤ lam b c d (top b c d)
  summable : ∀ b c d a, 1 ≤ a → Summable fun i => lam b c d i ^ a
  trace : ∀ a b c d, 1 ≤ a → 1 ≤ b → 1 ≤ c → 1 ≤ d →
    lZ a b c d = Real.log (∑' i, lam b c d i ^ a)

/-- `lZ` set to 0 on boxes with a zero side (where no trace identity is assumed). -/
def trunc (lZ : ℕ → ℕ → ℕ → ℕ → ℝ) : ℕ → ℕ → ℕ → ℕ → ℝ :=
  fun a b c d => if a = 0 ∨ b = 0 ∨ c = 0 ∨ d = 0 then 0 else lZ a b c d

section Trunc
variable {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}

theorem p1_trunc_of_zero {a b c d : ℕ} (h : a = 0 ∨ b = 0 ∨ c = 0 ∨ d = 0) :
    p1 (trunc lZ) a b c d = 0 := by
  unfold p1 trunc; rw [if_pos h, if_pos (by omega)]; ring

theorem p1_trunc_of_pos {a b c d : ℕ} (ha : a ≠ 0) (hb : b ≠ 0) (hc : c ≠ 0) (hd : d ≠ 0) :
    p1 (trunc lZ) a b c d = p1 lZ a b c d := by
  unfold p1 trunc; rw [if_neg (by omega), if_neg (by omega)]

theorem delta4_trunc {n : ℕ} (hn : 0 < n) : delta4 (trunc lZ) n = delta4 lZ n := by
  unfold delta4 trunc; rw [if_neg (by omega), if_neg (by omega)]

theorem trunc_perm2 : trunc (fun a b c d => lZ b a c d) = fun a b c d => trunc lZ b a c d := by
  funext a b c d; simp only [trunc]; split_ifs <;> first | rfl | (exfalso; omega)

theorem trunc_perm3 : trunc (fun a b c d => lZ c b a d) = fun a b c d => trunc lZ c b a d := by
  funext a b c d; simp only [trunc]; split_ifs <;> first | rfl | (exfalso; omega)

theorem trunc_perm4 : trunc (fun a b c d => lZ d b c a) = fun a b c d => trunc lZ d b c a := by
  funext a b c d; simp only [trunc]; split_ifs <;> first | rfl | (exfalso; omega)

end Trunc

namespace SummableTransfer
variable {lZ : ℕ → ℕ → ℕ → ℕ → ℝ} {ι : Type*} [DecidableEq ι]

theorem spec (M : SummableTransfer lZ ι) (b c d : ℕ) : Spec (M.lam b c d) (M.top b c d) :=
  ⟨M.nonneg b c d, M.top_pos b c d, M.top_max b c d, M.summable b c d⟩

theorem p1_eq_pur (M : SummableTransfer lZ ι) {a b c d : ℕ} (ha : 1 ≤ a) (hb : 1 ≤ b)
    (hc : 1 ≤ c) (hd : 1 ≤ d) : p1 lZ a b c d = purT (M.lam b c d) a := by
  unfold p1 purT trT; rw [M.trace a b c d ha hb hc hd, M.trace (2 * a) b c d (by omega) hb hc hd]

theorem p1_trunc_nonneg (M : SummableTransfer lZ ι) (a b c d : ℕ) :
    0 ≤ p1 (trunc lZ) a b c d := by
  by_cases h : a = 0 ∨ b = 0 ∨ c = 0 ∨ d = 0
  · rw [p1_trunc_of_zero h]
  · push Not at h
    rw [p1_trunc_of_pos h.1 h.2.1 h.2.2.1 h.2.2.2, M.p1_eq_pur (by omega) (by omega) (by omega)
      (by omega)]
    exact ((M.spec b c d).pur_nonneg (by omega)).2

theorem p1_trunc_squaring (M : SummableTransfer lZ ι) (a b c d : ℕ)
    (hp : p1 (trunc lZ) a b c d ≤ 1 / 4) :
    p1 (trunc lZ) (2 * a) b c d ≤ 4 * p1 (trunc lZ) a b c d ^ 2 := by
  by_cases h : a = 0 ∨ b = 0 ∨ c = 0 ∨ d = 0
  · rw [p1_trunc_of_zero h, p1_trunc_of_zero (by omega)]; norm_num
  · push Not at h
    obtain ⟨ha, hb, hc, hd⟩ := h
    rw [p1_trunc_of_pos ha hb hc hd, M.p1_eq_pur (by omega) (by omega) (by omega) (by omega)] at *
    rw [p1_trunc_of_pos (by omega) hb hc hd, M.p1_eq_pur (by omega) (by omega) (by omega) (by omega)]
    exact (M.spec b c d).pur_double (by omega) hp

end SummableTransfer

/-- Four summable transfer models (one per axis, permuted arguments) give the two abstract
box properties for `trunc lZ`. -/
theorem nonneg_and_squaring_of_summable_models {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : SummableTransfer lZ ι₁)
    (M2 : SummableTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : SummableTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : SummableTransfer (fun a b c d => lZ d b c a) ι₄) :
    Nonneg (trunc lZ) ∧ Squaring (trunc lZ) := by
  have e2 : ∀ a b c d, p2 (trunc lZ) a b c d =
      p1 (trunc fun a b c d => lZ b a c d) b a c d := fun _ _ _ _ => by rw [trunc_perm2]; rfl
  have e3 : ∀ a b c d, p3 (trunc lZ) a b c d =
      p1 (trunc fun a b c d => lZ c b a d) c b a d := fun _ _ _ _ => by rw [trunc_perm3]; rfl
  have e4 : ∀ a b c d, p4 (trunc lZ) a b c d =
      p1 (trunc fun a b c d => lZ d b c a) d b c a := fun _ _ _ _ => by rw [trunc_perm4]; rfl
  refine ⟨fun a b c d => ⟨M1.p1_trunc_nonneg a b c d, ?_, ?_, ?_⟩,
    fun a b c d => ⟨M1.p1_trunc_squaring a b c d, ?_, ?_, ?_⟩⟩
  · rw [e2]; exact M2.p1_trunc_nonneg b a c d
  · rw [e3]; exact M3.p1_trunc_nonneg c b a d
  · rw [e4]; exact M4.p1_trunc_nonneg d b c a
  · rw [e2, e2]; exact M2.p1_trunc_squaring b a c d
  · rw [e3, e3]; exact M3.p1_trunc_squaring c b a d
  · rw [e4, e4]; exact M4.p1_trunc_squaring d b c a

/-- Prop. 2.2 in 4D, trace-class form. If n ≥ 1 and Δ4(n) ≤ η₄, then on every spatial torus
(2ᵏn)³ every excited eigenvalue of the time transfer operator has
`(λⱼ/λ₁)^(2ᵏ n) ≤ 2^(−2ᵏ)`. -/
theorem summable_volume_criterion {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : SummableTransfer lZ ι₁)
    (M2 : SummableTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : SummableTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : SummableTransfer (fun a b c d => lZ d b c a) ι₄)
    (n : ℕ) (hn : 0 < n) (h : delta4 lZ n ≤ eta4) (k : ℕ) :
    let m := 2 ^ k * n
    ∀ j, j ≠ M1.top m m m →
      (M1.lam m m m j / M1.lam m m m (M1.top m m m)) ^ m ≤ (1 / 2) ^ (2 ^ k) := by
  intro m j hji
  have hm : 0 < m := Nat.mul_pos (by positivity) hn
  obtain ⟨hN, hS⟩ := nonneg_and_squaring_of_summable_models M1 M2 M3 M4
  have hΔ := delta4_iter hN hS n (by rw [delta4_trunc hn]; exact h) k
  have hp : p1 (trunc lZ) m m m m ≤ delta4 (trunc lZ) m / 8 := by
    obtain ⟨-, h2, -, -⟩ := hN (2 * m) m m m
    obtain ⟨-, -, h3, -⟩ := hN (2 * m) (2 * m) m m
    obtain ⟨-, -, -, h4⟩ := hN (2 * m) (2 * m) (2 * m) m
    have := delta4_decomp (trunc lZ) m
    linarith
  have hpow : (0:ℝ) ≤ (1 / 2) ^ (2 ^ k) := by positivity
  have hpow1 : (1 / 2 : ℝ) ^ (2 ^ k) ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
  rw [p1_trunc_of_pos hm.ne' hm.ne' hm.ne' hm.ne', M1.p1_eq_pur hm hm hm hm] at hp
  have hp14 : purT (M1.lam m m m) m ≤ 1 / 4 := by linarith
  have := (M1.spec m m m).ratio_pow_le_two_pur hm hp14 hji
  linarith

/-- The same, in the paper's form: λⱼ/λ₁ ≤ e^{−(log 2)/n} on every spatial torus (2ᵏn)³. -/
theorem summable_volume_criterion_exp {lZ : ℕ → ℕ → ℕ → ℕ → ℝ}
    {ι₁ ι₂ ι₃ ι₄ : Type*} [DecidableEq ι₁] [DecidableEq ι₂] [DecidableEq ι₃] [DecidableEq ι₄]
    (M1 : SummableTransfer lZ ι₁)
    (M2 : SummableTransfer (fun a b c d => lZ b a c d) ι₂)
    (M3 : SummableTransfer (fun a b c d => lZ c b a d) ι₃)
    (M4 : SummableTransfer (fun a b c d => lZ d b c a) ι₄)
    (n : ℕ) (hn : 0 < n) (h : delta4 lZ n ≤ eta4) (k : ℕ) :
    let m := 2 ^ k * n
    ∀ j, j ≠ M1.top m m m →
      M1.lam m m m j / M1.lam m m m (M1.top m m m) ≤ Real.exp (-(Real.log 2) / n) := by
  intro m j hji
  have hx := summable_volume_criterion M1 M2 M3 M4 n hn h k j hji
  have hm : m ≠ 0 := (Nat.mul_pos (by positivity) hn).ne'
  have hx0 : 0 ≤ M1.lam m m m j / M1.lam m m m (M1.top m m m) :=
    div_nonneg (M1.nonneg m m m j) (M1.top_pos m m m).le
  have hE : Real.exp (-(Real.log 2) / n) ^ m = (1 / 2 : ℝ) ^ (2 ^ k) := by
    rw [← Real.exp_nat_mul, show (1 / 2 : ℝ) = Real.exp (-(Real.log 2)) by
      rw [Real.exp_neg, Real.exp_log (by norm_num)]; norm_num, ← Real.exp_nat_mul]
    congr 1
    simp only [m]
    push_cast
    field_simp
  rw [← hE] at hx
  exact (pow_le_pow_iff_left₀ hx0 (Real.exp_pos _).le hm).1 hx

end BoxRecursionSummable

#print axioms BoxRecursionSummable.summable_volume_criterion
#print axioms BoxRecursionSummable.summable_volume_criterion_exp
#print axioms BoxRecursionSummable.nonneg_and_squaring_of_summable_models
