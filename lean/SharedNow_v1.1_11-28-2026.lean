/-
Shared now, the construction of Turaq Rayn-McLean (tUrUq), as he accepted it on 11-28-2026.

ONE shared system: "its a shared system not two individual systems overlapping. its shared reality,
not cocurrent individual realities". One circle of one (diameter 1 lss) holds the stationary
observer O = (0,0,0) and the observer/operator O' = (1,0,0) at the two ends of its diameter; one
doughnut, `T p = (x²+y²+z²)² − (x²+z²)` (zero on the doughnut, positive outside).
"the now is a focal point that only observer and its spheres can comprehend. it is a timeless now".

Standard component shapes credited: horn torus, regular tetrahedron, rotation about an edge by
arccos(1/3), the integer recurrence behind Chebyshev T_k(1/3). The structure and its reading are his.

Coordinates: plain triples of reals with an explicit squared distance `d2`; `dist = √d2`.
-/
import Mathlib

namespace SharedNow

/-- A point of 3d spacetime around the diameter of now. -/
@[ext] structure Pt where
  x : ℝ
  y : ℝ
  z : ℝ

/-- Squared distance. -/
def d2 (p q : Pt) : ℝ := (p.x - q.x) ^ 2 + (p.y - q.y) ^ 2 + (p.z - q.z) ^ 2
/-- Distance in lss. -/
noncomputable def dist (p q : Pt) : ℝ := Real.sqrt (d2 p q)

/-- The doughnut: "a singulare now composed of the doughnut shape overlap". Zero on it, > 0 outside. -/
def T (p : Pt) : ℝ := (p.x ^ 2 + p.y ^ 2 + p.z ^ 2) ^ 2 - (p.x ^ 2 + p.z ^ 2)

/-- The observer (stationary), the doughnut's focal point. -/
def O : Pt := ⟨0, 0, 0⟩
/-- The observer/operator, 1 lss away: "the diameter line between observer (stationary) and observer/operator". -/
def O' : Pt := ⟨1, 0, 0⟩
/-- The silent observer in the future, P+. -/
noncomputable def Pp : Pt := ⟨1 / 2, 0, Real.sqrt 3 / 2⟩
/-- The past position, P−. -/
noncomputable def Pm : Pt := ⟨1 / 2, 0, -(Real.sqrt 3 / 2)⟩
/-- The hidden observer above the axis: "the hidden observer/operator is something that exist as a
potential position due to the necessity of two being 3d possibilities". -/
noncomputable def H : Pt := ⟨1 / 2, Real.sqrt 6 / 3, Real.sqrt 3 / 6⟩
/-- The hidden observer below (the mirror third). -/
noncomputable def Hm : Pt := ⟨1 / 2, -(Real.sqrt 6 / 3), Real.sqrt 3 / 6⟩

lemma s2 : Real.sqrt 2 ^ 2 = 2 := Real.sq_sqrt (by norm_num)
lemma s3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
lemma s6 : Real.sqrt 6 = Real.sqrt 2 * Real.sqrt 3 := by
  rw [← Real.sqrt_mul (by norm_num)]; norm_num

lemma dist_of_d2 {p q : Pt} {r : ℝ} (h : d2 p q = r ^ 2) (hr : 0 ≤ r) : dist p q = r := by
  rw [dist, h, Real.sqrt_sq hr]

/-! ## 1. The doughnut and its focal point -/

