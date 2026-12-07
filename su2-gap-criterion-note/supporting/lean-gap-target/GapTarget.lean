import Challenge

/-!
# The mass gap as a statement on top of the YM4 continuum challenge (11-20-2026)

Sussman–Alpoge's `Challenge.lean` (ethanwsussman/Yang--Mills-LLM-experiment, "YM4 Lean",
Nov 20 2026) proves existence of an SU(2) continuum limit whose components satisfy the
full OS axioms with *plain* spatial clustering (no rate). OpenAI's release
(yang-mills-group/OpenAI-YM-20261028) states "A positive mass gap ... [is] outside its
scope." This file states what is missing, using their objects unchanged.

* `HasMassGap S m`: Euclidean-time correlations of every admissible pair approach the
  vacuum term at exponential rate `m > 0` (time = coordinate 3, as in `reflect`).
* `ContinuumGapFor G`: some OS decomposition of the continuum moments whose components
  all carry one common gap `m`.
* `gap_of_decay`: the reading step. A positive spectral measure whose Laplace transform
  obeys a one-sided bound `≤ C e^{-mt}` carries no mass below `m`. This is the
  Laplace-transform form of Landau's sign step (nonnegative measure + one-sided bound ⇒
  location of the support); see LandauGap.lean.
-/

noncomputable section
open MeasureTheory Set Filter Topology

namespace YangMills.WilsonOS

/-- Unit step in Euclidean time (the coordinate flipped by `reflect`). -/
def timeUnit : Point := Pi.single 3 1

/-- The vacuum term that time-separated correlations approach. -/
def vacuumTerm (S : Family) (Φ Ψ : Sequence) : ℂ :=
  (∑ᶠ n, S n (reflectConj (Φ n))) * ∑ᶠ n, S n (Ψ n)

/-- Mass gap of size `m`: exponential clustering in Euclidean time at rate `m`.
Under reflection positivity this is equivalent to `spec H ⊆ {0} ∪ [m, ∞)` on the
reconstructed Hilbert space (see `gap_of_decay` for the direction used). -/
def HasMassGap (S : Family) (m : ℝ) : Prop :=
  0 < m ∧ ∀ Φ Ψ, Admissible Φ → Admissible Ψ → ∃ C : ℝ, ∀ t : ℝ, 0 ≤ t →
    ‖pairing S Φ (fun n => translate (t • timeUnit) (Ψ n)) - vacuumTerm S Φ Ψ‖
      ≤ C * Real.exp (-m * t)

end YangMills.WilsonOS

namespace YangMills.Wilson

open Classical in
/-- `HasOSDecomposition` (Challenge.lean) with every component also carrying one common gap `m`.
Keeps the nontriviality clause, so a vacuum-only mixture does not qualify (audit 11-20). -/
def HasGappedOSDecomposition (S : WilsonOS.Family) : Prop :=
  ∃ m : ℝ, ∃ (Ξ : Type) (_ : MeasurableSpace Ξ) (μ : Measure Ξ) (T : Ξ → WilsonOS.Family),
    IsProbabilityMeasure μ ∧ (∀ ξ, WilsonOS.Axioms (T ξ) ∧ WilsonOS.HasMassGap (T ξ) m) ∧
    (∀ n (f : Fin n → Point → ℝ), Separated f →
      Integrable (fun ξ => T ξ n (WilsonOS.tensor f)) μ ∧
      S n (WilsonOS.tensor f) = ∫ ξ, T ξ n (WilsonOS.tensor f) ∂μ) ∧
    ∀ᵐ ξ ∂μ, ∃ f : Fin 4 → Point → ℝ, Separated f ∧ connected (T ξ) f ≠ 0

/-- The open target: `ContinuumLimitFor` verbatim, with the OS decomposition required to be gapped.
Same S, same couplings, same limits (audit 11-20: the earlier version used an unrelated S). -/
def ContinuumGapFor (G : GaugeModel) : Prop :=
    ∃ L₀ : ℕ, ∀ L : ℕ+, Odd (L:ℕ) → L₀ ≤ (L:ℕ) →
      ∃ (M : ℕ+) (δ : ℝ), 8 ≤ physicalSide L M ∧ 0 < δ ∧
        (∀ᶠ k : ℕ in atTop, ∀ g₀ ∈ Ioo (0:ℝ) δ,
          IsLeast (couplingsAt G L M k g₀) (bareCoupling G L M k g₀)) ∧
        ∀ g₀ ∈ Ioo (0:ℝ) δ, let g := fun k : ℕ => bareCoupling G L M k g₀
          ∃ (K m : ℕ → ℕ+) (v : ℕ → ℕ → ℕ+) (S : WilsonOS.Family), StrictMono K ∧
            Tendsto (fun j => physicalSide L (m j)) atTop atTop ∧
            (∀ j, Tendsto (fun t => physicalSide L (v j t)) atTop atTop) ∧
            (∀ j, IsLeast (couplingsAt G L M (K j) g₀) (g (K j))) ∧
            Tendsto (fun j => g (K j)^2 * (K j:ℝ) * Real.log (L:ℝ)) atTop (𝓝 (24 * Real.pi^2 / (11 * G.adjointCasimir))) ∧
            (∀ n (f : Fin n → Point → ℝ), Separated f → ∃ z : ℕ → ℂ,
              (∀ j, Tendsto (fun t => (centeredMoment G L (v j t) (K j) ((g (K j))^2)⁻¹ f : ℂ))
                atTop (𝓝 (z j))) ∧ Tendsto z atTop (𝓝 (S n (WilsonOS.tensor f))) ∧
              Tendsto (fun j => (centeredMoment G L (m j) (K j) ((g (K j))^2)⁻¹ f : ℂ))
                atTop (𝓝 (S n (WilsonOS.tensor f)))) ∧
            WilsonOS.EuclideanAxioms S ∧ HasGappedOSDecomposition S ∧
            (∃ f : Fin 2 → Point → ℝ, Separated f ∧ 0 < (S 2 (WilsonOS.tensor f)).re) ∧
            ∃ f : Fin 4 → Point → ℝ, Separated f ∧ 0 < connected S f

