/-
Bell weight from his scaled perception (11-27-2026). Companion to BellCHSH_v1.0_11-27-2026.lean
(same namespace style; `chsh` pattern and the CHSH angles reused from there).

One observer at the hinge (origin). One operator seen at two places at once: the past end
`+u/2` and the future end `-u/2` of the 1 lss leg, `u = (cos a, sin a)`. The shared now is the
point `X = D (cos l, sin l)`. His pair mirror (PIT D6): `F = |XA|^2 / |XB|^2`.
The perceived past/future asymmetry `|F - 1| / (F + 1)` (equivalently `|rA² - rB²| / (rA² + rB²)`)
weights the now. Outcomes: `A = sgn cos(a - l)` (which end looks bigger), `B = - sgn cos(b - l)`
(the mirror image). Locality: `A` uses only `(a, l)`, `B` only `(b, l)`.

Proved: the weight is `(2D / (2D² + 1/2)) |cos(a - l)|` for every `D > 0` (the scale cancels),
`F_AB · F_BA = 1`, and the correlation is exactly `-cos(a - b)`; CHSH `= -2√2`.
-/
import Mathlib

open Real intervalIntegral MeasureTheory

namespace BellScaledPerception

/-- `+1` when `x ≥ 0`, else `-1`. -/
noncomputable def sg (x : ℝ) : ℝ := if 0 ≤ x then 1 else -1

/-- Squared distance from the now point `X = D(cos l, sin l)` to the past end `+u/2`. -/
noncomputable def rA2 (D a l : ℝ) : ℝ := (D * cos l - cos a / 2) ^ 2 + (D * sin l - sin a / 2) ^ 2
/-- Squared distance from the now point to the future end `-u/2`. -/
noncomputable def rB2 (D a l : ℝ) : ℝ := (D * cos l + cos a / 2) ^ 2 + (D * sin l + sin a / 2) ^ 2

/-- His pair mirror ratio `F_AB(X) = |XA|² / |XB|²` and its swap. -/
noncomputable def F (D a l : ℝ) : ℝ := rA2 D a l / rB2 D a l
noncomputable def Fswap (D a l : ℝ) : ℝ := rB2 D a l / rA2 D a l

/-- Perceived past/future asymmetry: the now's weight. -/
noncomputable def w (D a l : ℝ) : ℝ := |rA2 D a l - rB2 D a l| / (rA2 D a l + rB2 D a l)

lemma rA2_eq (D a l : ℝ) : rA2 D a l = D ^ 2 + 1 / 4 - D * cos (a - l) := by
  unfold rA2; rw [cos_sub]; nlinarith [sin_sq_add_cos_sq a, sin_sq_add_cos_sq l]
lemma rB2_eq (D a l : ℝ) : rB2 D a l = D ^ 2 + 1 / 4 + D * cos (a - l) := by
  unfold rB2; rw [cos_sub]; nlinarith [sin_sq_add_cos_sq a, sin_sq_add_cos_sq l]

/-- The product is 1, as in PIT Thm 23.3. -/
theorem F_mul_swap (D a l : ℝ) (hA : rA2 D a l ≠ 0) (hB : rB2 D a l ≠ 0) :
    F D a l * Fswap D a l = 1 := by
  unfold F Fswap; field_simp

