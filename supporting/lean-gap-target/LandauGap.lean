import Mathlib
import GapTarget

/-!
# Landau's sign step in exponential-Dirichlet form, lifted into the gap project (11-20-2026)

Ported from the Alpoge RH archive,
`Development/AbelianVarietyTheory/Proofs/AdelicLatticeProofs/LandauSummableOfExpDirichletSeriesEntire.lean`
(namespace `GlobalTheory` there, `YangMills.LandauGap` here). The archive's core power-series
argument is kept line for line; it is generalized from "entire, evaluate at s = 0" to
"holomorphic on a closed disc around 2, evaluate anywhere inside the disc on the real axis".
-/

noncomputable section
open MeasureTheory Set Filter Topology Complex

namespace YangMills.LandauGap

private theorem hasSum_prod_fin_pow {ι : Type} (z : ι → ℂ) (g : ℂ)
    (hz : Summable fun i => ‖z i‖) (h : HasSum z g) (n : ℕ) :
    HasSum (fun f : Fin n → ι => ∏ k, z (f k)) (g ^ n) ∧
      Summable fun f : Fin n → ι => ‖∏ k, z (f k)‖ := by
  induction n with
  | zero =>
    refine ⟨?_, (hasSum_fintype _).summable⟩
    simpa using hasSum_fintype (fun f : Fin 0 → ι => ∏ k, z (f k))
  | succ n ih =>
    obtain ⟨ih₁, ih₂⟩ := ih
    let e : (ι × (Fin n → ι)) ≃ (Fin (n + 1) → ι) := Fin.consEquiv (fun _ : Fin (n + 1) => ι)
    have key : ∀ x : ι × (Fin n → ι), (∏ k, z (e x k)) = z x.1 * ∏ k, z (x.2 k) := by
      intro x
      change ∏ k, z ((Fin.cons x.1 x.2 : Fin (n + 1) → ι) k) = _
      rw [Fin.prod_univ_succ]
      simp only [Fin.cons_zero, Fin.cons_succ]
    have hfun : (fun f : Fin (n + 1) → ι => ∏ k, z (f k)) ∘ e =
        fun x : ι × (Fin n → ι) => z x.1 * ∏ k, z (x.2 k) := funext key
    have hnorm : (fun f : Fin (n + 1) → ι => ‖∏ k, z (f k)‖) ∘ e =
        fun x : ι × (Fin n → ι) => ‖z x.1‖ * ‖∏ k, z (x.2 k)‖ := by
      funext x
      rw [← norm_mul, ← key x]
      rfl
    refine ⟨?_, ?_⟩
    · have H : HasSum (fun x : ι × (Fin n → ι) => z x.1 * ∏ k, z (x.2 k)) (g * g ^ n) :=
        HasSum.mul (f := z) (g := fun f : Fin n → ι => ∏ k, z (f k)) h ih₁
          (summable_mul_of_summable_norm (f := z) (g := fun f : Fin n → ι => ∏ k, z (f k)) hz ih₂)
      rw [← hfun] at H
      rw [pow_succ']
      exact (Equiv.hasSum_iff e).mp H
    · have H : Summable (fun x : ι × (Fin n → ι) => ‖z x.1‖ * ‖∏ k, z (x.2 k)‖) :=
        Summable.mul_of_nonneg (f := fun i => ‖z i‖) (g := fun f : Fin n → ι => ‖∏ k, z (f k)‖)
          hz ih₂ (fun i => norm_nonneg (z i)) (fun f => norm_nonneg _)
      rw [← hnorm] at H
      exact (Equiv.summable_iff e).mp H


theorem hasSum_tuple_prod_exp {ι : Type} (z : ι → ℂ) (g : ℂ) (h : HasSum z g) :
    HasSum (fun p : (Σ n : ℕ, Fin n → ι) => (∏ k, z (p.2 k)) / (p.1.factorial : ℂ))
      (Complex.exp g) := by
  have hz : Summable fun i => ‖z i‖ := summable_norm_iff.mpr h.summable
  have hz' : HasSum (fun i => ((‖z i‖ : ℝ) : ℂ)) ((∑' i, ‖z i‖ : ℝ) : ℂ) :=
    Complex.hasSum_ofReal.mpr hz.hasSum
  have hzn : Summable fun i => ‖((‖z i‖ : ℝ) : ℂ)‖ := by
    simpa using hz
  have fibr : ∀ n, HasSum (fun f : Fin n → ι => ‖∏ k, z (f k)‖) ((∑' i, ‖z i‖) ^ n) := by
    intro n
    have h1 := (hasSum_prod_fin_pow _ _ hzn hz' n).1
    have h2 : (fun f : Fin n → ι => ∏ k, ((‖z (f k)‖ : ℝ) : ℂ)) =
        fun f => ((‖∏ k, z (f k)‖ : ℝ) : ℂ) := by
      funext f
      rw [norm_prod, Complex.ofReal_prod]
    rw [h2, ← Complex.ofReal_pow] at h1
    exact Complex.hasSum_ofReal.mp h1
  have hsum : Summable fun p : (Σ n : ℕ, Fin n → ι) =>
      (∏ k, z (p.2 k)) / (p.1.factorial : ℂ) := by
    apply Summable.of_norm
    rw [summable_sigma_of_nonneg (fun _ => norm_nonneg _)]
    refine ⟨fun n => ?_, ?_⟩
    · simp only [norm_div, Complex.norm_natCast]
      exact (fibr n).summable.div_const _
    · simp only [norm_div, Complex.norm_natCast]
      have hn : ∀ n : ℕ, ∑' f : Fin n → ι, ‖∏ k, z (f k)‖ / (n.factorial : ℝ) =
          (∑' i, ‖z i‖) ^ n / n.factorial := fun n => ((fibr n).div_const _).tsum_eq
      simp only [hn]
      exact Real.summable_pow_div_factorial _
  have hexp : HasSum (fun n : ℕ => g ^ n / (n.factorial : ℂ)) (Complex.exp g) := by
    rw [Complex.exp_eq_exp_ℂ]
    exact NormedSpace.expSeries_div_hasSum_exp g
  exact HasSum.sigma_of_hasSum hexp
    (fun n => ((hasSum_prod_fin_pow z g hz h n).1.div_const (n.factorial : ℂ))) hsum

/-- **Landau, local form** (core of archive `landau_exp_summable`, lines 112–282).
A nonnegative exponential-Dirichlet series `Σ b_p e^{-L_p s}` (`b, L ≥ 0`) that equals `F` on
`Re s > 1`, where `F` is holomorphic on the closed disc of radius `R` about `2`, converges at
every real point `2 - t` with `0 ≤ t < R`. Positivity forces the power series of `F` at `2`
to be the rearranged Dirichlet series, so convergence reaches as far as holomorphy does. -/
theorem landau_local {ι : Type} (b L : ι → ℝ) (hb : ∀ p, 0 ≤ b p) (hL : ∀ p, 0 ≤ L p)
    (F : ℂ → ℂ) (R : NNReal) (hR : 0 < R) (hF : DifferentiableOn ℂ F (Metric.closedBall 2 R))
    (hA : ∀ s : ℂ, 1 < s.re →
      HasSum (fun p => (b p : ℂ) * Complex.exp (-(L p : ℂ) * s)) (F s))
    (t : ℝ) (ht : 0 ≤ t) (htR : t < R) :
    Summable fun p => b p * Real.exp (-(L p * (2 - t))) := by
  have hB : ∀ σ : ℝ, 1 < σ → Summable fun p => b p * Real.exp (-(L p * σ)) := by
    intro σ hσ
    have H := (hA σ (by simpa using hσ)).summable
    have heq : (fun p => (b p : ℂ) * Complex.exp (-(L p : ℂ) * (σ : ℂ))) =
        fun p => ((b p * Real.exp (-(L p * σ)) : ℝ) : ℂ) := by
      funext p
      rw [Complex.ofReal_mul, Complex.ofReal_exp]
      push_cast
      ring_nf
    rw [heq] at H
    exact Complex.summable_ofReal.mp H
  have hexpR : ∀ x : ℝ, HasSum (fun n : ℕ => x ^ n / (n.factorial : ℝ)) (Real.exp x) := by
    intro x
    rw [Real.exp_eq_exp_ℝ]
    exact NormedSpace.expSeries_div_hasSum_exp x
  have hexpC : ∀ x : ℂ, HasSum (fun n : ℕ => x ^ n / (n.factorial : ℂ)) (Complex.exp x) := by
    intro x
    rw [Complex.exp_eq_exp_ℂ]
    exact NormedSpace.expSeries_div_hasSum_exp x

  let T : ℝ → ι × ℕ → ℝ := fun t q =>
    b q.1 * Real.exp (-(2 * L q.1)) * ((L q.1 * t) ^ q.2 / (q.2.factorial : ℝ))
  have hT : ∀ t, 0 ≤ t → ∀ q, 0 ≤ T t q := by
    intro t ht q
    have := hL q.1
    exact mul_nonneg (mul_nonneg (hb _) (Real.exp_pos _).le) (by positivity)
  have hfib : ∀ t p, HasSum (fun n => T t (p, n)) (b p * Real.exp (-(L p * (2 - t)))) := by
    intro t p
    have H := (hexpR (L p * t)).mul_left (b p * Real.exp (-(2 * L p)))
    rw [show -(L p * (2 - t)) = -(2 * L p) + L p * t by ring, Real.exp_add, ← mul_assoc]
    exact H
  have hK : ∀ t, 0 ≤ t → ∀ n, Summable fun p => T t (p, n) := by
    intro t ht n
    refine Summable.of_nonneg_of_le (fun p => hT t ht (p, n)) (fun p => ?_)
      ((hB (7 / 4) (by norm_num)).mul_left ((4 * t) ^ n))
    have hLp := hL p
    have h1 : (L p * t) ^ n / (n.factorial : ℝ) = (4 * t) ^ n * ((L p / 4) ^ n / n.factorial) := by
      rw [show L p * t = (4 * t) * (L p / 4) by ring, mul_pow, mul_div_assoc]
    have h2 : (L p / 4) ^ n / (n.factorial : ℝ) ≤ Real.exp (L p / 4) :=
      Real.pow_div_factorial_le_exp _ (by positivity) n
    have h3 : b p * Real.exp (-(2 * L p)) * ((4 * t) ^ n * Real.exp (L p / 4)) =
        (4 * t) ^ n * (b p * Real.exp (-(L p * (7 / 4)))) := by
      rw [show -(L p * (7 / 4)) = -(2 * L p) + L p / 4 by ring, Real.exp_add]
      ring
    change b p * Real.exp (-(2 * L p)) * ((L p * t) ^ n / (n.factorial : ℝ)) ≤ _
    rw [h1, ← h3]
    exact mul_le_mul_of_nonneg_left
      (mul_le_mul_of_nonneg_left h2 (pow_nonneg (by linarith) n))
      (mul_nonneg (hb p) (Real.exp_pos _).le)
  have hK2 : ∀ t, 0 ≤ t → t < 1 → Summable (T t) := by
    intro t ht ht1
    rw [summable_prod_of_nonneg (fun q => hT t ht q)]
    refine ⟨fun p => (hfib t p).summable, ?_⟩
    simp only [fun p => (hfib t p).tsum_eq]
    exact hB (2 - t) (by linarith)
  have hK2' : ∀ t, 0 ≤ t → t < 1 →
      Summable fun n => ∑' p, T t (p, n) := by
    intro t ht ht1
    have hs : Summable fun q : ℕ × ι => T t q.swap :=
      (hK2 t ht ht1).prod_symm
    exact ((summable_prod_of_nonneg (fun q => hT t ht q.swap)).mp hs).2

  let r : ℕ → ℝ := fun n => ∑' p, T 1 (p, n)
  let c : ℕ → ℂ := fun n => (-1) ^ n * (r n : ℂ)
  have hr : ∀ n, 0 ≤ r n := fun n => tsum_nonneg fun p => hT 1 zero_le_one (p, n)
  have hrad : 1 ≤ (FormalMultilinearSeries.ofScalars ℂ c).radius := by
    refine ENNReal.le_of_forall_nnreal_lt fun ρ hρ => ?_
    have hρ1 : (ρ : ℝ) < 1 := by exact_mod_cast hρ
    have hρ0 : (0 : ℝ) ≤ ρ := ρ.2
    refine FormalMultilinearSeries.le_radius_of_bound _
      (∑' m, ∑' p, T ρ (p, m)) fun n => ?_
    rw [FormalMultilinearSeries.ofScalars_norm_eq_mul,
      ContinuousMultilinearMap.norm_mkPiAlgebraFin, mul_one]
    have hcn : ‖c n‖ = r n := by
      simp only [c, norm_mul, norm_pow, norm_neg, norm_one, one_pow, one_mul,
        Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (hr n)]
    have hrn : r n * (ρ : ℝ) ^ n = ∑' p, T ρ (p, n) := by
      simp only [r, ← tsum_mul_right]
      congr 1
      funext p
      simp only [T]
      rw [mul_pow, mul_pow, one_pow]
      ring
    rw [hcn, hrn]
    exact (hK2' ρ hρ0 hρ1).le_tsum n fun m _ => tsum_nonneg fun p => hT ρ hρ0 (p, m)
  have hps : HasFPowerSeriesOnBall F (FormalMultilinearSeries.ofScalars ℂ c) 2 1 := by
    refine ⟨hrad, one_pos, fun {y} hy => ?_⟩
    have hy1 : ‖y‖ < 1 := by
      simpa [EMetric.mem_ball, edist_zero_right, ← ofReal_norm, ENNReal.ofReal_lt_one] using hy
    simp only [FormalMultilinearSeries.ofScalars_apply_eq, smul_eq_mul]
    let E : ι × ℕ → ℂ := fun q =>
      ((b q.1 * Real.exp (-(2 * L q.1)) : ℝ) : ℂ) * ((-(L q.1 : ℂ) * y) ^ q.2 / (q.2.factorial : ℂ))
    have hEn : ∀ q, ‖E q‖ = T ‖y‖ q := by
      intro q
      simp only [E, T, norm_mul, norm_div, norm_pow, norm_neg, Complex.norm_real,
        Complex.norm_natCast, Real.norm_eq_abs]
      rw [abs_of_nonneg (hb q.1), Real.abs_exp, abs_of_nonneg (hL q.1)]
    have hEs : Summable E := by
      refine Summable.of_norm ?_
      simp only [hEn]
      exact hK2 ‖y‖ (norm_nonneg _) hy1
    have hfibE : ∀ p, HasSum (fun n => E (p, n))
        ((b p : ℂ) * Complex.exp (-(L p : ℂ) * (2 + y))) := by
      intro p
      have H := (hexpC (-(L p : ℂ) * y)).mul_left ((b p * Real.exp (-(2 * L p)) : ℝ) : ℂ)
      have heq : ((b p * Real.exp (-(2 * L p)) : ℝ) : ℂ) * Complex.exp (-(L p : ℂ) * y) =
          (b p : ℂ) * Complex.exp (-(L p : ℂ) * (2 + y)) := by
        rw [Complex.ofReal_mul, Complex.ofReal_exp, mul_assoc, ← Complex.exp_add]
        push_cast
        ring_nf
      rw [heq] at H
      exact H
    have hre : 1 < (2 + y).re := by
      have := Complex.abs_re_le_norm y
      rw [Complex.add_re]
      norm_num
      linarith [abs_le.mp this]
    have hEsum : ∑' q, E q = F (2 + y) :=
      (hEs.hasSum.prod_fiberwise hfibE).unique (hA _ hre)
    have hsw : HasSum (fun q : ℕ × ι => E q.swap) (F (2 + y)) := by
      have ht : ∑' q : ℕ × ι, E q.swap = ∑' q, E q := by
        rw [← (Equiv.prodComm ι ℕ).tsum_eq]
        simp
      rw [← hEsum, ← ht]
      exact hEs.prod_symm.hasSum
    refine HasSum.prod_fiberwise (g := fun n => c n * y ^ n) hsw fun n => ?_
    have H := (hsw.summable.prod_factor n).hasSum
    have hterm : ∀ p, E (p, n) = ((T 1 (p, n) : ℝ) : ℂ) * ((-1) ^ n * y ^ n) := by
      intro p
      simp only [E, T]
      push_cast
      ring
    have hval : ∑' p, E (n, p).swap = c n * y ^ n := by
      simp only [Prod.swap_prod_mk, hterm]
      rw [tsum_mul_right, ← Complex.ofReal_tsum]
      simp only [c, r]
      ring
    rw [hval] at H
    exact H


  have hent := hF.hasFPowerSeriesOnBall hR
  have hpeq := hps.hasFPowerSeriesAt.eq_formalMultilinearSeries hent.hasFPowerSeriesAt
  rw [← hpeq] at hent
  have hmem : ((-t : ℝ) : ℂ) ∈ Metric.eball (0 : ℂ) R := by
    refine mem_eball_zero_iff.mpr (ENNReal.coe_lt_coe.2 ?_)
    rw [← NNReal.coe_lt_coe, coe_nnnorm, Complex.norm_real, Real.norm_eq_abs, abs_neg,
      abs_of_nonneg ht]
    exact htR
  have H0 := hent.hasSum hmem
  simp only [FormalMultilinearSeries.ofScalars_apply_eq, smul_eq_mul] at H0
  have hterm : ∀ n, c n * ((-t : ℝ) : ℂ) ^ n = ((∑' p, T t (p, n) : ℝ) : ℂ) := by
    intro n
    have h2 : ∀ p, T t (p, n) = T 1 (p, n) * t ^ n := by
      intro p
      simp only [T]
      rw [mul_pow, mul_pow, one_pow]
      ring
    have hsq : ((-1 : ℂ)) ^ n * (-1) ^ n = 1 := by rw [← mul_pow]; norm_num
    simp only [h2, tsum_mul_right, c, r]
    push_cast
    rw [neg_pow]
    linear_combination ((∑' p, (T 1 (p, n) : ℂ)) * (t : ℂ) ^ n) * hsq
  simp only [hterm] at H0
  have hS : Summable fun n => ∑' p, T t (p, n) := Complex.summable_ofReal.mp H0.summable
  have hall : Summable fun q : ℕ × ι => T t q.swap :=
    (summable_prod_of_nonneg (fun q => hT t ht q.swap)).mpr ⟨fun n => hK t ht n, hS⟩
  have hall' : Summable (T t) := by simpa using hall.prod_symm
  have := ((summable_prod_of_nonneg (hT t ht)).mp hall').2
  simpa only [fun p => (hfib t p).tsum_eq] using this

/-- **Landau, entire form.** If the nonnegative series equals an entire `F` on `Re s > 1`,
it converges at every real point. -/
theorem landau_entire {ι : Type} (b L : ι → ℝ) (hb : ∀ p, 0 ≤ b p) (hL : ∀ p, 0 ≤ L p)
    (F : ℂ → ℂ) (hF : Differentiable ℂ F)
    (hA : ∀ s : ℂ, 1 < s.re →
      HasSum (fun p => (b p : ℂ) * Complex.exp (-(L p : ℂ) * s)) (F s))
    (σ : ℝ) : Summable fun p => b p * Real.exp (-(L p * σ)) := by
  have low : ∀ σ : ℝ, σ ≤ 2 → Summable fun p => b p * Real.exp (-(L p * σ)) := by
    intro σ hσ
    have h := landau_local b L hb hL F ⟨2 - σ + 1, by linarith⟩ (by
      change (0:ℝ) < 2 - σ + 1; linarith) hF.differentiableOn hA (2 - σ) (by linarith)
      (by change 2 - σ < 2 - σ + 1; linarith)
    simpa using h
  rcases le_or_gt σ 2 with hσ | hσ
  · exact low σ hσ
  · refine (low 2 le_rfl).of_nonneg_of_le (fun p => mul_nonneg (hb p) (Real.exp_pos _).le)
      fun p => mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr ?_) (hb p)
    nlinarith [hL p]

/-- The archive's exact statement (`GlobalTheory.landau_exp_summable`): if
`exp (Σ a_i e^{-l_i s})` (`a, l ≥ 0`) agrees with an entire function on `Re s > 1`,
then `Σ a_i` converges. Derived here from `landau_entire` at `σ = 0`. -/
theorem landau_exp_summable : ∀ (ι : Type) (a l : ι → ℝ) (F : ℂ → ℂ),
    (∀ i, 0 ≤ a i) → (∀ i, 0 ≤ l i) → Differentiable ℂ F →
    (∀ s : ℂ, 1 < s.re → ∃ g : ℂ, HasSum (fun i => (a i : ℂ) * Complex.exp (-(l i : ℂ) * s)) g ∧
      F s = Complex.exp g) → Summable a := by
  intro ι a l F ha hl hF hD
  let b : (Σ n : ℕ, Fin n → ι) → ℝ := fun p => (∏ k, a (p.2 k)) / (p.1.factorial : ℝ)
  let L : (Σ n : ℕ, Fin n → ι) → ℝ := fun p => ∑ k, l (p.2 k)
  have hb : ∀ p, 0 ≤ b p := fun p =>
    div_nonneg (Finset.prod_nonneg fun k _ => ha _) (Nat.cast_nonneg _)
  have hL : ∀ p, 0 ≤ L p := fun p => Finset.sum_nonneg fun k _ => hl _

  have hA : ∀ s : ℂ, 1 < s.re →
      HasSum (fun p => (b p : ℂ) * Complex.exp (-(L p : ℂ) * s)) (F s) := by
    intro s hs
    obtain ⟨g, hg, hFg⟩ := hD s hs
    rw [hFg]
    have H := hasSum_tuple_prod_exp _ g hg
    have heq : (fun p : (Σ n : ℕ, Fin n → ι) =>
        (∏ k, (a (p.2 k) : ℂ) * Complex.exp (-(l (p.2 k) : ℂ) * s)) / (p.1.factorial : ℂ)) =
        fun p => (b p : ℂ) * Complex.exp (-(L p : ℂ) * s) := by
      funext p
      have hsum : ∑ k, (-(l (p.2 k) : ℂ) * s) = -(L p : ℂ) * s := by
        simp only [L, Complex.ofReal_sum, Finset.sum_mul, Finset.sum_neg_distrib, neg_mul]
      rw [Finset.prod_mul_distrib, ← Complex.exp_sum, hsum]
      simp only [b, Complex.ofReal_div, Complex.ofReal_prod, Complex.ofReal_natCast]
      ring
    rw [heq] at H
    exact H
  have hbsum : Summable b := by
    simpa using landau_entire b L hb hL F hF hA 0
  let j : ι → (Σ n : ℕ, Fin n → ι) := fun i => ⟨1, fun _ => i⟩
  have hj : Function.Injective j := by
    intro i i' h
    simp only [j, Sigma.mk.inj_iff, heq_eq_eq, true_and] at h
    exact congrFun h 0
  have hbj : b ∘ j = a := by
    funext i
    simp [b, j]
  rw [← hbj]
  exact hbsum.comp_injective hj

/-! ## Gap reading: exact decay rate, Laplace transform, transfer series -/

/-- `m` is the gap of the spectral measure `μ`: no weight below `m`, some weight below every
`m' > m` (i.e. `m` = essential infimum of the support). -/
def IsGap (μ : Measure ℝ) (m : ℝ) : Prop := μ (Iio m) = 0 ∧ ∀ m' > m, μ (Iio m') ≠ 0

/-- Vacuum-removed Euclidean-time correlation `C(t) = ∫ e^{-tE} dμ(E)` (valued in `[0, ∞]`). -/
def corr (μ : Measure ℝ) (t : ℝ) : ENNReal := ∫⁻ E, ENNReal.ofReal (Real.exp (-(t * E))) ∂μ

theorem corr_le (μ : Measure ℝ) {m t : ℝ} (h : μ (Iio m) = 0) (ht : 0 ≤ t) :
    corr μ t ≤ μ univ * ENNReal.ofReal (Real.exp (-(m * t))) := by
  calc corr μ t ≤ ∫⁻ _, ENNReal.ofReal (Real.exp (-(m * t))) ∂μ := by
        refine lintegral_mono_ae ((measure_eq_zero_iff_ae_notMem.mp h).mono fun E hE => ?_)
        exact ENNReal.ofReal_le_ofReal (Real.exp_le_exp.mpr (by
          have : m ≤ E := not_lt.mp hE
          nlinarith))
    _ = _ := by rw [lintegral_const, mul_comm]

theorem corr_ge (μ : Measure ℝ) (a : ℝ) {t : ℝ} (ht : 0 ≤ t) :
    μ (Iio a) * ENNReal.ofReal (Real.exp (-(t * a))) ≤ corr μ t := by
  calc μ (Iio a) * ENNReal.ofReal (Real.exp (-(t * a)))
      = ∫⁻ _ in Iio a, ENNReal.ofReal (Real.exp (-(t * a))) ∂μ := by
        rw [setLIntegral_const, mul_comm]
    _ ≤ ∫⁻ E in Iio a, ENNReal.ofReal (Real.exp (-(t * E))) ∂μ := by
        refine setLIntegral_mono' measurableSet_Iio fun E hE => ?_
        exact ENNReal.ofReal_le_ofReal
          (Real.exp_le_exp.mpr (by nlinarith [(mem_Iio.mp hE).le]))
    _ ≤ _ := setLIntegral_le_lintegral _ _

/-- Rate `r` is an achievable exponential decay rate of `C(t)` iff `μ` has no weight below `r`. -/
theorem decay_iff (μ : Measure ℝ) [IsFiniteMeasure μ] (r : ℝ) :
    (∃ C : ℝ, ∀ t : ℝ, 0 ≤ t → corr μ t ≤ ENNReal.ofReal (C * Real.exp (-(r * t))))
      ↔ μ (Iio r) = 0 := by
  constructor
  · rintro ⟨C, hC⟩
    exact GapReading.gap_of_decay μ r C hC
  · intro h
    refine ⟨(μ univ).toReal, fun t ht => ?_⟩
    rw [ENNReal.ofReal_mul ENNReal.toReal_nonneg, ENNReal.ofReal_toReal (measure_ne_top μ _)]
    exact corr_le μ h ht

/-- **Gap = exact exponential decay rate.** `C(t) ≤ μ(ℝ) e^{-m t}` for `t ≥ 0`, and for every
`m' > m` no bound `C(t) ≤ C e^{-m' t}` holds (i.e. `C(t) e^{m' t}` is unbounded). -/
theorem decay_rate_eq_gap (μ : Measure ℝ) [IsFiniteMeasure μ] {m : ℝ} (hg : IsGap μ m) :
    (∀ t : ℝ, 0 ≤ t → corr μ t ≤ μ univ * ENNReal.ofReal (Real.exp (-(m * t)))) ∧
    ∀ m' > m, ¬ ∃ C : ℝ, ∀ t : ℝ, 0 ≤ t →
      corr μ t ≤ ENNReal.ofReal (C * Real.exp (-(m' * t))) :=
  ⟨fun _ ht => corr_le μ hg.1 ht, fun m' hm' hC => hg.2 m' hm' ((decay_iff μ m').mp hC)⟩

/-- Every nonzero finite measure on `[0, ∞)` has a gap `m ≥ 0`. -/
theorem exists_isGap (μ : Measure ℝ) [IsFiniteMeasure μ] (h0 : μ (Iio 0) = 0) (hμ : μ ≠ 0) :
    ∃ m, 0 ≤ m ∧ IsGap μ m := by
  set S : Set ℝ := {a | μ (Iio a) = 0}
  obtain ⟨N, hN⟩ : ∃ N : ℕ, μ (Iio (N : ℝ)) ≠ 0 := by
    by_contra hc
    push Not at hc
    apply hμ
    rw [← Measure.measure_univ_eq_zero]
    have hU : (univ : Set ℝ) = ⋃ n : ℕ, Iio (n : ℝ) := by
      ext x; simp only [mem_univ, mem_iUnion, mem_Iio, true_iff]; exact exists_nat_gt x
    rw [hU]; exact measure_iUnion_null hc
  have hbdd : BddAbove S := ⟨N, fun a ha => by
    by_contra hlt
    exact hN (measure_mono_null (Iio_subset_Iio (not_le.mp hlt).le) ha)⟩
  have h0S : (0 : ℝ) ∈ S := h0
  refine ⟨sSup S, le_csSup hbdd h0S, ?_, fun m' hm' hz => ?_⟩
  · have hU : Iio (sSup S) = ⋃ k : ℕ, Iio (sSup S - 1 / ((k : ℝ) + 1)) := by
      ext E
      simp only [mem_Iio, mem_iUnion]
      constructor
      · intro hE
        obtain ⟨k, hk⟩ := exists_nat_one_div_lt (sub_pos.mpr hE)
        exact ⟨k, by linarith⟩
      · rintro ⟨k, hk⟩
        have : 0 < 1 / ((k : ℝ) + 1) := by positivity
        linarith
    rw [hU]
    refine measure_iUnion_null fun k => ?_
    have : 0 < 1 / ((k : ℝ) + 1) := by positivity
    obtain ⟨a, ha, hlt⟩ := exists_lt_of_lt_csSup ⟨0, h0S⟩ (show sSup S - 1 / ((k : ℝ) + 1) < sSup S
      by linarith)
    exact measure_mono_null (Iio_subset_Iio hlt.le) ha
  · exact absurd (le_csSup hbdd hz) (not_le.mpr hm')

/-- Laplace transform `∫_0^∞ e^{st} C(t) dt` is finite for real `s` below the gap. -/
theorem laplace_lt_top_of_lt_gap (μ : Measure ℝ) [IsFiniteMeasure μ] {m s : ℝ}
    (h : μ (Iio m) = 0) (hs : s < m) :
    ∫⁻ t in Ioi 0, ENNReal.ofReal (Real.exp (s * t)) * corr μ t < ⊤ := by
  calc ∫⁻ t in Ioi 0, ENNReal.ofReal (Real.exp (s * t)) * corr μ t
      ≤ ∫⁻ t in Ioi 0, μ univ * ENNReal.ofReal (Real.exp (-(m - s) * t)) := by
        refine setLIntegral_mono' measurableSet_Ioi fun t ht => ?_
        calc ENNReal.ofReal (Real.exp (s * t)) * corr μ t
            ≤ ENNReal.ofReal (Real.exp (s * t)) *
                (μ univ * ENNReal.ofReal (Real.exp (-(m * t)))) := by
              gcongr; exact corr_le μ h (mem_Ioi.mp ht).le
          _ = μ univ * ENNReal.ofReal (Real.exp (-(m - s) * t)) := by
              rw [mul_left_comm, ← ENNReal.ofReal_mul (Real.exp_pos _).le, ← Real.exp_add]
              ring_nf
    _ = μ univ * ∫⁻ t in Ioi 0, ENNReal.ofReal (Real.exp (-(m - s) * t)) :=
        lintegral_const_mul' _ _ (measure_ne_top μ _)
    _ < ⊤ := ENNReal.mul_lt_top (measure_lt_top μ _)
        (exp_neg_integrableOn_Ioi 0 (sub_pos.mpr hs)).lintegral_lt_top

/-- ... and infinite for real `s` above the gap: real-axis convergence stops exactly at the gap. -/
theorem laplace_eq_top_of_gap_lt (μ : Measure ℝ) {m s : ℝ}
    (h : ∀ m' > m, μ (Iio m') ≠ 0) (hs : m < s) :
    ∫⁻ t in Ioi 0, ENNReal.ofReal (Real.exp (s * t)) * corr μ t = ⊤ := by
  set a := (m + s) / 2
  have ha : μ (Iio a) ≠ 0 := h a (by simp only [a]; linarith)
  refine eq_top_iff.mpr ?_
  calc (⊤ : ENNReal) = ∫⁻ _ in Ioi (0 : ℝ), μ (Iio a) := by
        rw [setLIntegral_const, Real.volume_Ioi, ENNReal.mul_top ha]
    _ ≤ _ := by
        refine setLIntegral_mono' measurableSet_Ioi fun t ht => ?_
        have ht0 : 0 ≤ t := (mem_Ioi.mp ht).le
        calc μ (Iio a) = μ (Iio a) * 1 := (mul_one _).symm
          _ ≤ μ (Iio a) * (ENNReal.ofReal (Real.exp (-(t * a))) *
                ENNReal.ofReal (Real.exp (s * t))) := by
              gcongr
              rw [← ENNReal.ofReal_mul (Real.exp_pos _).le, ← Real.exp_add]
              exact ENNReal.one_le_ofReal.mpr (Real.one_le_exp (by
                have : a < s := by simp only [a]; linarith
                nlinarith))
          _ = ENNReal.ofReal (Real.exp (s * t)) *
                (μ (Iio a) * ENNReal.ofReal (Real.exp (-(t * a)))) := by ring
          _ ≤ _ := by gcongr; exact corr_ge μ a ht0

/-- Transfer series `D(σ) = Σ_k C(k) e^{-kσ}` (integer time steps) converges for `σ > -m`. -/
theorem transfer_summable (μ : Measure ℝ) [IsFiniteMeasure μ] {m σ : ℝ}
    (h : μ (Iio m) = 0) (hσ : -m < σ) :
    Summable fun k : ℕ => (corr μ k).toReal * Real.exp (-((k : ℝ) * σ)) := by
  set M := (μ univ).toReal
  have hq : Real.exp (-(m + σ)) < 1 := Real.exp_lt_one_iff.mpr (by linarith)
  refine ((summable_geometric_of_lt_one (Real.exp_pos _).le hq).mul_left M).of_nonneg_of_le
    (fun k => mul_nonneg ENNReal.toReal_nonneg (Real.exp_pos _).le) fun k => ?_
  have hk : (corr μ k).toReal ≤ M * Real.exp (-(m * k)) := by
    have := ENNReal.toReal_mono (ENNReal.mul_ne_top (measure_ne_top μ _) ENNReal.ofReal_ne_top)
      (corr_le μ h (Nat.cast_nonneg k))
    rwa [ENNReal.toReal_mul, ENNReal.toReal_ofReal (Real.exp_pos _).le] at this
  calc (corr μ k).toReal * Real.exp (-((k : ℝ) * σ))
      ≤ M * Real.exp (-(m * k)) * Real.exp (-((k : ℝ) * σ)) := by gcongr
    _ = M * Real.exp (-(m + σ)) ^ k := by
        rw [mul_assoc, ← Real.exp_add, ← Real.exp_nat_mul]; ring_nf

/-- ... and diverges for `σ < -m` (spectrum on `[0, ∞)`). -/
theorem transfer_not_summable (μ : Measure ℝ) [IsFiniteMeasure μ] {m σ : ℝ}
    (h0 : μ (Iio 0) = 0) (h : ∀ m' > m, μ (Iio m') ≠ 0) (hσ : σ < -m) :
    ¬ Summable fun k : ℕ => (corr μ k).toReal * Real.exp (-((k : ℝ) * σ)) := by
  intro hS
  set r := -σ
  set S := ∑' k : ℕ, (corr μ k).toReal * Real.exp (-((k : ℝ) * σ))
  have hS0 : 0 ≤ S := tsum_nonneg fun k => mul_nonneg ENNReal.toReal_nonneg (Real.exp_pos _).le
  have hfin : ∀ t : ℝ, 0 ≤ t → corr μ t ≠ ⊤ := fun t ht =>
    ne_top_of_le_ne_top (ENNReal.mul_ne_top (measure_ne_top μ _) ENNReal.ofReal_ne_top)
      (corr_le μ h0 ht)
  -- integer-time bound
  have hk : ∀ k : ℕ, corr μ k ≤ ENNReal.ofReal (S * Real.exp (-(r * k))) := by
    intro k
    have hle := hS.le_tsum k fun j _ => mul_nonneg ENNReal.toReal_nonneg (Real.exp_pos _).le
    rw [← ENNReal.ofReal_toReal (hfin k (Nat.cast_nonneg k))]
    refine ENNReal.ofReal_le_ofReal ?_
    have he : Real.exp (-(r * k)) * Real.exp (-((k : ℝ) * σ)) = 1 := by
      rw [← Real.exp_add]; simp [r]; ring_nf
    have hp : 0 < Real.exp (-((k : ℝ) * σ)) := Real.exp_pos _
    calc (corr μ k).toReal
        = (corr μ k).toReal * Real.exp (-((k : ℝ) * σ)) * Real.exp (-(r * k)) := by
          rw [mul_assoc, mul_comm (Real.exp _) (Real.exp (-(r * k))), he, mul_one]
      _ ≤ S * Real.exp (-(r * k)) := by gcongr
  -- monotone interpolation to all real t ≥ 0
  have hmono : ∀ t u : ℝ, 0 ≤ u → u ≤ t → corr μ t ≤ corr μ u := by
    intro t u _ hut
    refine lintegral_mono_ae ((measure_eq_zero_iff_ae_notMem.mp h0).mono fun E hE => ?_)
    have : 0 ≤ E := not_lt.mp hE
    exact ENNReal.ofReal_le_ofReal (Real.exp_le_exp.mpr (by nlinarith))
  have hall : ∀ t : ℝ, 0 ≤ t →
      corr μ t ≤ ENNReal.ofReal (S * Real.exp r * Real.exp (-(r * t))) := by
    intro t ht
    set k := ⌊t⌋₊
    have hkt : (k : ℝ) ≤ t := Nat.floor_le ht
    have hkt' : t < k + 1 := Nat.lt_floor_add_one t
    refine (hmono t k (Nat.cast_nonneg k) hkt).trans ((hk k).trans (ENNReal.ofReal_le_ofReal ?_))
    rw [mul_assoc, ← Real.exp_add]
    gcongr
    have hr : 0 ≤ r := by
      by_contra hneg
      exact h 0 (by simp only [r] at hneg; linarith) h0
    nlinarith
  exact h r (by simp only [r]; linarith) ((decay_iff μ r).mp ⟨_, hall⟩)

/-- **Landau in gap language (disc form).** For a spectral measure on `[0, ∞)` with gap `m`,
no function holomorphic on a closed disc about `2` of radius `R > m + 2` agrees with the
transfer series `D(s) = Σ_k C(k) e^{-ks}` on `Re s > 1`. Since the only point of the closed
disc of radius `m + 2` with `Re s ≤ -m` is `s = -m`, the obstruction sits on the real axis
at `-m`: the gap is where real-axis convergence of the positive series stops. -/
theorem landau_gap_disc (μ : Measure ℝ) [IsFiniteMeasure μ] {m : ℝ} (h0 : μ (Iio 0) = 0)
    (hg : IsGap μ m) (R : NNReal) (hR : m + 2 < R) :
    ¬ ∃ F : ℂ → ℂ, DifferentiableOn ℂ F (Metric.closedBall 2 R) ∧ ∀ s : ℂ, 1 < s.re →
      HasSum (fun k : ℕ => ((corr μ k).toReal : ℂ) * Complex.exp (-((k : ℝ) : ℂ) * s)) (F s) := by
  rintro ⟨F, hF, hA⟩
  have hm : 0 ≤ m := by
    by_contra hneg
    exact hg.2 0 (by linarith) h0
  have hR0 : 0 < R := by
    have : (0 : ℝ) < R := by linarith
    exact_mod_cast this
  set t := (m + 2 + R) / 2
  have hsum := landau_local (fun k : ℕ => (corr μ k).toReal) (fun k => (k : ℝ))
    (fun _ => ENNReal.toReal_nonneg) (fun k => Nat.cast_nonneg k) F R hR0 hF hA t
    (by simp only [t]; linarith) (by simp only [t]; linarith)
  exact transfer_not_summable μ h0 hg.2 (show 2 - t < -m by simp only [t]; linarith) hsum

/-- **Landau in gap language (entire form).** A nonzero spectral measure on `[0, ∞)`: the
transfer series never extends to an entire function. -/
theorem landau_gap_entire (μ : Measure ℝ) [IsFiniteMeasure μ] (h0 : μ (Iio 0) = 0)
    (hμ : μ ≠ 0) :
    ¬ ∃ F : ℂ → ℂ, Differentiable ℂ F ∧ ∀ s : ℂ, 1 < s.re →
      HasSum (fun k : ℕ => ((corr μ k).toReal : ℂ) * Complex.exp (-((k : ℝ) : ℂ) * s)) (F s) := by
  rintro ⟨F, hF, hA⟩
  obtain ⟨m, _, hg⟩ := exists_isGap μ h0 hμ
  exact transfer_not_summable μ h0 hg.2 (show -m - 1 < -m by linarith)
    (landau_entire (fun k : ℕ => (corr μ k).toReal) (fun k => (k : ℝ))
      (fun _ => ENNReal.toReal_nonneg) (fun k => Nat.cast_nonneg k) F hF hA (-m - 1))

end YangMills.LandauGap
