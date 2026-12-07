import Mathlib

/-!
# Strong-coupling anchor of the 4D finite-volume criterion (11-21-2026)

The analytic part (polymer expansion of log Z for 4D SU(2) Wilson, closedness of
polymers, the 4L area bound for wrapping surfaces, Kotecky-Preiss) is on paper. What is checked
here, with no `sorry` and no new axioms, is the purely numerical/algebraic end of the argument:

* `kp_sum`: the Kotecky-Preiss sum with counts `(eD)^(k-1)` and activities `x^k`, `k ≥ 6`, is the
  geometric series `(eD)^5 x^6 / (1 - eD x)`.
* `kp_numeric`: with `e·20` for `eD`, `g = 0.0088 ≥ e^β − 1` (β = 0.0087), `A = e^{2α} = 1.1025`,
  `ξ = e^{−d} = 0.755`, the KP condition `6 (eD)^5 x^6/(1 − eD x) ≤ (A−1)/(2A) ≤ α` holds,
  where `x = g A / ξ`.
* `delta4_assembly`: if `log Z(L⁴) = L⁴ (F − R L) + W L` with `|R L| ≤ 6 α ξ^{4L} / L` and
  `|W L| ≤ 6 α L³ ξ^{4L}` for `L = n, 2n`, then `Δ4(n) = 16 log Z(n⁴) − log Z((2n)⁴)` satisfies
  `|Δ4(n)| ≤ 288 α n³ ξ^{4n}`.
* `d4_numeric`: `288 · (A−1)/2 · 16³ · ξ^{64} ≤ 2^{−10}` for the constants above (`n* = 16`).
* `strong_coupling_certificate`: the two numeric facts together, and `delta4_le_eta` the
  resulting `Δ4(16) ≤ 2⁻¹⁰` under the paper's two bounds.

`g_le`: `e^β − 1 ≤ 0.0088` for `β = 0.0087`, so the certificate covers every `β ≤ 0.0087`
(the activity bound `|f_p| ≤ e^β − 1` is monotone in β).
-/

noncomputable section
open Real

namespace StrongCoupling

/-- Geometric KP sum: `∑_{k≥6} c^(k-1) x^k = c^5 x^6 / (1 - c x)` for `0 ≤ c x < 1`. -/
theorem kp_sum (c x : ℝ) (hc : 0 ≤ c) (hx : 0 ≤ x) (h : c * x < 1) :
    ∑' k : ℕ, c ^ (k + 5) * x ^ (k + 6) = c ^ 5 * x ^ 6 / (1 - c * x) := by
  have hterm : (fun k : ℕ => c ^ (k + 5) * x ^ (k + 6)) = fun k => (c ^ 5 * x ^ 6) * (c * x) ^ k := by
    funext k; ring
  rw [hterm, tsum_mul_left, tsum_geometric_of_lt_one (mul_nonneg hc hx) h, div_eq_mul_inv]

/-- The constants of the certificate. -/
def A : ℝ := 441 / 400       -- e^{2α}
def ξ : ℝ := 151 / 200       -- e^{−d}
def g : ℝ := 11 / 1250       -- ≥ e^β − 1 at β = 0.0087
def β : ℝ := 87 / 10000

/-- `e^β − 1 ≤ g` at `β = 0.0087` (via `e^β ≤ 1/(1−β)`, valid for `β < 1`). -/
theorem g_le : exp β - 1 ≤ g := by
  have h1 : exp β ≤ 1 / (1 - β) := by
    have hb : β < 1 := by norm_num [β]
    have := Real.add_one_le_exp (-β)
    have hpos : 0 < 1 - β := by linarith
    have h2 : exp β * exp (-β) = 1 := by rw [← exp_add]; simp
    rw [le_div_iff₀ hpos]
    nlinarith [exp_pos β]
  have : (1 : ℝ) / (1 - β) - 1 ≤ g := by norm_num [β, g]
  linarith

