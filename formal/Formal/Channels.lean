import Mathlib

/-!
# Proposition 5 (theory.md §4.8): RMS dilutes less than the mean

`C` is the number of channels (a real number `≥ 1`), `ρ = a/e ≥ 1`.
-/

namespace Formal

/-- Contrast of the mean: `((a + (C-1) e)/C) / e = 1 + (ρ-1)/C` with `ρ = a/e`. -/
theorem prop5_mean_contrast (a e C : ℝ) (he : 0 < e) (hC : 0 < C) :
    ((a + (C - 1) * e) / C) / e = 1 + (a / e - 1) / C := by
  field_simp
  ring

/-- Contrast of the RMS: `sqrt((a² + (C-1) e²)/C) / sqrt(e²) = sqrt(1 + (ρ²-1)/C)`.
(The background value of the RMS is `sqrt(C e²/C) = sqrt(e²) = e`.) -/
theorem prop5_rms_contrast (a e C : ℝ) (he : 0 < e) (hC : 0 < C) :
    Real.sqrt ((a ^ 2 + (C - 1) * e ^ 2) / C) / e
      = Real.sqrt (1 + ((a / e) ^ 2 - 1) / C) := by
  have h : Real.sqrt ((a ^ 2 + (C - 1) * e ^ 2) / C) / e
      = Real.sqrt ((a ^ 2 + (C - 1) * e ^ 2) / C / e ^ 2) := by
    rw [Real.sqrt_div' _ (sq_nonneg e), Real.sqrt_sq he.le]
  rw [h]
  congr 1
  field_simp
  ring

/-- **Proposition 5**, exact gap: `RMS² - mean² = (ρ-1)² (C-1)/C²`. -/
theorem prop5_gap (ρ C : ℝ) (hC : C ≠ 0) :
    (1 + (ρ ^ 2 - 1) / C) - (1 + (ρ - 1) / C) ^ 2 = (ρ - 1) ^ 2 * ((C - 1) / C ^ 2) := by
  field_simp
  ring

/-- **Proposition 5**, inequality: the RMS contrast is at least the mean contrast. -/
theorem prop5_rms_ge_mean (ρ C : ℝ) (hC : 1 ≤ C) :
    1 + (ρ - 1) / C ≤ Real.sqrt (1 + (ρ ^ 2 - 1) / C) := by
  have hC0 : (0 : ℝ) < C := by linarith
  apply Real.le_sqrt_of_sq_le
  have h := prop5_gap ρ C hC0.ne'
  have h2 : 0 ≤ (ρ - 1) ^ 2 * ((C - 1) / C ^ 2) :=
    mul_nonneg (sq_nonneg _) (div_nonneg (by linarith) (sq_nonneg _))
  linarith

/-- **Proposition 5**, equality case: equality holds only if `ρ = 1` or `C = 1`. -/
theorem prop5_eq_iff (ρ C : ℝ) (hρ : 1 ≤ ρ) (hC : 1 ≤ C) :
    Real.sqrt (1 + (ρ ^ 2 - 1) / C) = 1 + (ρ - 1) / C ↔ ρ = 1 ∨ C = 1 := by
  have hC0 : (0 : ℝ) < C := by linarith
  have hg := prop5_gap ρ C hC0.ne'
  constructor
  · intro h
    have hX : 0 ≤ 1 + (ρ ^ 2 - 1) / C := by
      have : 0 ≤ (ρ ^ 2 - 1) / C := div_nonneg (by nlinarith) hC0.le
      linarith
    have h2 : 1 + (ρ ^ 2 - 1) / C = (1 + (ρ - 1) / C) ^ 2 := by
      rw [← h, Real.sq_sqrt hX]
    have h3 : (ρ - 1) ^ 2 * ((C - 1) / C ^ 2) = 0 := by linarith
    rcases mul_eq_zero.1 h3 with h4 | h4
    · left
      have := pow_eq_zero_iff (two_ne_zero) |>.1 h4
      linarith
    · right
      rcases div_eq_zero_iff.1 h4 with h5 | h5
      · linarith
      · exact absurd h5 (by positivity)
  · rintro (rfl | rfl)
    · simp
    · have e1 : (1 : ℝ) + (ρ ^ 2 - 1) / 1 = ρ ^ 2 := by ring
      rw [e1, Real.sqrt_sq (by linarith)]
      ring

end Formal