/-- In his ratio: `w = |F - 1| / (F + 1)`. -/
theorem w_eq_F (D a l : ℝ) (hB : 0 < rB2 D a l) :
    w D a l = |F D a l - 1| / (F D a l + 1) := by
  unfold w F
  rw [div_sub_one hB.ne', div_add_one hB.ne', abs_div, abs_of_pos hB, div_div_div_cancel_right₀ hB.ne']

/-- The free scale `D` cancels: the weight is the linear projection `|cos(a - l)|` times a constant. -/
theorem w_eq_proj (D a l : ℝ) (hD : 0 < D) :
    w D a l = 2 * D / (2 * D ^ 2 + 1 / 2) * |cos (a - l)| := by
  unfold w; rw [rA2_eq, rB2_eq]
  have h1 : D ^ 2 + 1 / 4 - D * cos (a - l) - (D ^ 2 + 1 / 4 + D * cos (a - l))
      = -(2 * D) * cos (a - l) := by ring
  have h2 : D ^ 2 + 1 / 4 - D * cos (a - l) + (D ^ 2 + 1 / 4 + D * cos (a - l))
      = 2 * D ^ 2 + 1 / 2 := by ring
  rw [h1, h2, abs_mul, abs_neg, abs_of_pos (by positivity : 0 < 2 * D)]; ring

/-- Outcomes. -/
noncomputable def A (a l : ℝ) : ℝ := sg (cos (a - l))
noncomputable def B (b l : ℝ) : ℝ := -sg (cos (b - l))

lemma abs_mul_sg (x : ℝ) : |x| * sg x = x := by
  unfold sg; split_ifs with h
  · rw [abs_of_nonneg h, mul_one]
  · rw [abs_of_neg (not_le.mp h)]; ring

lemma mul_sg_self (x : ℝ) : x * sg x = |x| := by
  unfold sg; split_ifs with h
  · rw [abs_of_nonneg h, mul_one]
  · rw [abs_of_neg (not_le.mp h)]; ring

lemma sg_bound (x : ℝ) : ‖sg x‖ ≤ 1 := by unfold sg; split_ifs <;> simp

lemma sg_meas : Measurable sg := by
  unfold sg; exact Measurable.ite measurableSet_Ici measurable_const measurable_const

/-- `l ↦ cos(a - l) · sg(cos(b - l))` is interval integrable. -/
lemma ii (a b s t : ℝ) : IntervalIntegrable (fun l => cos (a - l) * sg (cos (b - l))) volume s t := by
  refine (intervalIntegrable_const (c := (1 : ℝ))).mono_fun' ?_ ?_
  · exact ((continuous_cos.comp (continuous_const.sub continuous_id)).measurable.mul
      (sg_meas.comp (continuous_cos.comp (continuous_const.sub continuous_id)).measurable)).aestronglyMeasurable
  · refine Filter.Eventually.of_forall fun l => ?_
    show ‖cos (a - l) * sg (cos (b - l))‖ ≤ 1
    rw [norm_mul]
    exact mul_le_one₀ (by simpa using abs_cos_le_one (a - l)) (norm_nonneg _) (sg_bound _)

lemma int_cos_sub (a s t : ℝ) : ∫ l in s..t, cos (a - l) = sin (a - s) - sin (a - t) := by
  rw [intervalIntegral.integral_comp_sub_left (fun x => cos x), integral_cos]

/-- Core integral: `∫₀^{2π} cos(a - l) sg(cos(b - l)) dl = 4 cos(a - b)`. -/
theorem core (a b : ℝ) : ∫ l in (0:ℝ)..2 * π, cos (a - l) * sg (cos (b - l)) = 4 * cos (a - b) := by
  set f := fun l => cos (a - l) * sg (cos (b - l)) with hf
  have hper : Function.Periodic f (2 * π) := by
    intro l; simp only [hf]
    rw [show a - (l + 2 * π) = (a - l) - 2 * π by ring, show b - (l + 2 * π) = (b - l) - 2 * π by ring,
      cos_sub_two_pi, cos_sub_two_pi]
  have hshift := hper.intervalIntegral_add_eq 0 (b - π / 2)
  rw [zero_add] at hshift
  rw [hshift, ← intervalIntegral.integral_add_adjacent_intervals (b := b + π / 2) (ii a b _ _) (ii a b _ _)]
  -- first half: cos(b - l) ≥ 0
  have e1 : ∫ l in (b - π / 2)..(b + π / 2), f l = ∫ l in (b - π / 2)..(b + π / 2), cos (a - l) := by
    apply intervalIntegral.integral_congr
    intro l hl
    rw [Set.uIcc_of_le (by linarith [pi_pos])] at hl
    have : 0 ≤ cos (b - l) := cos_nonneg_of_neg_pi_div_two_le_of_le (by linarith [hl.2]) (by linarith [hl.1])
    simp only [hf, sg, if_pos this, mul_one]
  -- second half: cos(b - l) < 0 except at the end point
  have e2 : ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), f l
      = ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), -cos (a - l) := by
    apply intervalIntegral.integral_congr_ae
    have hne : ∀ᵐ x ∂(volume : Measure ℝ), x ≠ b - π / 2 + 2 * π := by
      simp [ae_iff, measure_singleton]
    filter_upwards [hne] with l hl hmem
    rw [Set.uIoc_of_le (by linarith [pi_pos])] at hmem
    have hlt : l < b - π / 2 + 2 * π := lt_of_le_of_ne hmem.2 hl
    have : cos (b - l) < 0 := by
      rw [← cos_neg, neg_sub]
      exact cos_neg_of_pi_div_two_lt_of_lt (by linarith [hmem.1]) (by linarith)
    simp only [hf, sg, if_neg (not_le.mpr this)]; ring
  rw [e1, e2, intervalIntegral.integral_neg, int_cos_sub, int_cos_sub,
    show a - (b - π / 2) = (a - b) + π / 2 by ring, show a - (b + π / 2) = (a - b) - π / 2 by ring,
    show a - (b - π / 2 + 2 * π) = ((a - b) + π / 2) - 2 * π by ring, sin_sub_two_pi,
    sin_add_pi_div_two, sin_sub_pi_div_two]
  ring

