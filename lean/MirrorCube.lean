import Mathlib

/-!
# The mirror cube: the number facts behind Part 3, checked by Lean

Theory: Turaq Rayn-McLean. 1729 = 7 × 13 × 19. Every number n from 0 to 1728 gets
three fold coordinates (n mod 7, n mod 13, n mod 19), a cell in a 7 × 13 × 19 box.
Everything here is decided by Lean's kernel over all 1729 cases (`decide +kernel`), no
`native_decide`, nothing taken on trust.
-/

namespace MirrorCube

/-- The three fold coordinates of n. -/
def fold (n : ℕ) : ℕ × ℕ × ℕ := (n % 7, n % 13, n % 19)

/-- Fold recomposition: the three coordinates rebuild the number. -/
def recompose (r7 r13 r19 : ℕ) : ℕ := (r7 * 247 * 4 + r13 * 133 * 9 + r19 * 91 * 14) % 1729

theorem twelve_twenty_nine : 1729 = 7 * 13 * 19 := by norm_num

/-- Two cubes, two ways. -/
theorem two_cubes : 1 ^ 3 + 12 ^ 3 = 1729 ∧ 9 ^ 3 + 10 ^ 3 = 1729 := by norm_num

/-- **Rebuild.** Every number 0 … 1728 comes back exactly from its three coordinates. -/
theorem recompose_fold : ∀ n : Fin 1729, recompose (n.val % 7) (n.val % 13) (n.val % 19) = n.val := by
  decide +kernel

/-- **Own cell.** No two numbers share a cell. -/
theorem fold_injective {a b : ℕ} (ha : a < 1729) (hb : b < 1729) (h : fold a = fold b) : a = b := by
  simp only [fold, Prod.mk.injEq] at h
  have := recompose_fold ⟨a, ha⟩; have := recompose_fold ⟨b, hb⟩
  simp_all

/-- **The walk.** One step clicks all three wheels; they only line up again at 1729,
so the +1 path threads every cell once before it comes home. -/
theorem wheels_realign : ∀ k : Fin 1729, k.val % 7 = 0 ∧ k.val % 13 = 0 ∧ k.val % 19 = 0 → k.val = 0 := by
  decide +kernel

theorem walk_home : 1729 % 7 = 0 ∧ 1729 % 13 = 0 ∧ 1729 % 19 = 0 := by norm_num

/-- **Eight corners.** In the cube, x · x = 1 has exactly eight answers. -/
theorem square_one : ∀ x : Fin 1729, x.val * x.val % 1729 = 1 ↔
    x.val ∈ ({1, 246, 664, 818, 911, 1065, 1483, 1728} : Finset ℕ) := by
  decide +kernel

/-- ... and they are exactly the corners: ±1 on every wheel. -/
theorem square_one_corners : ∀ x : Fin 1729, x.val * x.val % 1729 = 1 ↔
    ((x.val % 7 = 1 ∨ x.val % 7 = 6) ∧ (x.val % 13 = 1 ∨ x.val % 13 = 12) ∧ (x.val % 19 = 1 ∨ x.val % 19 = 18)) := by
  decide +kernel

/-- 1 is the corner (1, 1, 1); 1728 is the opposite corner (−1, −1, −1). -/
theorem one_corner : fold 1 = (1, 1, 1) := by decide
theorem minus_one_corner : fold 1728 = (6, 12, 18) := by decide

end MirrorCube
