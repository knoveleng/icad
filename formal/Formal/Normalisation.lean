import Mathlib

/-!
# Proposition 2 and Lemma 1 (theory.md §4.2)

Invariance of the normalisation `φ_r(x) = asinh((x - μ_r)/σ_r)` (with `ε = 0`) under affine
maps, and the squashing bound for a distant query.

Modelling. A reference is a finite family `r : ι → ℝ`; `mean r = (∑ r i)/|ι|` and
`std r = sqrt((∑ (r i - mean r)^2)/|ι|)` (population standard deviation).
-/

open Finset

namespace Formal

variable {ι : Type*} [Fintype ι]

/-- Mean of a finite family. -/
noncomputable def mean (r : ι → ℝ) : ℝ := (∑ i, r i) / Fintype.card ι

/-- Population standard deviation of a finite family. -/
noncomputable def std (r : ι → ℝ) : ℝ :=
  Real.sqrt ((∑ i, (r i - mean r) ^ 2) / Fintype.card ι)

/-- The normalisation of the paper with `ε = 0`. -/
noncomputable def phi (r : ι → ℝ) (x : ℝ) : ℝ := Real.arsinh ((x - mean r) / std r)

theorem mean_affine [Nonempty ι] (r : ι → ℝ) (a b : ℝ) :
    mean (fun i => a * r i + b) = a * mean r + b := by
  have hn : (Fintype.card ι : ℝ) ≠ 0 := by exact_mod_cast Fintype.card_ne_zero
  unfold mean
  rw [Finset.sum_add_distrib, ← Finset.mul_sum, Finset.sum_const, Finset.card_univ, nsmul_eq_mul]
  field_simp

theorem std_affine [Nonempty ι] (r : ι → ℝ) (a b : ℝ) :
    std (fun i => a * r i + b) = |a| * std r := by
  unfold std
  rw [mean_affine]
  have e : ∑ i, (a * r i + b - (a * mean r + b)) ^ 2 = a ^ 2 * ∑ i, (r i - mean r) ^ 2 := by
    rw [Finset.mul_sum]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [e, mul_div_assoc, Real.sqrt_mul (sq_nonneg a), Real.sqrt_sq_eq_abs]

/-- **Proposition 2**, positive gain: `φ_{ar+b}(ax+b) = φ_r(x)` for `a > 0`. -/
theorem prop2_invariance_pos [Nonempty ι] (r : ι → ℝ) (a b x : ℝ) (ha : 0 < a) :
    phi (fun i => a * r i + b) (a * x + b) = phi r x := by
  unfold phi
  rw [mean_affine, std_affine, abs_of_pos ha]
  congr 1
  rw [show a * x + b - (a * mean r + b) = a * (x - mean r) by ring]
  exact mul_div_mul_left _ _ ha.ne'

/-- **Proposition 2**, negative gain: `φ_{ar+b}(ax+b) = -φ_r(x)` for `a < 0`. -/
theorem prop2_sign_flip [Nonempty ι] (r : ι → ℝ) (a b x : ℝ) (ha : a < 0) :
    phi (fun i => a * r i + b) (a * x + b) = -phi r x := by
  unfold phi
  rw [mean_affine, std_affine, abs_of_neg ha, ← Real.arsinh_neg]
  congr 1
  rw [show a * x + b - (a * mean r + b) = (-a) * (-(x - mean r)) by ring]
  rw [mul_div_mul_left _ _ (neg_ne_zero.2 ha.ne), neg_div]

/-- **Proposition 2**, consequence for any model that sees its inputs only through `φ`:
its output is unchanged by a positive affine map applied to reference and query. -/
theorem prop2_model_invariance [Nonempty ι] {κ β : Type*} (g : (ι → ℝ) → (κ → ℝ) → β)
    (r : ι → ℝ) (q : κ → ℝ) (a b : ℝ) (ha : 0 < a) :
    g (fun i => phi (fun i => a * r i + b) (a * r i + b))
        (fun t => phi (fun i => a * r i + b) (a * q t + b))
      = g (fun i => phi r (r i)) (fun t => phi r (q t)) := by
  simp only [prop2_invariance_pos r a b _ ha]

/-- **Lemma 1** (a distant query is squashed flat). -/
theorem lemma1_asinh_squash (δ u c : ℝ) (hu : |u| ≤ c) (hc : c < |δ|) :
    |Real.arsinh (δ + u) - Real.arsinh δ| ≤ c / Real.sqrt (1 + (|δ| - c) ^ 2) := by
  have hc0 : 0 ≤ c := (abs_nonneg u).trans hu
  set C : ℝ := (Real.sqrt (1 + (|δ| - c) ^ 2))⁻¹ with hC
  have hCpos : 0 < C := by rw [hC]; positivity
  have hbound : ∀ x ∈ Set.uIcc δ (δ + u), ‖deriv Real.arsinh x‖ ≤ C := by
    intro x hx
    have hxd : |x - δ| ≤ |u| := by
      have := Set.abs_sub_left_of_mem_uIcc hx
      simpa using this
    have hx1 : |δ| - c ≤ |x| := by
      have h1 : |δ| ≤ |x| + |x - δ| := by
        have := abs_sub_abs_le_abs_sub δ x
        rw [abs_sub_comm δ x] at this
        linarith
      linarith
    rw [(Real.hasDerivAt_arsinh x).deriv, Real.norm_eq_abs, abs_of_pos (by positivity), hC]
    apply inv_anti₀ (by positivity)
    apply Real.sqrt_le_sqrt
    have h2 : (|δ| - c) ^ 2 ≤ |x| ^ 2 := pow_le_pow_left₀ (by linarith) hx1 2
    rw [sq_abs] at h2
    linarith
  have key := Convex.norm_image_sub_le_of_norm_deriv_le (f := Real.arsinh)
    (s := Set.uIcc δ (δ + u)) (fun x _ => (Real.hasDerivAt_arsinh x).differentiableAt)
    hbound (convex_uIcc δ (δ + u)) Set.left_mem_uIcc Set.right_mem_uIcc
  rw [Real.norm_eq_abs, Real.norm_eq_abs] at key
  have e : δ + u - δ = u := by ring
  rw [e] at key
  calc |Real.arsinh (δ + u) - Real.arsinh δ| ≤ C * |u| := key
    _ ≤ C * c := mul_le_mul_of_nonneg_left hu hCpos.le
    _ = c / Real.sqrt (1 + (|δ| - c) ^ 2) := by rw [hC]; ring

end Formal
