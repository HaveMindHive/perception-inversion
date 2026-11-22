import GapTarget

/-!
# The join window, in numbers (11-20-2026)

Abstract arithmetic of the Sussman–Alpoge coupling flow, stated on a bare sequence
`x : ℕ → ℝ` (their `flowCouplings p β`, the inverse coupling `x = β_W` for SU(2)).
Their proved inputs (YM4 Lean, `SummableBoundsOfTheFlow/FlowOfTheNumbers.lean`,
`BoundsUpTo.drop_two_sided`; `ContinuumLimit/RunAboveTheFloor.lean`, `abs_flow_step_le`)
have the shape of the hypotheses below, valid only while `x` stays above the floor `X`
(`floorMin = max yC 2^1600`). Nothing here depends on their repository.

Caveat on the numbers. `2^1600` is the edge as stated in the Alpöge–Sussman statement
(`floorMin`), and the theorems below take it as a hypothesis, so they stay true as stated.
An audit of their proofs (supporting file trackWP2_edge-audit) finds that the floors used
inside the proofs are larger (existential thresholds; about 2^8000 from the hull range, and
far more through `sqrt_bounds` and a degree-16000 weight), while an explicit-constant
version of the same architecture is estimated at β_W ~ 10^3 to 10^6. The step count
`2^1590 / log L` (about 10^477) in `steps_from_floor_to_mk_entry` is therefore the count
from the stated edge only, an under-count for their actual construction, and not a
current estimate of the window.

* `exit_forced`: equal drop per rung forces the flow out of any floor window in finitely
  many levels. This is dimensional transmutation as arithmetic: the rule that makes the
  flow controllable is the same rule that ends the control.
* `first_exit_window`: the first level below the floor lands within one step-width of it.
* `steps_to_cross`: a per-level ceiling on the drop gives the minimum number of blocking
  steps from the floor to a strong-coupling target.
* `slope_ceiling_lt_half_log`: their ceiling `5/4 · 11/(3π²) · log L` is below `log L / 2`.
* `tendsto_of_hasMassGap`: the gap target implies plain clustering in Euclidean time.
-/

noncomputable section
open Filter Topology

namespace YangMills.Join

/-- Lower descent while above the floor `X` forces an exit below `X` at a level
`t ≤ ⌈(x 0 - X + c) / D⌉₊ + 1`. -/
theorem exit_forced {x : ℕ → ℝ} {X D c : ℝ} (hD : 0 < D)
    (hdesc : ∀ t : ℕ, (∀ k ≤ t, X ≤ x k) → D * t - c ≤ x 0 - x t) :
    ∃ t : ℕ, t ≤ ⌈(x 0 - X + c) / D⌉₊ + 1 ∧ x t < X := by
  classical
  set T : ℕ := ⌈(x 0 - X + c) / D⌉₊ + 1 with hT
  by_contra hno
  push_neg at hno
  have hall : ∀ k ≤ T, X ≤ x k := fun k hk => hno k hk
  have h1 := hdesc T hall
  have hceil : (x 0 - X + c) / D ≤ ((⌈(x 0 - X + c) / D⌉₊ : ℕ) : ℝ) := Nat.le_ceil _
  have hTr : ((T : ℕ) : ℝ) = ((⌈(x 0 - X + c) / D⌉₊ : ℕ) : ℝ) + 1 := by
    rw [hT]; push_cast; ring
  have hDT : x 0 - X + c < D * T := by
    rw [hTr, mul_add, mul_one]
    have := (div_le_iff₀ hD).mp hceil
    linarith
  have hXT := hall T le_rfl
  linarith

/-- At the first level below the floor, the coupling is still within one step-width
`2B` of the floor (their `abs_flow_step_le` gives `|x (t+1) - x t| ≤ 2 * T.B`). -/
theorem first_exit_window {x : ℕ → ℝ} {X B : ℝ} {t : ℕ}
    (hstep : ∀ k < t, |x (k + 1) - x k| ≤ 2 * B)
    (hfirst : ∀ k < t, X ≤ x k) (hexit : x t < X) (hpos : 0 < t) :
    X - 2 * B ≤ x t ∧ x t < X := by
  refine ⟨?_, hexit⟩
  obtain ⟨s, rfl⟩ : ∃ s, t = s + 1 := ⟨t - 1, by omega⟩
  have h1 := hstep s (Nat.lt_succ_self s)
  have h2 := hfirst s (Nat.lt_succ_self s)
  have := (abs_le.mp h1).1
  linarith

/-- A per-level ceiling `D` on the drop (plus slack `c`) bounds from below the number of
blocking steps needed to descend from `x 0` to a target value. -/
theorem steps_to_cross {x : ℕ → ℝ} {D c target : ℝ} (hD : 0 < D)
    (hdrop : ∀ N : ℕ, x 0 - x N ≤ D * N + c) {N : ℕ} (hhit : x N ≤ target) :
    (x 0 - target - c) / D ≤ N := by
  rw [div_le_iff₀ hD]
  linarith [hdrop N]

