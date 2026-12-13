import Mathlib

/-!
# Proposition 1 and Corollary 1 (theory.md §4.1)

Binary cross-entropy: its excess risk is a Kullback-Leibler divergence, its minimiser is the
posterior, and averaging models cannot raise it.

Modelling. A finite sample space `Ω` (one element per pair "context `(r,q)`, position `t`") with
weights `w ω ≥ 0`. The label is Bernoulli with parameter `π ω` given `ω`, so the conditional
expected loss of a prediction `p` is `xent (π ω) p` (tower property, used as the definition).
The `1/L` average over positions is absorbed in the weights.
-/

open Finset

namespace Formal

/-- Cross-entropy of a prediction `p` against a label with mean `y`:
`-y log p - (1-y) log (1-p)`. For `y ∈ {0,1}` this is the loss of one label; for
`y = π ∈ (0,1)` it is the conditional expected loss `h(p)` of the paper. -/
noncomputable def xent (y p : ℝ) : ℝ := -y * Real.log p - (1 - y) * Real.log (1 - p)

/-- `KL(Ber(π) ‖ Ber(p))`. -/
noncomputable def klBer (π p : ℝ) : ℝ :=
  π * Real.log (π / p) + (1 - π) * Real.log ((1 - π) / (1 - p))

/-- Proposition 1, pointwise identity: `h(p) - h(π) = KL(Ber π ‖ Ber p)`. -/
theorem prop1_pointwise_eq_kl {π p : ℝ} (hπ0 : 0 < π) (hπ1 : π < 1) (hp0 : 0 < p) (hp1 : p < 1) :
    xent π p - xent π π = klBer π p := by
  unfold xent klBer
  rw [Real.log_div hπ0.ne' hp0.ne', Real.log_div (by linarith : (1 - π) ≠ 0) (by linarith)]
  ring

/-- Gibbs' inequality for two Bernoulli laws. -/
theorem prop1_kl_nonneg {π p : ℝ} (hπ0 : 0 < π) (hπ1 : π < 1) (hp0 : 0 < p) (hp1 : p < 1) :
    0 ≤ klBer π p := by
  unfold klBer
  have h1 : Real.log (p / π) ≤ p / π - 1 := Real.log_le_sub_one_of_pos (div_pos hp0 hπ0)
  have h2 : Real.log ((1 - p) / (1 - π)) ≤ (1 - p) / (1 - π) - 1 :=
    Real.log_le_sub_one_of_pos (div_pos (by linarith) (by linarith))
  have e1 : Real.log (π / p) = -Real.log (p / π) := by
    rw [← Real.log_inv, inv_div]
  have e2 : Real.log ((1 - π) / (1 - p)) = -Real.log ((1 - p) / (1 - π)) := by
    rw [← Real.log_inv, inv_div]
  rw [e1, e2]
  have h1' : π * Real.log (p / π) ≤ p - π := by
    have := mul_le_mul_of_nonneg_left h1 hπ0.le
    have e : π * (p / π - 1) = p - π := by field_simp
    linarith
  have h2' : (1 - π) * Real.log ((1 - p) / (1 - π)) ≤ π - p := by
    have h1π : (0 : ℝ) < 1 - π := by linarith
    have := mul_le_mul_of_nonneg_left h2 h1π.le
    have e : (1 - π) * ((1 - p) / (1 - π) - 1) = π - p := by field_simp; ring
    linarith
  linarith

