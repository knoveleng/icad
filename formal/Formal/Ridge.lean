import Mathlib

/-!
# Lemma 2 (theory.md §4.12): leave-one-out ridge residuals from one inverse

`A = Σ + λ I` is a symmetric matrix with inverse `Θ`. The ridge coefficients `β` of channel
`c` on the other channels are characterised by their normal equations
`(S + λ I) β = s`, i.e. `∑_{k ≠ c} A j k * β k = A j c` for every `j ≠ c`.
Then the residual `z_c - β · z_{-c}` equals `(Θ z)_c / Θ_cc`.
-/

open Finset Matrix

namespace Formal

/-- **Lemma 2** (all leave-one-out ridge residuals from one inverse). -/
theorem lemma2_loo_ridge_residual {ι : Type*} [Fintype ι] [DecidableEq ι]
    (A Θ : Matrix ι ι ℝ) (hA : A.IsSymm) (hΘ : Θ * A = 1) (c : ι) (β : ι → ℝ)
    (hβ : ∀ j, j ≠ c → ∑ k ∈ Finset.univ.erase c, A j k * β k = A j c) (z : ι → ℝ) :
    (Θ.mulVec z) c / Θ c c = z c - ∑ k ∈ Finset.univ.erase c, β k * z k := by
  set v : ι → ℝ := fun k => if k = c then 1 else -β k with hv
  set t : ℝ := (A.mulVec v) c with ht
  have hvc : v c = 1 := by simp [hv]
  have hvk : ∀ k ∈ Finset.univ.erase c, v k = -β k := by
    intro k hk
    simp [hv, Finset.ne_of_mem_erase hk]
  -- `A v` is `t` times the `c`-th basis vector
  have hAv : A.mulVec v = fun j => if j = c then t else 0 := by
    funext j
    by_cases hj : j = c
    · subst hj; simp [ht]
    · simp only [hj, ↓reduceIte]
      unfold Matrix.mulVec dotProduct
      rw [← Finset.add_sum_erase _ _ (Finset.mem_univ c), hvc,
        Finset.sum_congr rfl (fun k hk => by rw [hvk k hk])]
      simp only [mul_neg, Finset.sum_neg_distrib, mul_one]
      rw [hβ j hj]
      ring
  -- hence `v = t • (column c of Θ)`
  have hcol : ∀ k, v k = t * Θ k c := by
    intro k
    have h1 : Θ.mulVec (A.mulVec v) = v := by
      rw [Matrix.mulVec_mulVec, hΘ, Matrix.one_mulVec]
    have h2 := congrFun h1 k
    rw [hAv] at h2
    rw [← h2]
    simp [Matrix.mulVec, dotProduct, mul_comm]
  -- `Θ` is symmetric
  have hsym : Θᵀ = Θ := by
    rw [← Matrix.inv_eq_left_inv hΘ, Matrix.transpose_nonsing_inv, hA.eq]
  have hrow : ∀ k, Θ c k = Θ k c := fun k => congrFun (congrFun hsym k) c
  have htc : t * Θ c c = 1 := by rw [← hcol c, hvc]
  have hne : Θ c c ≠ 0 := fun h => by rw [h, mul_zero] at htc; exact zero_ne_one htc
  have hΘk : ∀ k, Θ c k = Θ c c * v k := by
    intro k
    rw [hrow k, hcol k]
    calc Θ k c = (t * Θ c c) * Θ k c := by rw [htc, one_mul]
      _ = Θ c c * (t * Θ k c) := by ring
  have h1 : (Θ.mulVec z) c = ∑ k, Θ c c * (v k * z k) := by
    simp only [Matrix.mulVec, dotProduct]
    exact Finset.sum_congr rfl (fun k _ => by rw [hΘk k, mul_assoc])
  rw [div_eq_iff hne, h1, ← Finset.mul_sum,
    ← Finset.add_sum_erase Finset.univ (fun k => v k * z k) (Finset.mem_univ c), hvc,
    Finset.sum_congr rfl (fun k hk => by rw [hvk k hk])]
  simp only [neg_mul, Finset.sum_neg_distrib, one_mul]
  ring

end Formal