/-- **doughnut_focal.** O and O' are on the one doughnut, 1 lss apart (the now is the diameter);
cut by the iris plane x = 0 ("iris plane. and axis. its both") the doughnut is exactly the two
circles of one y² + (z ∓ 1/2)² = 1/4 (future and past), and these touch only at the observer O. -/
theorem doughnut_focal :
    T O = 0 ∧ T O' = 0 ∧ dist O O' = 1 ∧
    (∀ y z : ℝ, T ⟨0, y, z⟩ = 0 ↔
        (y ^ 2 + (z - 1 / 2) ^ 2 = 1 / 4 ∨ y ^ 2 + (z + 1 / 2) ^ 2 = 1 / 4)) ∧
    (∀ y z : ℝ, (y ^ 2 + (z - 1 / 2) ^ 2 = 1 / 4 ∧ y ^ 2 + (z + 1 / 2) ^ 2 = 1 / 4) ↔
        (⟨0, y, z⟩ : Pt) = O) := by
  refine ⟨by simp [T, O], by simp [T, O'], dist_of_d2 (by simp [d2, O, O']) zero_le_one, ?_, ?_⟩
  · intro y z
    have : T ⟨0, y, z⟩ = (y ^ 2 + (z - 1 / 2) ^ 2 - 1 / 4) * (y ^ 2 + (z + 1 / 2) ^ 2 - 1 / 4) := by
      simp only [T]; ring
    rw [this, mul_eq_zero, sub_eq_zero, sub_eq_zero]
  · intro y z
    constructor
    · rintro ⟨h1, h2⟩
      have hz : z = 0 := by nlinarith
      subst hz
      have hy : y = 0 := by nlinarith
      subst hy; rfl
    · intro h
      simp only [O, Pt.mk.injEq] at h
      obtain ⟨-, rfl, rfl⟩ := h
      norm_num

/-! ## 2. The operator's past and future path -/

/-- **operator_path.** "from the diameter line of 1 lss we can project the 2cd observer into past and
future by the 1 lss they are apart": every swung operator (cos a, 0, sin a) is on the doughnut
(its outer reach) and 1 lss from the observer. -/
theorem operator_path (a : ℝ) :
    T ⟨Real.cos a, 0, Real.sin a⟩ = 0 ∧ dist ⟨Real.cos a, 0, Real.sin a⟩ O = 1 := by
  have h := Real.cos_sq_add_sin_sq a
  refine ⟨?_, dist_of_d2 ?_ zero_le_one⟩
  · simp only [T]; rw [show Real.cos a ^ 2 + 0 ^ 2 + Real.sin a ^ 2 = 1 by linarith]; linarith
  · simp only [d2, O]; linarith

/-! ## 3. The silent positions -/

