import Mathlib

/-!
# Ramanujan degree 7: the circle construction, checked by Lean

Circle centre `O = (0,0)`, radius `a`, diameter from `A = (−a, 0)` to `P = (a, 0)`.
`Q` on `PO` with `PQ = PO/4`, so `Q = (3a/4, 0)`. The perpendicular at `Q` meets the
circle at `B* = (3a/4, √7·a/4)`. `F` is the midpoint of `O` and `B*`:
`F = (3a/8, √7·a/8)`. For an angle `ν`, `B = (a cos ν, a sin ν)` and `T = (a cos ν, 0)`.
`R` is placed on the circle so that `PR·PF = 4·PB·TF`.

Claim: the angle `∠PAR = 2μ` satisfies Ramanujan's Entry 19(xi),
`cos(2μ) = (2 cos ν − 1)·√(4 cos ν − 3)`.

All distances are compared as squares, so no square roots are taken on trust.
-/

namespace Degree7

open Real

/-- Squared distance between two points of the plane. -/
def d2 (x₁ y₁ x₂ y₂ : ℝ) : ℝ := (x₁ - x₂) ^ 2 + (y₁ - y₂) ^ 2

/-! ## The fixed point F -/

/-- `B*` is on the circle: `(3a/4)² + (√7·a/4)² = a²`. -/
theorem bstar_on_circle (a : ℝ) : d2 (3 * a / 4) (√7 * a / 4) 0 0 = a ^ 2 := by
  unfold d2
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-- **PF = a/√2**, as squares: `PF² = a²/2`. -/
theorem pf_sq (a : ℝ) : d2 a 0 (3 * a / 8) (√7 * a / 8) = a ^ 2 / 2 := by
  unfold d2
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-- **OF = a/2**. -/
theorem of_sq (a : ℝ) : d2 0 0 (3 * a / 8) (√7 * a / 8) = a ^ 2 / 4 := by
  unfold d2
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-- **AF = 2·PF**, as squares: `AF² = 4·PF²`. -/
theorem af_twice_pf (a : ℝ) :
    d2 (-a) 0 (3 * a / 8) (√7 * a / 8) = 4 * d2 a 0 (3 * a / 8) (√7 * a / 8) := by
  unfold d2
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-- **cos ∠AFP = −3/4**: the dot product `FA·FP` is `−3/4` of `|FA|·|FP| = a²`. -/
theorem cos_afp (a : ℝ) :
    ((-a) - 3 * a / 8) * (a - 3 * a / 8) + (0 - √7 * a / 8) * (0 - √7 * a / 8) = -3 / 4 * a ^ 2 := by
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-! ## The construction -/

/-- `PB² = 2a²(1 − cos ν)`. -/
theorem pb_sq (a c s : ℝ) (hcs : c ^ 2 + s ^ 2 = 1) : d2 a 0 (a * c) (a * s) = 2 * a ^ 2 * (1 - c) := by
  unfold d2
  have : (a - a * c) ^ 2 + (0 - a * s) ^ 2 = a ^ 2 * (1 - 2 * c + (c ^ 2 + s ^ 2)) := by ring
  rw [this, hcs]
  ring

/-- `TF² = a²(4c² − 3c + 1)/4`, with `c = cos ν`. -/
theorem tf_sq (a c : ℝ) : d2 (a * c) 0 (3 * a / 8) (√7 * a / 8) = a ^ 2 * (4 * c ^ 2 - 3 * c + 1) / 4 := by
  unfold d2
  have h : √7 ^ 2 = 7 := sq_sqrt (by norm_num)
  nlinarith [h]

/-- **The one proportion.** `PR·PF = 4·PB·TF` gives `PR² = 16·PB²·TF²/PF²
= 16a²(1 − c)(4c² − 3c + 1)`. -/
theorem pr_sq (a c s : ℝ) (ha : a ≠ 0) (hcs : c ^ 2 + s ^ 2 = 1) :
    16 * d2 a 0 (a * c) (a * s) * d2 (a * c) 0 (3 * a / 8) (√7 * a / 8) / d2 a 0 (3 * a / 8) (√7 * a / 8)
      = 16 * a ^ 2 * ((1 - c) * (4 * c ^ 2 - 3 * c + 1)) := by
  rw [pb_sq a c s hcs, tf_sq, pf_sq]
  field_simp
  ring