/-- Equality case of Gibbs' inequality: the divergence vanishes only at `p = π`. -/
theorem prop1_kl_eq_zero_iff {π p : ℝ} (hπ0 : 0 < π) (hπ1 : π < 1) (hp0 : 0 < p) (hp1 : p < 1) :
    klBer π p = 0 ↔ p = π := by
  constructor
  · intro h0
    by_contra hne
    have hx : p / π ≠ 1 := by
      intro h
      exact hne ((div_eq_one_iff_eq hπ0.ne').1 h)
    have h1 : Real.log (p / π) < p / π - 1 :=
      Real.log_lt_sub_one_of_pos (div_pos hp0 hπ0) hx
    have h2 : Real.log ((1 - p) / (1 - π)) ≤ (1 - p) / (1 - π) - 1 :=
      Real.log_le_sub_one_of_pos (div_pos (by linarith) (by linarith))
    have e1 : Real.log (π / p) = -Real.log (p / π) := by
      rw [← Real.log_inv, inv_div]
    have e2 : Real.log ((1 - π) / (1 - p)) = -Real.log ((1 - p) / (1 - π)) := by
      rw [← Real.log_inv, inv_div]
    unfold klBer at h0
    rw [e1, e2] at h0
    have h1' : π * Real.log (p / π) < p - π := by
      have := mul_lt_mul_of_pos_left h1 hπ0
      have e : π * (p / π - 1) = p - π := by field_simp
      linarith
    have h2' : (1 - π) * Real.log ((1 - p) / (1 - π)) ≤ π - p := by
      have h1π : (0 : ℝ) < 1 - π := by linarith
      have := mul_le_mul_of_nonneg_left h2 h1π.le
      have e : (1 - π) * ((1 - p) / (1 - π) - 1) = π - p := by field_simp; ring
      linarith
    linarith
  · rintro rfl
    unfold klBer
    rw [div_self hπ0.ne', div_self (by linarith : (1 - p) ≠ 0)]
    simp

/-- The risk of a predictor `f` on a finite sample space with weights `w`, when the label has
conditional mean `π ω`. -/
noncomputable def risk {Ω : Type*} [Fintype Ω] (w π f : Ω → ℝ) : ℝ :=
  ∑ ω, w ω * xent (π ω) (f ω)

/-- **Proposition 1** (identity): the excess risk of `f` over the posterior `π` is the expected
Kullback-Leibler divergence. -/
theorem prop1_excess_risk_eq_kl {Ω : Type*} [Fintype Ω] (w π f : Ω → ℝ)
    (hπ : ∀ ω, 0 < π ω ∧ π ω < 1) (hf : ∀ ω, 0 < f ω ∧ f ω < 1) :
    risk w π f - risk w π π = ∑ ω, w ω * klBer (π ω) (f ω) := by
  unfold risk
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun ω _ => ?_
  rw [← prop1_pointwise_eq_kl (hπ ω).1 (hπ ω).2 (hf ω).1 (hf ω).2]
  ring

/-- **Proposition 1** (inequality): the posterior minimises the risk. -/
theorem prop1_excess_risk_nonneg {Ω : Type*} [Fintype Ω] (w π f : Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω)
    (hπ : ∀ ω, 0 < π ω ∧ π ω < 1) (hf : ∀ ω, 0 < f ω ∧ f ω < 1) :
    0 ≤ risk w π f - risk w π π := by
  rw [prop1_excess_risk_eq_kl w π f hπ hf]
  exact Finset.sum_nonneg fun ω _ =>
    mul_nonneg (hw ω) (prop1_kl_nonneg (hπ ω).1 (hπ ω).2 (hf ω).1 (hf ω).2)

/-- **Proposition 1** (equality case): the excess risk is zero if and only if `f = π` on every
outcome of positive weight ("almost surely"). -/
theorem prop1_excess_risk_eq_zero_iff {Ω : Type*} [Fintype Ω] (w π f : Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω)
    (hπ : ∀ ω, 0 < π ω ∧ π ω < 1) (hf : ∀ ω, 0 < f ω ∧ f ω < 1) :
    risk w π f - risk w π π = 0 ↔ ∀ ω, 0 < w ω → f ω = π ω := by
  rw [prop1_excess_risk_eq_kl w π f hπ hf]
  have hnn : ∀ ω ∈ (Finset.univ : Finset Ω), 0 ≤ w ω * klBer (π ω) (f ω) := fun ω _ =>
    mul_nonneg (hw ω) (prop1_kl_nonneg (hπ ω).1 (hπ ω).2 (hf ω).1 (hf ω).2)
  rw [Finset.sum_eq_zero_iff_of_nonneg hnn]
  constructor
  · intro h ω hpos
    have := h ω (Finset.mem_univ ω)
    rcases mul_eq_zero.1 this with h0 | h0
    · exact absurd h0 hpos.ne'
    · exact (prop1_kl_eq_zero_iff (hπ ω).1 (hπ ω).2 (hf ω).1 (hf ω).2).1 h0
  · intro h ω _
    rcases (hw ω).eq_or_lt with h0 | hpos
    · rw [← h0, zero_mul]
    · rw [h ω hpos, (prop1_kl_eq_zero_iff (hπ ω).1 (hπ ω).2 (hπ ω).1 (hπ ω).2).2 rfl, mul_zero]

/-! ## Corollary 1 -/

/-- Corollary 1, pointwise (Jensen): the cross-entropy of a convex combination of predictions
is at most the convex combination of the cross-entropies. Holds for every label mean
`y ∈ [0,1]`, in particular for `y ∈ {0,1}`. -/
theorem cor1_pointwise {M : Type*} [Fintype M] (c p : M → ℝ) (y : ℝ)
    (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (hc : ∀ m, 0 ≤ c m) (hc1 : ∑ m, c m = 1)
    (hp : ∀ m, 0 < p m ∧ p m < 1) :
    xent y (∑ m, c m * p m) ≤ ∑ m, c m * xent y (p m) := by
  have hA : ∑ m, c m • Real.log (p m) ≤ Real.log (∑ m, c m • p m) :=
    strictConcaveOn_log_Ioi.concaveOn.le_map_sum (fun m _ => hc m) hc1
      (fun m _ => (hp m).1)
  have hB : ∑ m, c m • Real.log (1 - p m) ≤ Real.log (∑ m, c m • (1 - p m)) :=
    strictConcaveOn_log_Ioi.concaveOn.le_map_sum (fun m _ => hc m) hc1
      (fun m _ => by simpa using (hp m).2)
  simp only [smul_eq_mul] at hA hB
  have e : ∑ m, c m * (1 - p m) = 1 - ∑ m, c m * p m := by
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hc1]
  rw [e] at hB
  have e2 : ∑ m, c m * xent y (p m)
      = -y * ∑ m, c m * Real.log (p m) - (1 - y) * ∑ m, c m * Real.log (1 - p m) := by
    unfold xent
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun m _ => by ring
  rw [e2]
  unfold xent
  have h1 := mul_le_mul_of_nonneg_left hA hy0
  have h2 := mul_le_mul_of_nonneg_left hB (by linarith : (0 : ℝ) ≤ 1 - y)
  linarith

/-- Corollary 1, pointwise strict version: if two models with positive weight disagree, the
inequality is strict. -/
theorem cor1_pointwise_strict {M : Type*} [Fintype M] (c p : M → ℝ) (y : ℝ)
    (hy0 : 0 ≤ y) (hy1 : y ≤ 1)
    (hc : ∀ m, 0 < c m) (hc1 : ∑ m, c m = 1)
    (hp : ∀ m, 0 < p m ∧ p m < 1)
    (hne : ∃ j k, p j ≠ p k) :
    xent y (∑ m, c m * p m) < ∑ m, c m * xent y (p m) := by
  obtain ⟨j, k, hjk⟩ := hne
  have hA : ∑ m, c m • Real.log (p m) < Real.log (∑ m, c m • p m) :=
    strictConcaveOn_log_Ioi.lt_map_sum (fun m _ => hc m) hc1
      (fun m _ => (hp m).1) ⟨j, Finset.mem_univ j, k, Finset.mem_univ k, hjk⟩
  have hB : ∑ m, c m • Real.log (1 - p m) < Real.log (∑ m, c m • (1 - p m)) :=
    strictConcaveOn_log_Ioi.lt_map_sum (fun m _ => hc m) hc1
      (fun m _ => by simpa using (hp m).2)
      ⟨j, Finset.mem_univ j, k, Finset.mem_univ k, fun h => hjk (by linarith)⟩
  simp only [smul_eq_mul] at hA hB
  have e : ∑ m, c m * (1 - p m) = 1 - ∑ m, c m * p m := by
    simp only [mul_sub, mul_one, Finset.sum_sub_distrib, hc1]
  rw [e] at hB
  have e2 : ∑ m, c m * xent y (p m)
      = -y * ∑ m, c m * Real.log (p m) - (1 - y) * ∑ m, c m * Real.log (1 - p m) := by
    unfold xent
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
    exact Finset.sum_congr rfl fun m _ => by ring
  rw [e2]
  unfold xent
  rcases hy0.eq_or_lt with h0 | hpos
  · subst h0
    linarith
  · have h1 := mul_lt_mul_of_pos_left hA hpos
    have h2 := mul_le_mul_of_nonneg_left hB.le (by linarith : (0 : ℝ) ≤ 1 - y)
    linarith

/-- **Corollary 1**: the risk of the average of `M` models is at most the average of their
risks. `y ω ∈ [0,1]` is the label (or its conditional mean), `f m ω ∈ (0,1)` the prediction of
model `m`. -/
theorem cor1_averaging_le {Ω M : Type*} [Fintype Ω] [Fintype M] [Nonempty M]
    (w y : Ω → ℝ) (f : M → Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (hy : ∀ ω, 0 ≤ y ω ∧ y ω ≤ 1)
    (hf : ∀ m ω, 0 < f m ω ∧ f m ω < 1) :
    risk w y (fun ω => (∑ m, f m ω) / Fintype.card M)
      ≤ (∑ m, risk w y (f m)) / Fintype.card M := by
  have hM : (0 : ℝ) < Fintype.card M := by exact_mod_cast Fintype.card_pos
  unfold risk
  rw [Finset.sum_comm, Finset.sum_div]
  refine Finset.sum_le_sum fun ω _ => ?_
  have key := cor1_pointwise (fun _ : M => (1 : ℝ) / Fintype.card M) (fun m => f m ω) (y ω)
    (hy ω).1 (hy ω).2 (fun _ => by positivity)
    (by simp [Finset.sum_const, Finset.card_univ]) (fun m => hf m ω)
  have e1 : ∑ m, (1 : ℝ) / Fintype.card M * f m ω = (∑ m, f m ω) / Fintype.card M := by
    rw [← Finset.mul_sum]; ring
  rw [e1] at key
  have e2 : (∑ m, w ω * xent (y ω) (f m ω)) / Fintype.card M
      = w ω * ∑ m, (1 : ℝ) / Fintype.card M * xent (y ω) (f m ω) := by
    rw [← Finset.mul_sum, ← Finset.mul_sum]; ring
  rw [e2]
  exact mul_le_mul_of_nonneg_left key (hw ω)

/-- **Corollary 1**, strictness: if the models disagree on an outcome of positive weight, the
average model has strictly smaller risk than the average risk. -/
theorem cor1_averaging_lt {Ω M : Type*} [Fintype Ω] [Fintype M] [Nonempty M]
    (w y : Ω → ℝ) (f : M → Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (hy : ∀ ω, 0 ≤ y ω ∧ y ω ≤ 1)
    (hf : ∀ m ω, 0 < f m ω ∧ f m ω < 1)
    (hne : ∃ ω, 0 < w ω ∧ ∃ j k, f j ω ≠ f k ω) :
    risk w y (fun ω => (∑ m, f m ω) / Fintype.card M)
      < (∑ m, risk w y (f m)) / Fintype.card M := by
  have hM : (0 : ℝ) < Fintype.card M := by exact_mod_cast Fintype.card_pos
  have hc1 : ∑ _m : M, (1 : ℝ) / Fintype.card M = 1 := by
    simp [Finset.sum_const, Finset.card_univ]
  unfold risk
  rw [Finset.sum_comm, Finset.sum_div]
  have e1 : ∀ ω, ∑ m, (1 : ℝ) / Fintype.card M * f m ω = (∑ m, f m ω) / Fintype.card M := by
    intro ω; rw [← Finset.mul_sum]; ring
  have e2 : ∀ ω, (∑ m, w ω * xent (y ω) (f m ω)) / Fintype.card M
      = w ω * ∑ m, (1 : ℝ) / Fintype.card M * xent (y ω) (f m ω) := by
    intro ω; rw [← Finset.mul_sum, ← Finset.mul_sum]; ring
  refine Finset.sum_lt_sum (fun ω _ => ?_) ?_
  · have key := cor1_pointwise (fun _ : M => (1 : ℝ) / Fintype.card M) (fun m => f m ω) (y ω)
      (hy ω).1 (hy ω).2 (fun _ => by positivity) hc1 (fun m => hf m ω)
    rw [e1] at key
    rw [e2]
    exact mul_le_mul_of_nonneg_left key (hw ω)
  · obtain ⟨ω, hpos, hjk⟩ := hne
    refine ⟨ω, Finset.mem_univ ω, ?_⟩
    have key := cor1_pointwise_strict (fun _ : M => (1 : ℝ) / Fintype.card M)
      (fun m => f m ω) (y ω)
      (hy ω).1 (hy ω).2 (fun _ => by positivity) hc1 (fun m => hf m ω) hjk
    rw [e1] at key
    rw [e2]
    exact mul_lt_mul_of_pos_left key hpos

end Formal