/-- Their one-loop ceiling per blocking step, `5/4 · 11/(3π²) · log L`, is below
`log L / 2` for every `L > 1`. -/
theorem slope_ceiling_lt_half_log {L : ℝ} (hL : 1 < L) :
    5 / 4 * (11 / (3 * Real.pi ^ 2) * Real.log L) < Real.log L / 2 := by
  have hlog : 0 < Real.log L := Real.log_pos hL
  have hpi : (3.14 : ℝ) < Real.pi := Real.pi_gt_d2
  have hpi2 : (9.8596 : ℝ) < Real.pi ^ 2 := by nlinarith
  have hpos : 0 < 3 * Real.pi ^ 2 := by positivity
  have key : 5 / 4 * (11 / (3 * Real.pi ^ 2)) < 1 / 2 := by
    rw [show (5:ℝ) / 4 * (11 / (3 * Real.pi ^ 2)) = 55 / (12 * Real.pi ^ 2) by
      field_simp; ring]
    rw [div_lt_div_iff₀ (by positivity) (by norm_num)]
    nlinarith
  calc 5 / 4 * (11 / (3 * Real.pi ^ 2) * Real.log L)
      = (5 / 4 * (11 / (3 * Real.pi ^ 2))) * Real.log L := by ring
    _ < (1 / 2) * Real.log L := mul_lt_mul_of_pos_right key hlog
    _ = Real.log L / 2 := by ring

/-- Numbers of the join: from the stated floor `2^1600` (the Alpöge–Sussman edge as stated; see
the caveat in the module docstring) down to the certified Migdal–Kadanoff
entry `β_W = 3.67`, with their slope ceiling and any slack `c ≤ 2^1599`, at least
`2^1590 / log L` blocking steps are needed. -/
theorem steps_from_floor_to_mk_entry {x : ℕ → ℝ} {L c : ℝ} (hL : 1 < L)
    (hc : c ≤ 2 ^ 1599) (h0 : (2 : ℝ) ^ 1600 ≤ x 0)
    (hdrop : ∀ N : ℕ, x 0 - x N ≤ 5 / 4 * (11 / (3 * Real.pi ^ 2) * Real.log L) * N + c)
    {N : ℕ} (hhit : x N ≤ 3.67) :
    (2 : ℝ) ^ 1590 / Real.log L ≤ N := by
  have hlog : 0 < Real.log L := Real.log_pos hL
  set D := 5 / 4 * (11 / (3 * Real.pi ^ 2) * Real.log L) with hDdef
  have hD : 0 < D := by
    have hpi : 0 < Real.pi := Real.pi_pos
    positivity
  have hDh : D < Real.log L / 2 := slope_ceiling_lt_half_log hL
  have h1 : (x 0 - 3.67 - c) / D ≤ N := steps_to_cross hD hdrop hhit
  -- make the huge powers opaque before any linear arithmetic
  have h1600 : (2 : ℝ) ^ 1600 = 1024 * 2 ^ 1590 := by
    rw [show (1600 : ℕ) = 10 + 1590 by norm_num, pow_add]; norm_num
  have h1599 : (2 : ℝ) ^ 1599 = 512 * 2 ^ 1590 := by
    rw [show (1599 : ℕ) = 9 + 1590 by norm_num, pow_add]; norm_num
  have h4 : (4 : ℝ) ≤ 2 ^ 1590 :=
    calc (4 : ℝ) = 2 ^ 2 := by norm_num
      _ ≤ 2 ^ 1590 := pow_le_pow_right₀ (by norm_num) (by norm_num)
  rw [h1600] at h0
  rw [h1599] at hc
  generalize (2 : ℝ) ^ 1590 = b at h0 hc h4 ⊢
  have hnum : 512 * b - 4 ≤ x 0 - 3.67 - c := by linarith
  have hnum0 : (0 : ℝ) ≤ 512 * b - 4 := by linarith
  have h2 : (512 * b - 4) / (Real.log L / 2) ≤ (x 0 - 3.67 - c) / D :=
    div_le_div₀ (hnum0.trans hnum) hnum hD hDh.le
  have h3 : b / Real.log L ≤ (512 * b - 4) / (Real.log L / 2) := by
    rw [div_div_eq_mul_div, div_le_div_iff_of_pos_right hlog]
    linarith
  linarith

end YangMills.Join

namespace YangMills.WilsonOS

/-- A mass gap of size `m` implies plain clustering in Euclidean time: the
time-translated pairing converges to the vacuum term. -/
theorem tendsto_of_hasMassGap {S : Family} {m : ℝ} (h : HasMassGap S m)
    {Φ Ψ : Sequence} (hΦ : Admissible Φ) (hΨ : Admissible Ψ) :
    Tendsto (fun t : ℝ => pairing S Φ (fun n => translate (t • timeUnit) (Ψ n))) atTop
      (𝓝 (vacuumTerm S Φ Ψ)) := by
  obtain ⟨hm, hC⟩ := h
  obtain ⟨C, hC⟩ := hC Φ Ψ hΦ hΨ
  rw [tendsto_iff_norm_sub_tendsto_zero]
  have hlim : Tendsto (fun t : ℝ => C * Real.exp (-m * t)) atTop (𝓝 (C * 0)) := by
    refine Tendsto.const_mul _ ?_
    have h1 : Tendsto (fun t : ℝ => -m * t) atTop atBot := by
      have hmul := (tendsto_id (α := ℝ)).const_mul_atTop hm
      have h2 := tendsto_neg_atTop_atBot.comp hmul
      refine h2.congr fun t => ?_
      simp [Function.comp, neg_mul]
    exact Real.tendsto_exp_atBot.comp h1
  rw [mul_zero] at hlim
  refine squeeze_zero' (Eventually.of_forall fun _ => norm_nonneg _) ?_ hlim
  filter_upwards [eventually_ge_atTop (0 : ℝ)] with t ht
  exact hC t ht

end YangMills.WilsonOS