/-- A chord from `P` seen from `A` at angle `θ` has `PR² = 4a² sin²θ`
(`R` at angle `2θ` round the centre). -/
theorem chord (a θ : ℝ) : d2 a 0 (a * cos (2 * θ)) (a * sin (2 * θ)) = 4 * a ^ 2 * sin θ ^ 2 := by
  unfold d2
  have h1 : cos (2 * θ) = 1 - 2 * sin θ ^ 2 := by rw [cos_two_mul, cos_sq']; ring
  have : (a - a * cos (2 * θ)) ^ 2 + (0 - a * sin (2 * θ)) ^ 2
      = a ^ 2 * (1 - 2 * cos (2 * θ) + (sin (2 * θ) ^ 2 + cos (2 * θ) ^ 2)) := by ring
  rw [this, sin_sq_add_cos_sq, h1]
  ring

/-- **Entry 19(xi).** If the construction puts `R` so that `∠PAR = 2μ`, then
`cos²(2μ) = (2c − 1)²(4c − 3)`: the square of Ramanujan's
`cos 2μ = (2 cos ν − 1)√(4 cos ν − 3)`. -/
theorem entry_19_xi (a c s μ : ℝ) (ha : a ≠ 0) (hcs : c ^ 2 + s ^ 2 = 1)
    (hR : d2 a 0 (a * cos (2 * (2 * μ))) (a * sin (2 * (2 * μ)))
        = 16 * d2 a 0 (a * c) (a * s) * d2 (a * c) 0 (3 * a / 8) (√7 * a / 8)
            / d2 a 0 (3 * a / 8) (√7 * a / 8)) :
    cos (2 * μ) ^ 2 = (2 * c - 1) ^ 2 * (4 * c - 3) := by
  rw [chord, pr_sq a c s ha hcs] at hR
  have ha2 : a ^ 2 ≠ 0 := pow_ne_zero 2 ha
  have hs : sin (2 * μ) ^ 2 = 4 * ((1 - c) * (4 * c ^ 2 - 3 * c + 1)) := by
    have := hR
    field_simp at this
    linarith
  have := sin_sq_add_cos_sq (2 * μ)
  nlinarith [hs, this]

/-- ... and with the sign: where `2μ` is at most a right angle (`cos 2μ ≥ 0`) and
`c ≥ 1/2`, `cos 2μ = (2c − 1)√(4c − 3)` exactly. -/
theorem entry_19_xi_exact (a c s μ : ℝ) (ha : a ≠ 0) (hcs : c ^ 2 + s ^ 2 = 1)
    (hc : 3 / 4 ≤ c) (hpos : 0 ≤ cos (2 * μ))
    (hR : d2 a 0 (a * cos (2 * (2 * μ))) (a * sin (2 * (2 * μ)))
        = 16 * d2 a 0 (a * c) (a * s) * d2 (a * c) 0 (3 * a / 8) (√7 * a / 8)
            / d2 a 0 (3 * a / 8) (√7 * a / 8)) :
    cos (2 * μ) = (2 * c - 1) * √(4 * c - 3) := by
  have hsq := entry_19_xi a c s μ ha hcs hR
  have h1 : 0 ≤ 2 * c - 1 := by linarith
  have h2 : 0 ≤ 4 * c - 3 := by linarith
  have hr : ((2 * c - 1) * √(4 * c - 3)) ^ 2 = (2 * c - 1) ^ 2 * (4 * c - 3) := by
    rw [mul_pow, sq_sqrt h2]
  have hnn : 0 ≤ (2 * c - 1) * √(4 * c - 3) := mul_nonneg h1 (sqrt_nonneg _)
  rw [← hr] at hsq
  exact (pow_left_inj₀ hpos hnn two_ne_zero).1 hsq

/-- The dial only works where the root is real: `4 cos ν − 3 ≥ 0`, i.e. `cos ν ≥ 3/4`
(`ν ≤ arccos(3/4) ≈ 41.41°`). -/
theorem dial_limit (c : ℝ) : 0 ≤ 4 * c - 3 ↔ 3 / 4 ≤ c := by
  constructor <;> intro h <;> linarith

/-! ## Why −7 -/

/-- **Discriminant −7.** The factor `4c² − 3c + 1` in `sin²(2μ) = 4(1 − c)(4c² − 3c + 1)`
has discriminant exactly `−7`... -/
theorem discriminant_neg_seven : discrim (4 : ℝ) (-3) 1 = -7 := by
  unfold discrim; norm_num

/-- ... so it never vanishes and never changes sign for any real angle: it has no real
factorization. -/
theorem factor_pos (c : ℝ) : 0 < 4 * c ^ 2 - 3 * c + 1 := by
  nlinarith [sq_nonneg (8 * c - 3)]

end Degree7
