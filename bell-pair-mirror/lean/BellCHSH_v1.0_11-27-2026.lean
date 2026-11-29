/-
Bell / CHSH with every assumption named, and the room it leaves (11-27-2026).

Part 1. `bell_chsh`: a hidden-variable model that is (P) a probability model, (D) deterministic
        with outcomes in {-1, 1}, (Me) measurable, (LA, LB) local, and (MI) measurement independent
        has |CHSH| <= 2.
Part 2. `settingModel`: drop (MI) only. A deterministic, local model whose distribution of the
        hidden variable depends on the two settings reproduces ANY correlation table with
        |c| <= 1; in particular the singlet -cos(a - b) at every pair of angles, and CHSH = -2 sqrt 2.
        `singletModel_not_MI`: by Part 1 this model cannot be measurement independent.
Part 3. Quantum side: the singlet with spin observables at angles gives -cos(a - b);
        the Tsirelson bound for any CHSH tuple is Mathlib's `tsirelson_inequality` (reused, not reproved).
-/
import Mathlib

open MeasureTheory Real

namespace BellObserverOperator

/-! ## Part 1: the model and its assumptions, each a separate hypothesis -/

/-- A two-setting hidden-variable model. Nothing is assumed inside the structure:
`ρ a b` is the distribution of the hidden variable when the settings are `(a, b)`;
the outcomes `A a b l`, `B a b l` are a priori allowed to depend on both settings. -/
structure HVModel (α β Λ : Type*) [MeasurableSpace Λ] where
  ρ : α → β → Measure Λ
  A : α → β → Λ → ℝ
  B : α → β → Λ → ℝ

variable {α β Λ : Type*} [MeasurableSpace Λ]

/-- Correlation `E(a,b) = ∫ A B dρ_{a,b}`. -/
noncomputable def corr (M : HVModel α β Λ) (a : α) (b : β) : ℝ :=
  ∫ l, M.A a b l * M.B a b l ∂(M.ρ a b)

/-- The CHSH combination `E(a,b) + E(a,b') + E(a',b) - E(a',b')`. -/
noncomputable def chsh (M : HVModel α β Λ) (a a' : α) (b b' : β) : ℝ :=
  corr M a b + corr M a b' + corr M a' b - corr M a' b'

/-- (P) every `ρ a b` is a probability measure. -/
def IsProb (M : HVModel α β Λ) : Prop := ∀ a b, IsProbabilityMeasure (M.ρ a b)
/-- (D) deterministic outcomes in `{-1, 1}`. -/
def PlusMinusOne (M : HVModel α β Λ) : Prop :=
  ∀ a b l, (M.A a b l = 1 ∨ M.A a b l = -1) ∧ (M.B a b l = 1 ∨ M.B a b l = -1)
/-- (Me) outcomes are measurable in the hidden variable. -/
def MeasOutcomes (M : HVModel α β Λ) : Prop := ∀ a b, Measurable (M.A a b) ∧ Measurable (M.B a b)
/-- (LA) locality on side A: `A` does not depend on `b`. -/
def LocalA (M : HVModel α β Λ) : Prop := ∀ a b b' l, M.A a b l = M.A a b' l
/-- (LB) locality on side B: `B` does not depend on `a`. -/
def LocalB (M : HVModel α β Λ) : Prop := ∀ a a' b l, M.B a b l = M.B a' b l
/-- (MI) measurement independence: the distribution of the hidden variable does not depend
on the settings. -/
def MeasIndep (M : HVModel α β Λ) : Prop := ∀ a b a' b', M.ρ a b = M.ρ a' b'

lemma pm_mul_le {x y : ℝ} (hx : x = 1 ∨ x = -1) (hy : y = 1 ∨ y = -1) : ‖x * y‖ ≤ 1 := by
  rcases hx with h | h <;> rcases hy with h' | h' <;> subst h h' <;> norm_num