/-- KP condition, numeric: `6 (eD)^5 x^6 / (1 − eD x) ≤ (A − 1)/(2A)` with `eD = 20 e`,
`x = g A / ξ`. The left side is increasing in `e`, so `e < 2.7182818286` suffices. -/
theorem kp_numeric :
    6 * (exp 1 * 20) ^ 5 * (g * A / ξ) ^ 6 / (1 - exp 1 * 20 * (g * A / ξ)) ≤ (A - 1) / (2 * A) := by
  set x : ℝ := g * A / ξ with hx
  have hx0 : 0 ≤ x := by rw [hx]; norm_num [g, A, ξ]
  have hE : exp 1 ≤ 2.7182818286 := le_of_lt Real.exp_one_lt_d9
  have hc0 : 0 ≤ exp 1 * 20 := by positivity
  have hc : exp 1 * 20 ≤ 2.7182818286 * 20 := by linarith
  have hden' : 0 < 1 - 2.7182818286 * 20 * x := by rw [hx]; norm_num [g, A, ξ]
  have hden : 0 < 1 - exp 1 * 20 * x := by
    have := mul_le_mul_of_nonneg_right hc hx0; linarith
  have hpow : (exp 1 * 20) ^ 5 ≤ (2.7182818286 * 20) ^ 5 := pow_le_pow_left₀ hc0 hc 5
  rw [div_le_iff₀ hden]
  have hrhs0 : 0 ≤ (A - 1) / (2 * A) := by norm_num [A]
  -- 6 c^5 x^6 + rhs * c * x ≤ 6 C^5 x^6 + rhs * C * x ≤ rhs
  have key : 6 * (2.7182818286 * 20) ^ 5 * x ^ 6 ≤ (A - 1) / (2 * A) * (1 - 2.7182818286 * 20 * x) := by
    rw [hx]; norm_num [g, A, ξ]
  have h6 : 6 * (exp 1 * 20) ^ 5 * x ^ 6 ≤ 6 * (2.7182818286 * 20) ^ 5 * x ^ 6 := by
    have := pow_nonneg hx0 6
    nlinarith
  have h7 : (A - 1) / (2 * A) * (1 - 2.7182818286 * 20 * x) ≤ (A - 1) / (2 * A) * (1 - exp 1 * 20 * x) := by
    apply mul_le_mul_of_nonneg_left _ hrhs0
    have := mul_le_mul_of_nonneg_right hc hx0; linarith
  linarith

/-- Δ4 bound, numeric, at `n* = 16`: `288 · (A−1)/2 · 16³ · ξ^{64} ≤ 2⁻¹⁰`. -/
theorem d4_numeric : 288 * ((A - 1) / 2) * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) ≤ 1 / 1024 := by
  norm_num [A, ξ]

/-- Assembly: the torus log partition function splits as bulk + non-injective correction +
wrapping term; the bulk cancels in Δ4 and the rest is bounded by the two wrapping sums. -/
theorem delta4_assembly (n : ℕ) (hn : 4 ≤ n) (α ξ : ℝ) (hα : 0 ≤ α) (hξ0 : 0 ≤ ξ) (hξ1 : ξ ≤ 1)
    (F R1 R2 W1 W2 lZn lZ2n : ℝ)
    (h1 : lZn = (n : ℝ) ^ 4 * (F - R1) + W1)
    (h2 : lZ2n = (2 * (n : ℝ)) ^ 4 * (F - R2) + W2)
    (hR1 : |R1| * n ≤ 6 * α * ξ ^ (4 * n))
    (hR2 : |R2| * (2 * n) ≤ 6 * α * ξ ^ (4 * (2 * n)))
    (hW1 : |W1| ≤ 6 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n))
    (hW2 : |W2| ≤ 6 * α * (2 * (n : ℝ)) ^ 3 * ξ ^ (4 * (2 * n))) :
    |16 * lZn - lZ2n| ≤ 288 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n) := by
  have hn0 : (0 : ℝ) < n := by exact_mod_cast (show 0 < n by omega)
  have hn3 : (0 : ℝ) ≤ (n : ℝ) ^ 3 := by positivity
  have hξ8 : ξ ^ (4 * (2 * n)) ≤ ξ ^ (4 * n) :=
    pow_le_pow_of_le_one hξ0 hξ1 (by omega)
  have hξn : 0 ≤ ξ ^ (4 * n) := by positivity
  have hξ2n : 0 ≤ ξ ^ (4 * (2 * n)) := by positivity
  have hid : 16 * lZn - lZ2n = 16 * (n : ℝ) ^ 4 * (R2 - R1) + 16 * W1 - W2 := by
    rw [h1, h2]; ring
  rw [hid]
  -- triangle inequality
  have hn4 : (0 : ℝ) ≤ 16 * (n : ℝ) ^ 4 := by positivity
  have t1 := abs_sub (16 * (n : ℝ) ^ 4 * (R2 - R1) + 16 * W1) W2
  have t2 := abs_add_le (16 * (n : ℝ) ^ 4 * (R2 - R1)) (16 * W1)
  have t3 : |16 * (n : ℝ) ^ 4 * (R2 - R1)| = 16 * (n : ℝ) ^ 4 * |R2 - R1| := by
    rw [abs_mul, abs_of_nonneg hn4]
  have t4 : |16 * W1| = 16 * |W1| := by
    rw [abs_mul, abs_of_nonneg (by norm_num : (0:ℝ) ≤ 16)]
  have t5 := abs_sub R2 R1
  have t6 := mul_le_mul_of_nonneg_left t5 hn4
  have htri : |16 * (n : ℝ) ^ 4 * (R2 - R1) + 16 * W1 - W2|
      ≤ 16 * (n : ℝ) ^ 4 * |R2| + 16 * (n : ℝ) ^ 4 * |R1| + 16 * |W1| + |W2| := by
    nlinarith
  -- n^4 |R| = n^3 (n |R|)
  have e1 : 16 * (n : ℝ) ^ 4 * |R1| = 16 * (n : ℝ) ^ 3 * (|R1| * n) := by ring
  have e2 : 16 * (n : ℝ) ^ 4 * |R2| = 8 * (n : ℝ) ^ 3 * (|R2| * (2 * n)) := by ring
  have b1 : 16 * (n : ℝ) ^ 4 * |R1| ≤ 96 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n) := by
    rw [e1]; nlinarith [mul_le_mul_of_nonneg_left hR1 (by positivity : (0:ℝ) ≤ 16 * (n : ℝ) ^ 3)]
  have b2 : 16 * (n : ℝ) ^ 4 * |R2| ≤ 48 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n) := by
    rw [e2]
    have := mul_le_mul_of_nonneg_left hR2 (by positivity : (0:ℝ) ≤ 8 * (n : ℝ) ^ 3)
    have := mul_le_mul_of_nonneg_left hξ8 (by positivity : (0:ℝ) ≤ 48 * α * (n : ℝ) ^ 3)
    nlinarith
  have b3 : 16 * |W1| ≤ 96 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n) := by linarith
  have b4 : |W2| ≤ 48 * α * (n : ℝ) ^ 3 * ξ ^ (4 * n) := by
    have : 6 * α * (2 * (n : ℝ)) ^ 3 * ξ ^ (4 * (2 * n)) = 48 * α * (n : ℝ) ^ 3 * ξ ^ (4 * (2 * n)) := by ring
    have := mul_le_mul_of_nonneg_left hξ8 (by positivity : (0:ℝ) ≤ 48 * α * (n : ℝ) ^ 3)
    linarith
  linarith

