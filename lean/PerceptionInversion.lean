import Mathlib

/-!
# Perception Inversion Theory: the proven results, checked by Lean

Theory: Turaq Rayn-McLean. Each theorem below is a result the page labels
`proven` (or `geometry`). The theorem names follow the page's numbering.
Lean checks every step; nothing here is taken on trust.

What is NOT here: the claims the page labels `theory` (the author's position),
the `standard model` data, and the numerical results (N4, Prop 10.3), which are
measurements and searches, not proofs.
-/

noncomputable section
open Real Filter Topology

namespace PerceptionInversion

/-- The asymmetric mirror line: what is behind you over what is still ahead. -/
def F (Q n : ℝ) : ℝ := n / (Q - n)

/-! ## The mirror line (Section 4) -/

/-- **Prop 4.1, Mirror.** Swap a step for its partner across the mirror and the
ratio turns upside down: `F(Q − n) = 1 / F(n)`. -/
theorem prop_4_1_mirror (Q n : ℝ) : F Q (Q - n) = 1 / F Q n := by
  unfold F
  rw [sub_sub_cancel, one_div_div]

/-- **Prop 4.1, normalized.** With `σ = n/Q`, `F = σ / (1 − σ)`. -/
theorem prop_4_1_sigma {Q n : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0) :
    F Q n = (n / Q) / (1 - n / Q) := by
  unfold F
  have h : 1 - n / Q = (Q - n) / Q := by field_simp
  rw [h, div_div_div_cancel_right₀ hQ]

/-- **Prop 4.2, Balance.** The ratio is exactly 1 at the halfway point and
nowhere else. -/
theorem prop_4_2_balance {Q n : ℝ} (hn : n < Q) : F Q n = 1 ↔ 2 * n = Q := by
  unfold F
  have h : Q - n ≠ 0 := by linarith
  rw [div_eq_one_iff_eq h]
  constructor <;> intro h' <;> linarith

/-- **Prop 4.2, Void.** On a line of odd length no whole step sits on the
balance: at `Q = 7` the balance falls at 3.5, between steps. -/
theorem prop_4_2_void {Q : ℕ} (hodd : Odd Q) (n : ℕ) : 2 * n ≠ Q := by
  rintro rfl
  exact (Nat.not_even_iff_odd.mpr hodd) (even_two_mul n)

/-- **Prop 4.2, the two steps either side of the void** multiply to 1. -/
theorem prop_4_2_product (m : ℝ) (hm : 0 < m) :
    (m / (m + 1)) * ((m + 1) / m) = 1 := by
  have : m + 1 ≠ 0 := by linarith
  field_simp

/-- **Prop 4.2, the gap across the void.** For odd `Q = 2m + 1` the gap between
`(m+1)/m` and `m/(m+1)` is exactly `4Q / (Q² − 1)`. -/
theorem prop_4_2_gap (m : ℝ) (hm : 0 < m) :
    (m + 1) / m - m / (m + 1) = 4 * (2 * m + 1) / ((2 * m + 1) ^ 2 - 1) := by
  have h1 : m + 1 ≠ 0 := by linarith
  have h2 : m ≠ 0 := ne_of_gt hm
  have h3 : (2 * m + 1) ^ 2 - 1 = 4 * m * (m + 1) := by ring
  rw [h3]
  field_simp
  ring

/-- At `Q = 7`: steps 3/4 and 4/3, gap 7/12. -/
example : (4 : ℝ) / 3 - 3 / 4 = 7 / 12 := by norm_num

/-- **Prop 4.3, Fixed points.** `F(n) = n` only at `n = 0` and `n = Q − 1`. -/
theorem prop_4_3_fixed {Q n : ℝ} (hn : n < Q) : F Q n = n ↔ n = 0 ∨ n = Q - 1 := by
  unfold F
  have h : Q - n ≠ 0 := by linarith
  rw [div_eq_iff h]
  constructor
  · intro h'
    have : n * (Q - n - 1) = 0 := by linarith [h']
    rcases mul_eq_zero.mp this with h0 | h1
    · exact Or.inl h0
    · right; linarith
  · rintro (rfl | rfl) <;> ring

/-- **Prop 4.4, Inversion identity.** `(F + 1)(Q − n) = Q`. -/
theorem prop_4_4_inversion {Q n : ℝ} (hn : Q - n ≠ 0) : (F Q n + 1) * (Q - n) = Q := by
  unfold F
  field_simp
  ring

/-! ## Stepping and zooming as maps of `F` (Prop 4.8, Theorem Z4) -/

/-- `trace² / det` of a 2×2 map `[[a, b], [c, d]]`: 4 is a pure step
(parabolic), above 4 is a turn (hyperbolic). -/
def turnClass (a b c d : ℝ) : ℝ := (a + d) ^ 2 / (a * d - b * c)

/-- **Prop 4.8, Stepping carries no turn.** Moving one step, `n → n + 1`, acts on
`F` as `F ↦ ((Q+1)F + 1) / (−F + Q − 1)`. -/
theorem prop_4_8_step_map {Q n : ℝ} (hQ : Q ≠ 0) (h1 : Q - n ≠ 0) (h2 : Q - n - 1 ≠ 0) :
    F Q (n + 1) = ((Q + 1) * F Q n + 1) / (-F Q n + (Q - 1)) := by
  unfold F
  have h3 : -(n / (Q - n)) + (Q - 1) = (Q - n - 1) * Q / (Q - n) := by
    field_simp; ring
  have h4 : (Q - n - 1) * Q / (Q - n) ≠ 0 := div_ne_zero (mul_ne_zero h2 hQ) h1
  have h5 : Q - (n + 1) ≠ 0 := by intro h; apply h2; linarith
  rw [h3, eq_div_iff h4]
  field_simp
  ring

/-- ... and that map has `trace²/det = 4`: a pure step, no turn. -/
theorem prop_4_8_parabolic {Q : ℝ} (hQ : Q ≠ 0) : turnClass (Q + 1) 1 (-1) (Q - 1) = 4 := by
  unfold turnClass
  have : (Q + 1) * (Q - 1) - 1 * -1 = Q ^ 2 := by ring
  rw [this]
  field_simp
  ring

/-- Zoom of power `M`, written on the line: `n′ = Q·n / (M·Q − (M − 1)·n)`. -/
def zoom (Q M n : ℝ) : ℝ := Q * n / (M * Q - (M - 1) * n)

/-- **Theorem Z4.** Zoom divides the mirror line by `M`: `F(n′) = F(n) / M`. -/
theorem z4_zoom_divides {Q M n : ℝ} (hM : 0 < M) (hn0 : 0 < n) (hnQ : n < Q) :
    F Q (zoom Q M n) = F Q n / M := by
  unfold F zoom
  have h1 : Q - n ≠ 0 := by linarith
  have h2 : M * Q - (M - 1) * n ≠ 0 := by nlinarith
  have h3 : Q - Q * n / (M * Q - (M - 1) * n) = M * Q * (Q - n) / (M * Q - (M - 1) * n) := by
    rw [eq_div_iff h2, sub_mul, div_mul_cancel₀ _ h2]; ring
  have hQ : Q ≠ 0 := by linarith
  have hMn : M ≠ 0 := ne_of_gt hM
  rw [h3, div_div_div_cancel_right₀ h2]
  field_simp

/-- **Theorem Z4, fixed points.** The zoom never moves `n = 0` (IP = IO) or
`n = Q` (the hole). -/
theorem z4_fixed_zero (Q M : ℝ) : zoom Q M 0 = 0 := by simp [zoom]

theorem z4_fixed_hole {Q M : ℝ} (hQ : Q ≠ 0) : zoom Q M Q = Q := by
  unfold zoom
  have : M * Q - (M - 1) * Q = Q := by ring
  rw [this]
  field_simp

/-- **Theorem Z4, the class of a zoom.** `F ↦ F/M` has `trace²/det = (1 + M)²/M
= 4 + (M − 1)²/M`, above 4 whenever `M ≠ 1`: a zoom is a turn. -/
theorem z4_turn_class {M : ℝ} (hM : 0 < M) :
    turnClass 1 0 0 M = 4 + (M - 1) ^ 2 / M := by
  unfold turnClass
  have : M ≠ 0 := ne_of_gt hM
  have hd : (1 : ℝ) * M - 0 * 0 = M := by ring
  rw [hd]
  field_simp
  ring

theorem z4_is_turn {M : ℝ} (hM : 0 < M) (h1 : M ≠ 1) : 4 < turnClass 1 0 0 M := by
  rw [z4_turn_class hM]
  have : 0 < (M - 1) ^ 2 := by positivity
  have : 0 < (M - 1) ^ 2 / M := div_pos this hM
  linarith

/-! ## The two ends of one turn (T3) -/

/-- **T3, the infinite telescope/microscope limit, one way.** Zoom in without end
and every point slides to `n = 0`, where perception meets observation. -/
theorem t3_zoom_in_limit {Q n : ℝ} (hn0 : 0 < n) (hnQ : n < Q) :
    Tendsto (fun M => zoom Q M n) atTop (𝓝 0) := by
  have hden : Tendsto (fun M : ℝ => M * (Q - n) + n) atTop atTop := by
    apply tendsto_atTop_add_const_right
    exact Tendsto.atTop_mul_const (by linarith) tendsto_id
  have : (fun M => zoom Q M n) = fun M => (Q * n) / (M * (Q - n) + n) := by
    funext M; unfold zoom; ring_nf
  rw [this]
  exact tendsto_const_nhds.div_atTop hden

/-- **T3, the other way.** Zoom out without end (`M → 0`) and every point slides
to `n = Q`, the hole. -/
theorem t3_zoom_out_limit {Q n : ℝ} (hn0 : 0 < n) :
    Tendsto (fun M => zoom Q M n) (𝓝 0) (𝓝 Q) := by
  have hn : n ≠ 0 := ne_of_gt hn0
  have hc : ContinuousAt (fun M => zoom Q M n) 0 := by
    unfold zoom
    apply ContinuousAt.div continuousAt_const (by fun_prop)
    simp [hn]
  have h0 : zoom Q 0 n = Q := by simp [zoom, hn]
  have := hc.tendsto
  rwa [h0] at this

/-! ## Theorem Z1: zoom is IP moved to 1/M -/

/-- **Theorem Z1.** An object of size `y` at distance `d`, magnified `M` times,
looks exactly as it would from distance `d/M`. -/
theorem z1_zoom_is_ip_moved {M y d : ℝ} (hM : M ≠ 0) :
    M * y / d = y / (d / M) := by
  rw [div_div_eq_mul_div]
  ring

/-- **Z3, the lags.** The lag at the moved IP plus the lag the zoom removes is
the whole light-travel lag. -/
theorem z3_lags (μ d c : ℝ) : μ * d / c + (1 - μ) * d / c = d / c := by
  ring

/-! ## One-way light (Theorems 20.1, 21.1, 23.3) -/

/-- **Theorem 20.1.** Split the round trip at `ε`: out at `c/(2ε)`, back at
`c/(2(1 − ε))`. The ratio of the speeds is the mirror line... -/
theorem thm_20_1_ratio {c ε : ℝ} (hc : c ≠ 0) (h0 : ε ≠ 0) (h1 : 1 - ε ≠ 0) :
    (c / (2 * (1 - ε))) / (c / (2 * ε)) = ε / (1 - ε) := by
  field_simp

/-- ... and the round trip is `2L/c` for every split. -/
theorem thm_20_1_round_trip {c ε L : ℝ} (hc : c ≠ 0) (h0 : ε ≠ 0) (h1 : 1 - ε ≠ 0) :
    L / (c / (2 * ε)) + L / (c / (2 * (1 - ε))) = 2 * L / c := by
  field_simp
  ring

/-- With `ε = n/Q` the speed ratio is exactly `F(n)`. -/
theorem thm_20_1_is_F {Q n : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0) :
    (n / Q) / (1 - n / Q) = F Q n :=
  (prop_4_1_sigma hQ hn).symm

/-- **Theorem 21.1, Time for space.** With `ε = sin²(θ/2)`, `F = tan²(θ/2)`. -/
theorem thm_21_1_tan {θ : ℝ} (hc : cos (θ / 2) ≠ 0) :
    sin (θ / 2) ^ 2 / (1 - sin (θ / 2) ^ 2) = tan (θ / 2) ^ 2 := by
  rw [← cos_sq', tan_eq_sin_div_cos, div_pow]

/-- ... and the incoming time stretched by `1 + F` is the round trip `T`. -/
theorem thm_21_1_conserved {ε T : ℝ} (h : 1 - ε ≠ 0) :
    (1 - ε) * T * (1 + ε / (1 - ε)) = T := by
  field_simp
  ring

/-- **Theorem 23.3, The pair is a 0.** The two partners multiply to 1 and their
logs sum to 0. -/
theorem thm_23_3_pair {Q n : ℝ} (h0 : 0 < n) (hQ : n < Q) :
    F Q n * F Q (Q - n) = 1 ∧ Real.log (F Q n) + Real.log (F Q (Q - n)) = 0 := by
  have hpos : 0 < F Q n := div_pos h0 (by linarith)
  have hmul : F Q n * F Q (Q - n) = 1 := by
    rw [prop_4_1_mirror]; field_simp
  refine ⟨hmul, ?_⟩
  rw [← Real.log_mul (ne_of_gt hpos) (by rw [prop_4_1_mirror]; positivity), hmul, Real.log_one]

theorem thm_23_3_times (ε T : ℝ) : (1 - ε) * T + ε * T = T := by ring

/-- **Z6, Two-observer lag.** `n(Q − n)/(cQ) = (Q/c)·F/(1 + F)²`. -/
theorem z6_lag {Q n c : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0) (hc : c ≠ 0) :
    n * (Q - n) / (c * Q) = (Q / c) * F Q n / (1 + F Q n) ^ 2 := by
  unfold F
  have h : 1 + n / (Q - n) = Q / (Q - n) := by field_simp; ring
  rw [h]
  field_simp

/-- ... and it is the same seen from either end: `L(F) = L(1/F)`. -/
theorem z6_symmetric {F' : ℝ} (h : F' ≠ 0) (h1 : 1 + F' ≠ 0) :
    F' / (1 + F') ^ 2 = (1 / F') / (1 + 1 / F') ^ 2 := by
  have h2 : F' + 1 ≠ 0 := by rwa [add_comm]
  field_simp
  ring

/-! ## Theorem 5.1: the mirror line is the stereographic chart -/

/-- **Theorem 5.1.** A ball of diameter `Q` sits on you, the hole at its top.
Take the point of the ball at height `n` and project it from the hole onto your
ground. Its distance `d` obeys `(d/Q)² = n/(Q − n) = F(n)`. Here `x` is the
point's horizontal offset (cross-section through the axis). -/
theorem thm_5_1_stereographic {Q n x d : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0)
    (on_ball : x ^ 2 + (n - Q / 2) ^ 2 = (Q / 2) ^ 2)
    (projected : d = x * Q / (Q - n)) :
    (d / Q) ^ 2 = F Q n := by
  have hx : x ^ 2 = n * (Q - n) := by linarith [on_ball]
  unfold F
  rw [projected, div_div, div_pow, mul_pow, hx]
  field_simp

/-- **Theorem 5.1, scale.** The chart's scale `Ω = Q²/(Q² + d²) = 1/(1 + F)`. -/
theorem thm_5_1_scale {Q d : ℝ} (hQ : Q ≠ 0) :
    Q ^ 2 / (Q ^ 2 + d ^ 2) = 1 / (1 + (d / Q) ^ 2) := by
  have : Q ^ 2 + d ^ 2 ≠ 0 := by positivity
  field_simp

/-! ## The mirror and your face -/

/-- **Size on the glass.** Your eye at height `e`, a distance `a` from the glass;
your twin stands `a` behind it. The ray from your eye to the twin's point at
height `y` crosses the glass at height `(e + y)/2`. -/
theorem glass_crossing (a e y : ℝ) (ha : a ≠ 0) :
    e + (y - e) * (a / (2 * a)) = (e + y) / 2 := by
  field_simp
  ring

/-- So a face from chin `y₁` to crown `y₂` leaves a trace exactly half its height,
whatever the distance `a`. -/
theorem mirror_half_size (a e y₁ y₂ : ℝ) (ha : a ≠ 0) :
    (e + (y₂ - e) * (a / (2 * a))) - (e + (y₁ - e) * (a / (2 * a))) = (y₂ - y₁) / 2 := by
  rw [glass_crossing a e y₂ ha, glass_crossing a e y₁ ha]
  ring

/-- The general form `h_glass/h = a/(a + d)`: one half when `d = a`. -/
theorem mirror_ratio_half {a : ℝ} (ha : a ≠ 0) : a / (a + a) = 1 / 2 := by
  field_simp
  ring

/-! ## Two observers (N2) -/

/-- **N2.** The map between two observers turns about the event `X` by `k`.
Its only finite fixed point is the event. -/
theorem n2_fixed_point {X k z : ℂ} (hk : k ≠ 1) : X + k * (z - X) = z ↔ z = X := by
  constructor
  · intro h
    have : (k - 1) * (z - X) = 0 := by linear_combination h
    rcases mul_eq_zero.mp this with h1 | h1
    · exact absurd (sub_eq_zero.mp h1) hk
    · exact sub_eq_zero.mp h1
  · rintro rfl; ring

/-- **N2.** The event is the midpoint of the two observers only when `k = −1`. -/
theorem n2_midpoint {A B X : ℂ} (hA : A ≠ X) :
    X = (A + B) / 2 ↔ (B - X) / (A - X) = -1 := by
  have h : A - X ≠ 0 := sub_ne_zero.mpr hA
  rw [div_eq_iff h]
  constructor
  · intro h'; rw [h']; ring
  · intro h'; linear_combination (-1 / 2 : ℂ) * h'

/-! ## Prop 8.2: when Q can be read -/

/-- On a whole-step line the smallest nonzero ratio is `F(1) = 1/(Q − 1)`... -/
theorem prop_8_2_min (Q : ℝ) : F Q 1 = 1 / (Q - 1) := by
  simp [F]

/-- ... so `Q` can be read back from it: `Q = 1 + 1/F_min`. -/
theorem prop_8_2_read {Q : ℝ} (h : Q - 1 ≠ 0) : Q = 1 + 1 / F Q 1 := by
  rw [prop_8_2_min, one_div_one_div]
  ring

/-! ## The microscope's edge (T4) -/

/-- **T4.** The probe's own cycle `t_C = ħ/(mc²)` and its horizon `t_S = 2Gm/c³`
meet at `√(t_C·t_S/2) = √(ħG/c⁵)`: the mass cancels, so the edge is the same for
any probe. -/
theorem t4_planck_meeting {ħ G m c : ℝ} (hm : m ≠ 0) (hc : c ≠ 0) :
    Real.sqrt ((ħ / (m * c ^ 2)) * (2 * G * m / c ^ 3) / 2) = Real.sqrt (ħ * G / c ^ 5) := by
  congr 1
  field_simp

/-- **Red and blue shift.** The mirror line is the Doppler factor squared,
`(1 + β)/(1 − β)`, for a motion `β = 2n/Q − 1`: `n = Q/2` is at rest, the two
ends are `−c` and `+c`, at any `Q`. -/
theorem doppler_form {Q n : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0) :
    (1 + (2 * n / Q - 1)) / (1 - (2 * n / Q - 1)) = F Q n := by
  unfold F
  have h : 1 - (2 * n / Q - 1) = 2 * (Q - n) / Q := by field_simp; ring
  rw [h]
  field_simp
  ring

/-- **Map distance is the Doppler factor.** On the stereographic map, the squared
distance `(d/Q)²` equals the relativistic Doppler ratio `(1+β)/(1−β)` with
`β = 2n/Q − 1`, so `d/Q` itself is the Doppler factor `√((1+β)/(1−β))`. -/
theorem map_distance_is_doppler {Q n x d : ℝ} (hQ : Q ≠ 0) (hn : Q - n ≠ 0)
    (on_ball : x ^ 2 + (n - Q / 2) ^ 2 = (Q / 2) ^ 2)
    (projected : d = x * Q / (Q - n)) :
    (d / Q) ^ 2 = (1 + (2 * n / Q - 1)) / (1 - (2 * n / Q - 1)) := by
  rw [thm_5_1_stereographic hQ hn on_ball projected, doppler_form hQ hn]

end PerceptionInversion
