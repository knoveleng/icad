import Mathlib

/-!
# Proposition 9 (theory.md §4.11.2): alignment undoes an affine change of operating point

Anomaly-free case. A finite sample `z : ι → ℝ`; `m` is *a* median of `z` when at most half of
the sample is strictly below `m` and at most half strictly above (`IsMedian`); `d` is a median
absolute deviation around `m` when `d` is a median of `|z i - m|` (`IsMAD`).
-/

open Finset

namespace Formal

noncomputable section

open Classical

variable {ι : Type*} [Fintype ι]

/-- `m` is a median of the finite sample `x`. -/
def IsMedian (x : ι → ℝ) (m : ℝ) : Prop :=
  2 * (Finset.univ.filter fun i => x i < m).card ≤ Fintype.card ι ∧
  2 * (Finset.univ.filter fun i => m < x i).card ≤ Fintype.card ι

/-- `d` is a median absolute deviation of the sample `x` around `m`. -/
def IsMAD (x : ι → ℝ) (m d : ℝ) : Prop := IsMedian (fun i => |x i - m|) d

/-- **Proposition 9**, the algebraic identity:
`((a z + c) - (a μ + c)) · d/(a d) + μ = z` for `a ≠ 0`, `d ≠ 0`. -/
theorem prop9_identity (a c d μ z : ℝ) (ha : a ≠ 0) (hd : d ≠ 0) :
    ((a * z + c) - (a * μ + c)) * (d / (a * d)) + μ = z := by
  field_simp
  ring

/-- **Proposition 9**: medians transform as `m ↦ a m + c` under `x ↦ a x + c`, `a > 0`. -/
theorem prop9_median_affine (x : ι → ℝ) (m a c : ℝ) (ha : 0 < a) (h : IsMedian x m) :
    IsMedian (fun i => a * x i + c) (a * m + c) := by
  unfold IsMedian at h ⊢
  have e1 : (Finset.univ.filter fun i => a * x i + c < a * m + c)
      = Finset.univ.filter fun i => x i < m := by
    apply Finset.filter_congr
    intro i _
    constructor
    · intro hi
      have : a * x i < a * m := by linarith
      exact lt_of_mul_lt_mul_left this ha.le
    · intro hi
      have := mul_lt_mul_of_pos_left hi ha
      linarith
  have e2 : (Finset.univ.filter fun i => a * m + c < a * x i + c)
      = Finset.univ.filter fun i => m < x i := by
    apply Finset.filter_congr
    intro i _
    constructor
    · intro hi
      have : a * m < a * x i := by linarith
      exact lt_of_mul_lt_mul_left this ha.le
    · intro hi
      have := mul_lt_mul_of_pos_left hi ha
      linarith
  rw [e1, e2]
  exact h

/-- **Proposition 9**: the median absolute deviation transforms as `d ↦ a d` under
`x ↦ a x + c`, `a > 0`. -/
theorem prop9_mad_affine (x : ι → ℝ) (m d a c : ℝ) (ha : 0 < a) (h : IsMAD x m d) :
    IsMAD (fun i => a * x i + c) (a * m + c) (a * d) := by
  unfold IsMAD at h ⊢
  have e : (fun i => |a * x i + c - (a * m + c)|) = fun i => a * |x i - m| + 0 := by
    funext i
    rw [show a * x i + c - (a * m + c) = a * (x i - m) by ring, abs_mul, abs_of_pos ha, add_zero]
  rw [e]
  have := prop9_median_affine (fun i => |x i - m|) d a 0 ha h
  simpa using this

/-- **Proposition 9**, anomaly-free case. Let `z` have median `μ₀` and median absolute
deviation `d₀ ≠ 0` (those of the prefix, in the limit of exact medians), and let the data
after the prefix be `x = a z + c` with `a > 0`. Then `a μ₀ + c` is a median of `x`, `a d₀` is
its median absolute deviation, and the aligned data `x' = (x - μ₁) d₀/d₁ + μ₀` equals `z`. -/
theorem prop9_alignment (z : ι → ℝ) (μ₀ d₀ a c : ℝ) (ha : 0 < a) (hd : d₀ ≠ 0)
    (hmed : IsMedian z μ₀) (hmad : IsMAD z μ₀ d₀) :
    IsMedian (fun i => a * z i + c) (a * μ₀ + c) ∧
    IsMAD (fun i => a * z i + c) (a * μ₀ + c) (a * d₀) ∧
    ∀ t, ((a * z t + c) - (a * μ₀ + c)) * (d₀ / (a * d₀)) + μ₀ = z t :=
  ⟨prop9_median_affine z μ₀ a c ha hmed, prop9_mad_affine z μ₀ d₀ a c ha hmad,
    fun t => prop9_identity a c d₀ μ₀ (z t) ha.ne' hd⟩

/-- **Proposition 9**, the gate: the gated score is the lower of the frozen score `s` and the
aligned score `s'` when the gate is open, and the frozen score otherwise; a channel with
`|μ₁ - μ₀| ≤ 3σ₀` keeps exactly the frozen score. -/
theorem prop9_gate (s s' μ₀ μ₁ σ₀ : ℝ) (h : |μ₁ - μ₀| ≤ 3 * σ₀) :
    (if |μ₁ - μ₀| > 3 * σ₀ then min s s' else s) = s := by
  split_ifs with h'
  · exact absurd h' (not_lt.2 h)
  · rfl

end

end Formal