/-- Correlation with the now weighted by his perceived past/future asymmetry. -/
noncomputable def corr (D a b : ℝ) : ℝ :=
  (∫ l in (0:ℝ)..2 * π, w D a l * A a l * B b l) / ∫ l in (0:ℝ)..2 * π, w D a l

/-- **The singlet from scaled perception.** For every scale `D > 0`: `E(a, b) = -cos(a - b)`. -/
theorem corr_eq (D a b : ℝ) (hD : 0 < D) : corr D a b = -cos (a - b) := by
  set k := 2 * D / (2 * D ^ 2 + 1 / 2) with hk
  have hk0 : 0 < k := by positivity
  have num : ∫ l in (0:ℝ)..2 * π, w D a l * A a l * B b l
      = -k * ∫ l in (0:ℝ)..2 * π, cos (a - l) * sg (cos (b - l)) := by
    rw [← intervalIntegral.integral_const_mul]; congr 1; funext l
    rw [w_eq_proj D a l hD, ← hk]; unfold A B
    have := abs_mul_sg (cos (a - l)); linear_combination (-k * sg (cos (b - l))) * this
  have den : ∫ l in (0:ℝ)..2 * π, w D a l = k * ∫ l in (0:ℝ)..2 * π, cos (a - l) * sg (cos (a - l)) := by
    rw [← intervalIntegral.integral_const_mul]; congr 1; funext l
    rw [w_eq_proj D a l hD, ← hk, mul_sg_self]
  unfold corr; rw [num, den, core, core, sub_self, cos_zero]
  field_simp

lemma ii2 (a b s t : ℝ) : IntervalIntegrable (fun l => |cos (a - l)| * sg (cos (b - l))) volume s t := by
  refine (intervalIntegrable_const (c := (1 : ℝ))).mono_fun' ?_ ?_
  · exact ((continuous_abs.comp (continuous_cos.comp (continuous_const.sub continuous_id))).measurable.mul
      (sg_meas.comp (continuous_cos.comp (continuous_const.sub continuous_id)).measurable)).aestronglyMeasurable
  · refine Filter.Eventually.of_forall fun l => ?_
    show ‖|cos (a - l)| * sg (cos (b - l))‖ ≤ 1
    rw [norm_mul, Real.norm_eq_abs, abs_abs]
    exact mul_le_one₀ (abs_cos_le_one _) (norm_nonneg _) (sg_bound _)