/-- The two numeric facts of the certificate at `n* = 16`, `β* = 0.0087`. -/
theorem strong_coupling_certificate :
    (6 * (exp 1 * 20) ^ 5 * (g * A / ξ) ^ 6 / (1 - exp 1 * 20 * (g * A / ξ)) ≤ (A - 1) / (2 * A))
    ∧ (288 * ((A - 1) / 2) * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) ≤ 1 / 1024)
    ∧ (exp β - 1 ≤ g) :=
  ⟨kp_numeric, d4_numeric, g_le⟩

/-- Δ4(16) ≤ 2⁻¹⁰ given the paper's two wrapping bounds with `α ≤ (A−1)/2`, `ξ = 0.755`. -/
theorem delta4_le_eta (α : ℝ) (hα : 0 ≤ α) (hαA : α ≤ (A - 1) / 2)
    (F R1 R2 W1 W2 lZn lZ2n : ℝ)
    (h1 : lZn = (16 : ℝ) ^ 4 * (F - R1) + W1)
    (h2 : lZ2n = (2 * (16 : ℝ)) ^ 4 * (F - R2) + W2)
    (hR1 : |R1| * 16 ≤ 6 * α * ξ ^ (4 * 16))
    (hR2 : |R2| * (2 * 16) ≤ 6 * α * ξ ^ (4 * (2 * 16)))
    (hW1 : |W1| ≤ 6 * α * (16 : ℝ) ^ 3 * ξ ^ (4 * 16))
    (hW2 : |W2| ≤ 6 * α * (2 * (16 : ℝ)) ^ 3 * ξ ^ (4 * (2 * 16))) :
    16 * lZn - lZ2n ≤ 1 / 1024 := by
  have hξ0 : (0 : ℝ) ≤ ξ := by norm_num [ξ]
  have hξ1 : ξ ≤ 1 := by norm_num [ξ]
  have h := delta4_assembly 16 (by norm_num) α ξ hα hξ0 hξ1 F R1 R2 W1 W2 lZn lZ2n
    (by exact_mod_cast h1) (by exact_mod_cast h2) (by exact_mod_cast hR1) (by exact_mod_cast hR2)
    (by exact_mod_cast hW1) (by exact_mod_cast hW2)
  simp only [Nat.cast_ofNat] at h
  have hc : (0:ℝ) ≤ 288 * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) := by positivity
  have hm := mul_le_mul_of_nonneg_left hαA hc
  have hb : 288 * α * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) ≤ 288 * ((A - 1) / 2) * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) := by
    calc 288 * α * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) = (288 * (16 : ℝ) ^ 3 * ξ ^ (4 * 16)) * α := by ring
      _ ≤ (288 * (16 : ℝ) ^ 3 * ξ ^ (4 * 16)) * ((A - 1) / 2) := hm
      _ = 288 * ((A - 1) / 2) * (16 : ℝ) ^ 3 * ξ ^ (4 * 16) := by ring
  exact le_trans (le_abs_self _) (le_trans h (le_trans hb d4_numeric))

end StrongCoupling