/-- **Bell-CHSH.** Under (P), (D), (Me), (LA), (LB), (MI): `|CHSH| ≤ 2`. -/
theorem bell_chsh (M : HVModel α β Λ) (hP : IsProb M) (hD : PlusMinusOne M)
    (hMe : MeasOutcomes M) (hLA : LocalA M) (hLB : LocalB M) (hMI : MeasIndep M)
    (a a' : α) (b b' : β) : |chsh M a a' b b'| ≤ 2 := by
  set μ := M.ρ a b with hμ
  have : IsProbabilityMeasure μ := hP a b
  -- with (MI), (LA), (LB) everything is an integral against one measure of
  -- `A x := M.A x b` and `B y := M.B a y`
  have e0 : corr M a b = ∫ l, M.A a b l * M.B a b l ∂μ := rfl
  have e1 : corr M a b' = ∫ l, M.A a b l * M.B a b' l ∂μ := by
    unfold corr; rw [hMI a b' a b]; congr 1; funext l; rw [hLA a b' b l]
  have e2 : corr M a' b = ∫ l, M.A a' b l * M.B a b l ∂μ := by
    unfold corr; rw [hMI a' b a b]; congr 1; funext l; rw [hLB a' a b l]
  have e3 : corr M a' b' = ∫ l, M.A a' b l * M.B a b' l ∂μ := by
    unfold corr; rw [hMI a' b' a b]; congr 1; funext l; rw [hLA a' b' b l, hLB a' a b' l]
  have pmA : ∀ x l, M.A x b l = 1 ∨ M.A x b l = -1 := fun x l => (hD x b l).1
  have pmB : ∀ y l, M.B a y l = 1 ∨ M.B a y l = -1 := fun y l => (hD a y l).2
  have hint : ∀ x y, Integrable (fun l => M.A x b l * M.B a y l) μ := fun x y =>
    Integrable.of_bound (((hMe x b).1.mul (hMe a y).2).aestronglyMeasurable) 1
      (Filter.Eventually.of_forall fun l => pm_mul_le (pmA x l) (pmB y l))
  have hS : chsh M a a' b b' = ∫ l, (M.A a b l * M.B a b l + M.A a b l * M.B a b' l
      + M.A a' b l * M.B a b l - M.A a' b l * M.B a b' l) ∂μ := by
    unfold chsh
    rw [e0, e1, e2, e3, integral_sub, integral_add, integral_add]
    all_goals first
      | exact hint _ _
      | exact (hint _ _).add (hint _ _)
      | exact ((hint _ _).add (hint _ _)).add (hint _ _)
  rw [hS]
  have hb : ∀ l, ‖M.A a b l * M.B a b l + M.A a b l * M.B a b' l
      + M.A a' b l * M.B a b l - M.A a' b l * M.B a b' l‖ ≤ 2 := by
    intro l
    rcases pmA a l with h1 | h1 <;> rcases pmA a' l with h2 | h2 <;>
      rcases pmB b l with h3 | h3 <;> rcases pmB b' l with h4 | h4 <;>
      rw [h1, h2, h3, h4] <;> norm_num
  have := norm_integral_le_of_norm_le_const (μ := μ) (Filter.Eventually.of_forall hb)
  simpa [Real.norm_eq_abs] using this

/-! ## Part 2: drop measurement independence only -/

/-- `+1` for `true`, `-1` for `false`. -/
def sgn (x : Bool) : ℝ := if x then 1 else -1

/-- Weights `(1 + s t c)/4` on the four outcome pairs `(s, t)`. -/
noncomputable def wt (c : ℝ) (l : Bool × Bool) : ℝ := (1 + sgn l.1 * sgn l.2 * c) / 4

lemma wt_nonneg {c : ℝ} (hc : |c| ≤ 1) (l : Bool × Bool) : 0 ≤ wt c l := by
  obtain ⟨h1, h2⟩ := abs_le.mp hc
  rcases l with ⟨s, t⟩
  cases s <;> cases t <;> simp [wt, sgn] <;> linarith

lemma wt_sum (c : ℝ) : ∑ l, wt c l = 1 := by
  simp [Fintype.sum_prod_type, wt, sgn]; ring

/-- The setting-dependent distribution of the hidden variable. -/
noncomputable def pmf (c : ℝ) (hc : |c| ≤ 1) : PMF (Bool × Bool) :=
  PMF.ofFintype (fun l => ENNReal.ofReal (wt c l)) (by
    rw [← ENNReal.ofReal_sum_of_nonneg (fun l _ => wt_nonneg hc l), wt_sum, ENNReal.ofReal_one])

/-- The model: hidden variable `l = (s, t)`; outcomes `A = sgn s`, `B = sgn t` ignore both
settings (local, deterministic); the settings act only on the distribution of `l`. -/
noncomputable def settingModel (c : α → β → ℝ) (hc : ∀ a b, |c a b| ≤ 1) :
    HVModel α β (Bool × Bool) where
  ρ a b := (pmf (c a b) (hc a b)).toMeasure
  A _ _ l := sgn l.1
  B _ _ l := sgn l.2

variable (c : α → β → ℝ) (hc : ∀ a b, |c a b| ≤ 1)

theorem settingModel_prob : IsProb (settingModel c hc) := fun _ _ => by
  unfold settingModel; infer_instance
theorem settingModel_pm : PlusMinusOne (settingModel c hc) := fun _ _ l => by
  simp only [settingModel, sgn]; constructor <;> split_ifs <;> simp
theorem settingModel_meas : MeasOutcomes (settingModel c hc) := fun _ _ =>
  ⟨measurable_of_finite _, measurable_of_finite _⟩
theorem settingModel_localA : LocalA (settingModel c hc) := fun _ _ _ _ => rfl
theorem settingModel_localB : LocalB (settingModel c hc) := fun _ _ _ _ => rfl

/-- The model reproduces the prescribed correlation table exactly. -/
theorem settingModel_corr (a : α) (b : β) : corr (settingModel c hc) a b = c a b := by
  unfold corr settingModel
  rw [PMF.integral_eq_sum]
  simp only [pmf, PMF.ofFintype_apply, ENNReal.toReal_ofReal (wt_nonneg (hc a b) _), smul_eq_mul]
  simp [Fintype.sum_prod_type, wt, sgn]; ring

/-- The singlet table `c(a, b) = -cos(a - b)` on angles. -/
lemma singlet_bound (a b : ℝ) : |-cos (a - b)| ≤ 1 := by
  rw [abs_neg]; exact abs_cos_le_one _

noncomputable def singletModel : HVModel ℝ ℝ (Bool × Bool) :=
  settingModel (fun a b => -cos (a - b)) singlet_bound

theorem singletModel_corr (a b : ℝ) : corr singletModel a b = -cos (a - b) :=
  settingModel_corr _ _ a b

/-- CHSH value of the setting-dependent local deterministic model at
`a = 0, a' = π/2, b = π/4, b' = -π/4`. -/
theorem singletModel_chsh : chsh singletModel 0 (π / 2) (π / 4) (-(π / 4)) = -(2 * √2) := by
  unfold chsh
  simp only [singletModel_corr]
  have h1 : (0 : ℝ) - π / 4 = -(π / 4) := by ring
  have h2 : (0 : ℝ) - -(π / 4) = π / 4 := by ring
  have h3 : π / 2 - π / 4 = π / 4 := by ring
  have h4 : π / 2 - -(π / 4) = π - π / 4 := by ring
  rw [h1, h2, h3, h4, cos_neg, cos_pi_sub, cos_pi_div_four]
  ring

theorem singletModel_abs_chsh : |chsh singletModel 0 (π / 2) (π / 4) (-(π / 4))| = 2 * √2 := by
  rw [singletModel_chsh, abs_neg, abs_of_pos (by positivity)]

/-- The room Bell leaves, used: the model satisfies (P), (D), (Me), (LA), (LB) and still
reaches `2√2`, so by `bell_chsh` it cannot satisfy (MI). -/
theorem singletModel_not_MI : ¬ MeasIndep singletModel := by
  intro hMI
  have h := bell_chsh singletModel (settingModel_prob _ _) (settingModel_pm _ _)
    (settingModel_meas _ _) (settingModel_localA _ _) (settingModel_localB _ _) hMI
    0 (π / 2) (π / 4) (-(π / 4))
  rw [singletModel_abs_chsh] at h
  have : (1 : ℝ) < √2 := by
    rw [show (1 : ℝ) = √1 by simp]; exact Real.sqrt_lt_sqrt (by norm_num) (by norm_num)
  linarith

/-! ## Part 3: quantum side -/

/-- Spin observable at angle `θ` in the x-z plane: `cos θ σ_z + sin θ σ_x`. -/
noncomputable def σ (θ : ℝ) : Fin 2 → Fin 2 → ℝ := ![![cos θ, sin θ], ![sin θ, -cos θ]]

/-- The singlet `(|01> - |10>)/√2`. -/
noncomputable def ψ : Fin 2 → Fin 2 → ℝ := ![![0, (√2)⁻¹], ![-(√2)⁻¹, 0]]

/-- `<ψ| σ(θa) ⊗ σ(θb) |ψ>`. -/
noncomputable def qcorr (θa θb : ℝ) : ℝ :=
  ∑ i, ∑ j, ∑ k, ∑ l, ψ i j * σ θa i k * σ θb j l * ψ k l

/-- `σ(θ)^2 = 1`: each `σ(θ)` is a ±1-valued observable. -/
theorem σ_sq (θ : ℝ) (i k : Fin 2) : ∑ j, σ θ i j * σ θ j k = if i = k then 1 else 0 := by
  fin_cases i <;> fin_cases k <;> simp [σ, Fin.sum_univ_two] <;> nlinarith [sin_sq_add_cos_sq θ]

/-- **Singlet correlation.** -/
theorem qcorr_eq (θa θb : ℝ) : qcorr θa θb = -cos (θa - θb) := by
  have hs : (√2)⁻¹ * (√2)⁻¹ = (1 / 2 : ℝ) := by
    rw [← mul_inv, Real.mul_self_sqrt (by norm_num)]; norm_num
  simp [qcorr, σ, ψ, Fin.sum_univ_two, cos_sub]
  linear_combination (-2 * cos θa * cos θb - 2 * sin θa * sin θb) * hs

/-- The setting-dependent local model and quantum mechanics give the same correlation at
every pair of angles. -/
theorem singletModel_eq_quantum (a b : ℝ) : corr singletModel a b = qcorr a b := by
  rw [singletModel_corr, qcorr_eq]

/-- Quantum CHSH at the same angles: `-2√2`. -/
theorem quantum_chsh :
    qcorr 0 (π / 4) + qcorr 0 (-(π / 4)) + qcorr (π / 2) (π / 4) - qcorr (π / 2) (-(π / 4))
      = -(2 * √2) := by
  simp only [← singletModel_eq_quantum]; exact singletModel_chsh

/-- Tsirelson's bound: reused from Mathlib (`Mathlib/Algebra/Star/CHSH.lean`), stated here
for any CHSH tuple in an ordered *-algebra over ℝ. -/
theorem tsirelson {R : Type*} [Ring R] [PartialOrder R] [StarRing R] [StarOrderedRing R]
    [Algebra ℝ R] [IsOrderedModule ℝ R] [StarModule ℝ R]
    (A₀ A₁ B₀ B₁ : R) (T : IsCHSHTuple A₀ A₁ B₀ B₁) :
    A₀ * B₀ + A₀ * B₁ + A₁ * B₀ - A₁ * B₁ ≤ √2 ^ 3 • (1 : R) :=
  tsirelson_inequality A₀ A₁ B₀ B₁ T

end BellObserverOperator

#print axioms BellObserverOperator.bell_chsh
#print axioms BellObserverOperator.settingModel_corr
#print axioms BellObserverOperator.singletModel_chsh
#print axioms BellObserverOperator.singletModel_not_MI
#print axioms BellObserverOperator.qcorr_eq
#print axioms BellObserverOperator.quantum_chsh
#print axioms BellObserverOperator.tsirelson