end YangMills.Wilson

namespace YangMills.GapReading

/-- Sign step. If a finite positive measure `μ` (the spectral measure of one vector,
energies `E`) has Laplace transform bounded by `C e^{-m t}` for all `t ≥ 0`, then
`μ` gives no weight to energies below `m`. -/
theorem gap_of_decay (μ : Measure ℝ) [IsFiniteMeasure μ] (m C : ℝ)
    (h : ∀ t : ℝ, 0 ≤ t → ∫⁻ E, ENNReal.ofReal (Real.exp (-(t * E))) ∂μ
      ≤ ENNReal.ofReal (C * Real.exp (-(m * t)))) :
    μ (Iio m) = 0 := by
  -- each slab `E ≤ a < m` has weight ≤ C e^{-(m-a) t} for every t, hence 0
  have slab : ∀ a < m, μ (Iic a) = 0 := by
    intro a ha
    have key : ∀ t : ℝ, 0 ≤ t →
        (μ (Iic a)).toReal ≤ |C| * Real.exp (-((m - a) * t)) := by
      intro t ht
      have lower : μ (Iic a) * ENNReal.ofReal (Real.exp (-(t * a)))
          ≤ ∫⁻ E, ENNReal.ofReal (Real.exp (-(t * E))) ∂μ := by
        calc μ (Iic a) * ENNReal.ofReal (Real.exp (-(t * a)))
            = ∫⁻ _ in Iic a, ENNReal.ofReal (Real.exp (-(t * a))) ∂μ := by
              rw [setLIntegral_const, mul_comm]
          _ ≤ ∫⁻ E in Iic a, ENNReal.ofReal (Real.exp (-(t * E))) ∂μ := by
              refine setLIntegral_mono' measurableSet_Iic fun E hE => ?_
              exact ENNReal.ofReal_le_ofReal
                (Real.exp_le_exp.mpr (by nlinarith [mem_Iic.mp hE]))
          _ ≤ _ := setLIntegral_le_lintegral _ _
      have habs : ENNReal.ofReal (C * Real.exp (-(m * t)))
          ≤ ENNReal.ofReal (|C| * Real.exp (-(m * t))) :=
        ENNReal.ofReal_le_ofReal
          (mul_le_mul_of_nonneg_right (le_abs_self C) (Real.exp_pos _).le)
      have hle := (lower.trans (h t ht)).trans habs
      have hpos : 0 < Real.exp (-(t * a)) := Real.exp_pos _
      rw [← ENNReal.ofReal_toReal (measure_ne_top μ (Iic a)), ← ENNReal.ofReal_mul
        ENNReal.toReal_nonneg] at hle
      have h2 := (ENNReal.ofReal_le_ofReal_iff (by positivity)).mp hle
      have : Real.exp (-((m - a) * t)) = Real.exp (-(m * t)) / Real.exp (-(t * a)) := by
        rw [← Real.exp_sub]; ring_nf
      rw [this, mul_div_assoc', le_div_iff₀ hpos]
      exact h2
    -- let t → ∞
    have hlim : Tendsto (fun t : ℝ => |C| * Real.exp (-((m - a) * t))) atTop (𝓝 (|C| * 0)) := by
      refine Tendsto.const_mul _ ?_
      have hma : 0 < m - a := sub_pos.mpr ha
      exact Real.tendsto_exp_atBot.comp
        (tendsto_neg_atTop_atBot.comp (tendsto_id.const_mul_atTop hma))
    rw [mul_zero] at hlim
    have h0 : (μ (Iic a)).toReal ≤ 0 :=
      ge_of_tendsto hlim (eventually_atTop.mpr ⟨0, fun t ht => key t ht⟩)
    exact (ENNReal.toReal_eq_zero_iff _).mp (le_antisymm h0 ENNReal.toReal_nonneg)
      |>.resolve_right (measure_ne_top μ _)
  -- `Iio m` is the increasing union of the slabs `Iic (m - 1/(k+1))`
  have hU : Iio m = ⋃ k : ℕ, Iic (m - 1 / ((k:ℝ) + 1)) := by
    ext E
    simp only [mem_Iio, mem_iUnion, mem_Iic]
    constructor
    · intro hE
      obtain ⟨k, hk⟩ := exists_nat_one_div_lt (sub_pos.mpr hE)
      exact ⟨k, by linarith⟩
    · rintro ⟨k, hk⟩
      have : 0 < 1 / ((k:ℝ) + 1) := by positivity
      linarith
  rw [hU]
  exact measure_iUnion_null fun k => slab _ (by
    have : 0 < 1 / ((k:ℝ) + 1) := by positivity
    linarith)

end YangMills.GapReading