/-- `∫₀^{2π} |cos(a - l)| sg(cos(b - l)) dl = 0`: the π-periodic weight against the
π-antiperiodic sign. -/
lemma core_abs (a b : ℝ) : ∫ l in (0:ℝ)..2 * π, |cos (a - l)| * sg (cos (b - l)) = 0 := by
  set f := fun l => |cos (a - l)| * sg (cos (b - l)) with hf
  have hper : Function.Periodic f (2 * π) := by
    intro l; simp only [hf]
    rw [show a - (l + 2 * π) = (a - l) - 2 * π by ring, show b - (l + 2 * π) = (b - l) - 2 * π by ring,
      cos_sub_two_pi, cos_sub_two_pi]
  have hshift := hper.intervalIntegral_add_eq 0 (b - π / 2)
  rw [zero_add] at hshift
  rw [hshift, ← intervalIntegral.integral_add_adjacent_intervals (b := b + π / 2) (ii2 a b _ _) (ii2 a b _ _)]
  have e1 : ∫ l in (b - π / 2)..(b + π / 2), f l = ∫ l in (b - π / 2)..(b + π / 2), |cos (a - l)| := by
    apply intervalIntegral.integral_congr
    intro l hl
    rw [Set.uIcc_of_le (by linarith [pi_pos])] at hl
    have : 0 ≤ cos (b - l) := cos_nonneg_of_neg_pi_div_two_le_of_le (by linarith [hl.2]) (by linarith [hl.1])
    simp only [hf, sg, if_pos this, mul_one]
  have e2 : ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), f l
      = ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), -|cos (a - l)| := by
    apply intervalIntegral.integral_congr_ae
    have hne : ∀ᵐ x ∂(volume : Measure ℝ), x ≠ b - π / 2 + 2 * π := by
      simp [ae_iff, measure_singleton]
    filter_upwards [hne] with l hl hmem
    rw [Set.uIoc_of_le (by linarith [pi_pos])] at hmem
    have hlt : l < b - π / 2 + 2 * π := lt_of_le_of_ne hmem.2 hl
    have : cos (b - l) < 0 := by
      rw [← cos_neg, neg_sub]
      exact cos_neg_of_pi_div_two_lt_of_lt (by linarith [hmem.1]) (by linarith)
    simp only [hf, sg, if_neg (not_le.mpr this)]; ring
  have e3 : ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), |cos (a - l)|
      = ∫ l in (b - π / 2)..(b + π / 2), |cos (a - l)| := by
    have := intervalIntegral.integral_comp_add_right (fun l => |cos (a - l)|) (a := b - π / 2)
      (b := b + π / 2) π
    rw [show b - π / 2 + π = b + π / 2 by ring, show b + π / 2 + π = b - π / 2 + 2 * π by ring] at this
    have hfun : (fun l => |cos (a - (l + π))|) = fun l => |cos (a - l)| := by
      funext l; rw [show a - (l + π) = (a - l) - π by ring, cos_sub_pi, abs_neg]
    calc ∫ l in (b + π / 2)..(b - π / 2 + 2 * π), |cos (a - l)|
        = ∫ l in (b - π / 2)..(b + π / 2), |cos (a - (l + π))| := this.symm
      _ = ∫ l in (b - π / 2)..(b + π / 2), |cos (a - l)| := by rw [hfun]
  rw [e1, e2, intervalIntegral.integral_neg, e3]; ring

/-- No signalling: B's marginal does not depend on A's setting (it is 0 for every `a`, `b`). -/
theorem marginalB (D a b : ℝ) (hD : 0 < D) : ∫ l in (0:ℝ)..2 * π, w D a l * B b l = 0 := by
  have : (fun l => w D a l * B b l)
      = fun l => -(2 * D / (2 * D ^ 2 + 1 / 2)) * (|cos (a - l)| * sg (cos (b - l))) := by
    funext l; rw [w_eq_proj D a l hD]; unfold B; ring
  rw [this, intervalIntegral.integral_const_mul, core_abs, mul_zero]