/-- **silent_positions.** "one observer sees the other as operator and vice versa so the overlap of
the two 2pi=C circles is where the now must be": P+ and P− are on the doughnut, 1 lss from both O
and O', and in the swing plane y = 0 the overlap of the two C = 2π reach circles is exactly {P+, P−}. -/
theorem silent_positions :
    T Pp = 0 ∧ T Pm = 0 ∧ dist Pp O = 1 ∧ dist Pp O' = 1 ∧ dist Pm O = 1 ∧ dist Pm O' = 1 ∧
    (∀ p : Pt, p.y = 0 → (d2 p O = 1 ∧ d2 p O' = 1 ↔ p = Pp ∨ p = Pm)) := by
  have h3 := s3
  refine ⟨?_, ?_, dist_of_d2 ?_ zero_le_one, dist_of_d2 ?_ zero_le_one,
    dist_of_d2 ?_ zero_le_one, dist_of_d2 ?_ zero_le_one, ?_⟩
  all_goals try (simp only [T, d2, Pp, Pm, O, O']; nlinarith [h3])
  rintro ⟨x, y, z⟩ (hy : y = 0)
  subst hy
  simp only [d2, O, O']
  constructor
  · rintro ⟨h1, h2⟩
    have hx : x = 1 / 2 := by nlinarith
    subst hx
    have hz : z * z = (Real.sqrt 3 / 2) * (Real.sqrt 3 / 2) := by nlinarith
    rcases mul_self_eq_mul_self_iff.mp hz with h | h
    · left; simp [Pp, h]
    · right; simp [Pm, h]
  · rintro (h | h) <;> simp only [Pp, Pm, Pt.mk.injEq] at h <;> obtain ⟨rfl, -, rfl⟩ := h <;>
      constructor <;> nlinarith [h3]

/-! ## 4. The hidden third -/

/-- **hidden_third.** The hidden observer H is 1 lss from O, O' and P+, and outside the doughnut:
T H = 2/3 > 0. "with the sphere skewed to any one position the other two are out of the perception
sphere". -/
theorem hidden_third :
    dist H O = 1 ∧ dist H O' = 1 ∧ dist H Pp = 1 ∧ T H = 2 / 3 ∧ 0 < T H := by
  have h2 := s2; have h3 := s3; have h6 : Real.sqrt 6 ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  have hT : T H = 2 / 3 := by simp only [T, H]; nlinarith [h3, h6]
  refine ⟨dist_of_d2 ?_ zero_le_one, dist_of_d2 ?_ zero_le_one, dist_of_d2 ?_ zero_le_one, hT,
    by rw [hT]; norm_num⟩ <;> simp only [d2, H, O, O', Pp] <;> nlinarith [h3, h6]

/-! ## 5. The tick -/

/-- cos θ of the tick. -/
noncomputable def c : ℝ := 1 / 3
/-- sin θ of the tick. -/
noncomputable def s : ℝ := 2 * Real.sqrt 2 / 3

/-- **The tick R**: the right-handed turn about the now axis (the x-axis, from O to O') by θ with
cos θ = 1/3, sin θ = 2√2/3. As a matrix: [[1,0,0],[0,c,−s],[0,s,c]].
"yes the right handed ness of time is showing exactly as I postulated it would". -/
noncomputable def R (p : Pt) : Pt := ⟨p.x, c * p.y - s * p.z, s * p.y + c * p.z⟩
/-- The reverse tick R⁻¹: matrix [[1,0,0],[0,c,s],[0,−s,c]]. -/
noncomputable def Rinv (p : Pt) : Pt := ⟨p.x, c * p.y + s * p.z, -(s * p.y) + c * p.z⟩

lemma cs : c ^ 2 + s ^ 2 = 1 := by simp only [c, s]; nlinarith [s2]

theorem R_Rinv (p : Pt) : R (Rinv p) = p ∧ Rinv (R p) = p := by
  have := cs
  refine ⟨?_, ?_⟩ <;> ext <;> simp only [R, Rinv]
  · linear_combination p.y * this
  · linear_combination p.z * this
  · linear_combination p.y * this
  · linear_combination p.z * this

/-- **tick.** R fixes the observer and the observer/operator (the whole now line), lifts the
hidden observer onto the silent observer P+ ("it is then what my theory calls the silent
observer, it is no longer hidden"), and sends P+ on to the hidden observer below. -/
theorem tick : R O = O ∧ R O' = O' ∧ R H = Pp ∧ R Pp = Hm := by
  have h2 := s2; have h3 := s3; have h6 := s6
  refine ⟨by ext <;> simp [R, O], by ext <;> simp [R, O'], ?_, ?_⟩
  · ext <;> simp only [R, H, Pp, c, s, h6] <;> ring_nf <;> simp only [h2] <;> ring
  · ext <;> simp only [R, Hm, Pp, c, s, h6] <;> ring

/-! ## 6. The tick never returns -/

/-- Integer pair (a_k, b_k) with (1 + 2√2 i)^k = a_k + b_k √2 i, so cos kθ = a_k / 3^k. -/
def ab : ℕ → ℤ × ℤ
  | 0 => (1, 0)
  | n + 1 => ((ab n).1 - 4 * (ab n).2, 2 * (ab n).1 + (ab n).2)

/-- The k-th tick from the silent observer. -/
lemma Riter (k : ℕ) :
    R^[k] Pp = ⟨1 / 2, -(Real.sqrt 3 / 2 * Real.sqrt 2 * ((ab k).2 : ℝ) / 3 ^ k),
      Real.sqrt 3 / 2 * ((ab k).1 : ℝ) / 3 ^ k⟩ := by
  induction k with
  | zero => simp [Pp, ab]
  | succ n ih =>
    rw [Function.iterate_succ_apply', ih]
    have h2 := s2
    ext <;> simp only [R, ab, c, s, pow_succ] <;> push_cast <;> field_simp <;> ring_nf <;>
      rw [h2] <;> ring

/-- Mod 3: a_k is never divisible by 3 for k ≥ 1 (a_k ≡ 2^(k−1), b_k ≡ −a_k). -/
lemma ab_mod3 (k : ℕ) : ((ab (k + 1)).1 : ZMod 3) ≠ 0 ∧
    ((ab (k + 1)).1 : ZMod 3) + ((ab (k + 1)).2 : ZMod 3) = 0 := by
  induction k with
  | zero => simp [ab]; decide
  | succ n ih =>
    have key : ∀ a b : ZMod 3, a ≠ 0 → a + b = 0 → a - 4 * b ≠ 0 ∧ (a - 4 * b) + (2 * a + b) = 0 := by
      decide
    rw [ab]; push_cast
    exact key _ _ ih.1 ih.2

/-- The tick height: |a_k| ≠ 3^k for k ≥ 1, i.e. cos kθ ≠ ±1 (as a_k² ≠ 9^k). -/
lemma a_sq_ne (k : ℕ) (hk : 1 ≤ k) : (ab k).1 ^ 2 ≠ 9 ^ k := by
  obtain ⟨n, rfl⟩ : ∃ n, k = n + 1 := ⟨k - 1, by omega⟩
  intro h
  have h' := congrArg (fun t : ℤ => (t : ZMod 3)) h
  push_cast at h'
  have h9 : (9 : ZMod 3) = 0 := by decide
  rw [h9, zero_pow (by omega)] at h'
  exact (ab_mod3 n).1 (pow_eq_zero_iff (by norm_num) |>.mp h')

/-- **cos_tick_ne_pm_one.** The tick's cosine after k ticks, cos kθ = a_k / 3^k (read off `Riter`:
height z = (√3/2) cos kθ), is never ±1 for k ≥ 1: the tick never returns. -/
theorem cos_tick_ne_pm_one (k : ℕ) (hk : 1 ≤ k) :
    ((ab k).1 : ℝ) / 3 ^ k ≠ 1 ∧ ((ab k).1 : ℝ) / 3 ^ k ≠ -1 := by
  have hp : (3 : ℝ) ^ k ≠ 0 := by positivity
  have key : ((ab k).1 : ℝ) ^ 2 ≠ 9 ^ k := by
    intro h; exact a_sq_ne k hk (by exact_mod_cast h)
  have h9 : (9 : ℝ) ^ k = ((3 : ℝ) ^ k) ^ 2 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
  constructor <;> intro h <;> apply key <;> rw [h9] <;> field_simp at h <;> rw [h] <;> ring

/-- R keeps the squared reach from O. -/
lemma d2O_R (p : Pt) : d2 (R p) O = d2 p O := by
  have := cs; simp only [d2, R, O]; linear_combination (p.y ^ 2 + p.z ^ 2) * this

lemma T_eq (p : Pt) (hx : p.x = 1 / 2) (hr : d2 p O = 1) : T p = 3 / 4 - p.z ^ 2 := by
  simp only [d2, O, sub_zero] at hr; simp only [T]; rw [hr, hx]; ring

/-- The tick positions, k ∈ ℤ: tick 0 is the silent observer P+, forward ticks are R^[k] P+,
backward ticks are R⁻¹^[k] P+. -/
noncomputable def tickPos : ℤ → Pt
  | Int.ofNat k => R^[k] Pp
  | Int.negSucc k => Rinv^[k + 1] Pp

/-- The swing-plane mirror ("mirrors always show a facing change"): y ↦ −y. -/
def M (p : Pt) : Pt := ⟨p.x, -p.y, p.z⟩

lemma semiconj : Function.Semiconj M R Rinv := by
  intro p; ext <;> simp [M, R, Rinv]; ring

lemma M_Pp : M Pp = Pp := by ext <;> simp [M, Pp]

lemma T_M (p : Pt) : T (M p) = T p := by simp [T, M]

lemma tickPos_neg_succ (k : ℕ) : tickPos (Int.negSucc k) = M (R^[k + 1] Pp) := by
  simp only [tickPos]; rw [(semiconj.iterate_right (k + 1)) Pp, M_Pp]

/-- **tick_never_returns.** For every k ≥ 1, cos kθ ≠ ±1 (cos θ = 1/3): the forward tick k is
never on the doughnut. -/
theorem tick_never_returns (k : ℕ) (hk : 1 ≤ k) : T (R^[k] Pp) ≠ 0 := by
  have hr : d2 (R^[k] Pp) O = 1 := by
    rw [show d2 (R^[k] Pp) O = d2 Pp O from ?_]
    · simp only [d2, Pp, O]; nlinarith [s3]
    · induction k with
      | zero => rfl
      | succ n ih =>
        rw [Function.iterate_succ_apply', d2O_R]
        rcases Nat.eq_zero_or_pos n with rfl | hn
        · rfl
        · exact ih hn
  rw [T_eq _ (by rw [Riter]) hr, Riter]
  simp only
  intro h
  have h3 := s3
  have hp : (3 : ℝ) ^ k ≠ 0 := by positivity
  have : ((ab k).1 : ℝ) ^ 2 = 9 ^ k := by
    rw [div_pow, mul_pow, div_pow, h3] at h
    have h9 : (9 : ℝ) ^ k = ((3 : ℝ) ^ k) ^ 2 := by rw [← pow_mul, mul_comm, pow_mul]; norm_num
    rw [h9]; field_simp at h; linarith
  exact a_sq_ne k hk (by exact_mod_cast this)

/-- **silent_only_tick.** Of all tick positions k ∈ ℤ, the silent observer P+ (k = 0) is the only
one on the one doughnut. -/
theorem silent_only_tick (k : ℤ) : T (tickPos k) = 0 ↔ k = 0 := by
  constructor
  · intro h
    rcases k with k | k
    · rcases Nat.eq_zero_or_pos k with rfl | hk
      · rfl
      · exact absurd h (tick_never_returns k hk)
    · rw [tickPos_neg_succ, T_M] at h
      exact absurd h (tick_never_returns (k + 1) (by omega))
  · rintro rfl; exact (silent_positions).1

/-! ## 7. The mirror is time reversal -/

/-- **mirror_is_time_reversal.** The swing-plane mirror conjugates the tick R to the reverse tick
R⁻¹, sends tick k to tick −k, and fixes the silent observer P+: "they are the same but not percieved
to be the same, exactly as you find perception in a mirror". -/
theorem mirror_is_time_reversal :
    (∀ p, M (R (M p)) = Rinv p) ∧ M Pp = Pp ∧ (∀ k : ℤ, M (tickPos k) = tickPos (-k)) := by
  have MM : ∀ p, M (M p) = p := fun p => by ext <;> simp [M]
  refine ⟨fun p => by rw [semiconj (M p), MM], M_Pp, ?_⟩
  intro k
  rcases k with k | k
  · rcases k with _ | k
    · simp [tickPos, M_Pp]
    · show M (R^[k + 1] Pp) = tickPos (Int.negSucc k)
      rw [tickPos_neg_succ]
  · rw [tickPos_neg_succ, MM]; rfl

/-! ## 8. The focus on the past -/

/-- **focus_past.** "the focus is the past and it skews the other two ... with the sphere skewed to
any one position the other two are out of the perception sphere". From the past focus P−, the
future P+ is at √3 and the hidden H at √2, both beyond the C = 2π perception sphere (radius 1),
while O and O' are at exactly 1; from the future P+, H is at exactly 1. -/
theorem focus_past :
    dist Pm Pp = Real.sqrt 3 ∧ dist Pm H = Real.sqrt 2 ∧ 1 < dist Pm Pp ∧ 1 < dist Pm H ∧
    dist Pm O = 1 ∧ dist Pm O' = 1 ∧ dist Pp H = 1 := by
  have h3 := s3; have h6 : Real.sqrt 6 ^ 2 = 6 := Real.sq_sqrt (by norm_num)
  have e1 : dist Pm Pp = Real.sqrt 3 := by
    rw [dist]; congr 1; simp only [d2, Pm, Pp]; nlinarith
  have e2 : dist Pm H = Real.sqrt 2 := by
    rw [dist]; congr 1; simp only [d2, Pm, H]; nlinarith
  refine ⟨e1, e2, ?_, ?_, ?_, ?_, ?_⟩
  · rw [e1]; exact Real.lt_sqrt (by norm_num) |>.mpr (by norm_num)
  · rw [e2]; exact Real.lt_sqrt (by norm_num) |>.mpr (by norm_num)
  · exact (silent_positions).2.2.2.2.1
  · exact (silent_positions).2.2.2.2.2.1
  · rw [show dist Pp H = dist H Pp by simp only [dist, d2]; ring_nf]; exact (hidden_third).2.2.1

/-! ### Any scale

"it can be scaled to anything". The whole system at size L > 0: every point scaled by L, the doughnut
`TL L p = (x²+y²+z²)² − L²(x²+z²)`. Distances scale by L, the tick commutes with scaling, and the silent
observer is still the only tick on the doughnut. -/

/-- Scale a point by L. -/
def S (L : ℝ) (p : Pt) : Pt := ⟨L * p.x, L * p.y, L * p.z⟩

/-- The one doughnut at size L. -/
def TL (L : ℝ) (p : Pt) : ℝ := (p.x ^ 2 + p.y ^ 2 + p.z ^ 2) ^ 2 - L ^ 2 * (p.x ^ 2 + p.z ^ 2)

lemma TL_S (L : ℝ) (p : Pt) : TL L (S L p) = L ^ 4 * T p := by simp only [TL, S, T]; ring

lemma d2_S (L : ℝ) (p q : Pt) : d2 (S L p) (S L q) = L ^ 2 * d2 p q := by simp only [d2, S]; ring

lemma R_S (L : ℝ) (p : Pt) : R (S L p) = S L (R p) := by ext <;> simp only [R, S] <;> ring

lemma Rinv_S (L : ℝ) (p : Pt) : Rinv (S L p) = S L (Rinv p) := by ext <;> simp only [Rinv, S] <;> ring

lemma Rit_S (L : ℝ) (k : ℕ) (p : Pt) : R^[k] (S L p) = S L (R^[k] p) := by
  induction k generalizing p with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply, Function.iterate_succ_apply, R_S, ih]

lemma Rinvit_S (L : ℝ) (k : ℕ) (p : Pt) : Rinv^[k] (S L p) = S L (Rinv^[k] p) := by
  induction k generalizing p with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply, Function.iterate_succ_apply, Rinv_S, ih]

/-- **any_scale.** At every size L > 0: the scaled tick positions are the tick positions of the scaled
silent observer; every squared distance scales by L²; and the silent observer (k = 0) is the only tick
on the doughnut of size L. -/
theorem any_scale (L : ℝ) (hL : 0 < L) :
    (∀ p q : Pt, d2 (S L p) (S L q) = L ^ 2 * d2 p q) ∧
    (∀ k : ℤ, TL L (S L (tickPos k)) = 0 ↔ k = 0) := by
  refine ⟨d2_S L, fun k => ?_⟩
  rw [TL_S, mul_eq_zero, or_iff_right (pow_ne_zero 4 hL.ne'), silent_only_tick]

end SharedNow

#print axioms SharedNow.doughnut_focal
#print axioms SharedNow.operator_path
#print axioms SharedNow.silent_positions
#print axioms SharedNow.hidden_third
#print axioms SharedNow.tick
#print axioms SharedNow.R_Rinv
#print axioms SharedNow.cos_tick_ne_pm_one
#print axioms SharedNow.tick_never_returns
#print axioms SharedNow.silent_only_tick
#print axioms SharedNow.mirror_is_time_reversal
#print axioms SharedNow.focus_past
#print axioms SharedNow.any_scale