/-- A's marginal is 0 as well. -/
theorem marginalA (D a : ℝ) (hD : 0 < D) : ∫ l in (0:ℝ)..2 * π, w D a l * A a l = 0 := by
  have : (fun l => w D a l * A a l) = fun l => (2 * D / (2 * D ^ 2 + 1 / 2)) * cos (a - l) := by
    funext l; rw [w_eq_proj D a l hD]; unfold A; rw [mul_assoc, abs_mul_sg]
  rw [this, intervalIntegral.integral_const_mul, int_cos_sub,
    show a - 2 * π = a - 0 - 2 * π by ring, sin_sub_two_pi, sub_self, mul_zero]

/-- CHSH at `a = 0, a' = π/2, b = π/4, b' = -π/4`: `-2√2`, for every scale `D > 0`. -/
theorem chsh_eq (D : ℝ) (hD : 0 < D) :
    corr D 0 (π / 4) + corr D 0 (-(π / 4)) + corr D (π / 2) (π / 4) - corr D (π / 2) (-(π / 4))
      = -(2 * √2) := by
  simp only [corr_eq D _ _ hD]
  rw [show (0 : ℝ) - π / 4 = -(π / 4) by ring, show (0 : ℝ) - -(π / 4) = π / 4 by ring,
    show π / 2 - π / 4 = π / 4 by ring, show π / 2 - -(π / 4) = π - π / 4 by ring,
    cos_neg, cos_pi_sub, cos_pi_div_four]
  ring

/-! ## His facings (11-27-2026): "f/p is -1. p/f is 1"
Station A reads its leg in the order past/future: `rB² - rA²` (> 0 when the past end looks bigger).
Station B reads in the order future/past: `rA² - rB²`, the same quantity with the facing reversed.
No minus sign is put in by hand: B's sign comes from reading in the f/p order. -/

/-- A's reading in the p/f order gives A's outcome. -/
theorem A_from_pf (D a l : ℝ) (hD : 0 < D) : sg (rB2 D a l - rA2 D a l) = A a l := by
  rw [rA2_eq, rB2_eq, show D ^ 2 + 1 / 4 + D * cos (a - l) - (D ^ 2 + 1 / 4 - D * cos (a - l))
      = (2 * D) * cos (a - l) by ring]
  unfold A sg
  by_cases h : 0 ≤ cos (a - l)
  · rw [if_pos h, if_pos (by positivity)]
  · rw [if_neg h, if_neg (by nlinarith)]

/-- B's reading in the f/p order gives B's outcome (off the measure-zero set `cos(b - l) = 0`). -/
theorem B_from_fp (D b l : ℝ) (hD : 0 < D) (h0 : cos (b - l) ≠ 0) :
    sg (rA2 D b l - rB2 D b l) = B b l := by
  rw [rA2_eq, rB2_eq, show D ^ 2 + 1 / 4 - D * cos (b - l) - (D ^ 2 + 1 / 4 + D * cos (b - l))
      = -(2 * D) * cos (b - l) by ring]
  unfold B sg
  rcases lt_or_gt_of_ne h0 with h | h
  · rw [if_neg (not_le.mpr h), if_pos (by nlinarith)]; norm_num
  · rw [if_pos h.le, if_neg (by nlinarith)]

/-- The two orders are the same reading with opposite facings. -/
theorem fp_eq_neg_pf (D a l : ℝ) : rA2 D a l - rB2 D a l = -(rB2 D a l - rA2 D a l) := by ring

end BellScaledPerception

#print axioms BellScaledPerception.w_eq_proj
#print axioms BellScaledPerception.w_eq_F
#print axioms BellScaledPerception.F_mul_swap
#print axioms BellScaledPerception.core
#print axioms BellScaledPerception.corr_eq
#print axioms BellScaledPerception.marginalB
#print axioms BellScaledPerception.marginalA
#print axioms BellScaledPerception.chsh_eq
#print axioms BellScaledPerception.A_from_pf
#print axioms BellScaledPerception.B_from_fp
