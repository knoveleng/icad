import Mathlib

/-!
# Proposition 3 (theory.md §4.6): minimum over references

Modelling. A finite sample space `Ω` with weights `w ω ≥ 0`; the probability of an event
(a `Finset Ω`) is `prob w A = ∑ ω ∈ A, w ω`. The `K` scores are `p j : Ω → ℝ`, and the combined
score is `minScore p ω = min_j p j ω`.

The probabilistic hypotheses of the paper are taken as hypotheses on events:
* `hE`: the event `E` "no reference matches" has probability at most `(1-ρ)^K`
  (this is where independence of the draws is used in the paper);
* `hα`: with `jstar ω` the first matching reference outside `E`, the event
  "`ω ∉ E` and `p (jstar ω) ω > τ`" has probability at most `α`;
* `hβ`: each single reference misses with probability at most `β`.
-/

open Finset

namespace Formal

variable {Ω : Type*}

/-- Probability of an event on a finite weighted sample space. -/
def prob (w : Ω → ℝ) (A : Finset Ω) : ℝ := ∑ ω ∈ A, w ω

theorem prob_mono (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω) {A B : Finset Ω} (h : A ⊆ B) :
    prob w A ≤ prob w B :=
  Finset.sum_le_sum_of_subset_of_nonneg h fun ω _ _ => hw ω

theorem prob_union_le [DecidableEq Ω] (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω) (A B : Finset Ω) :
    prob w (A ∪ B) ≤ prob w A + prob w B := by
  unfold prob
  have h := Finset.sum_union_inter (s₁ := A) (s₂ := B) (f := w)
  have h2 : 0 ≤ ∑ ω ∈ A ∩ B, w ω := Finset.sum_nonneg fun ω _ => hw ω
  linarith

theorem prob_biUnion_le [DecidableEq Ω] {ι : Type*} [DecidableEq ι] (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω)
    (s : Finset ι) (A : ι → Finset Ω) :
    prob w (s.biUnion A) ≤ ∑ j ∈ s, prob w (A j) := by
  induction s using Finset.induction_on with
  | empty => simp [prob]
  | insert a s ha ih =>
    rw [Finset.biUnion_insert, Finset.sum_insert ha]
    exact (prob_union_le w hw _ _).trans (by linarith)

/-- The combined score: the minimum over the references. -/
noncomputable def minScore {K : ℕ} [NeZero K] (p : Fin K → Ω → ℝ) (ω : Ω) : ℝ :=
  Finset.univ.inf' Finset.univ_nonempty (fun j => p j ω)

/-- **Proposition 3**, normal point: `Pr(m > τ) ≤ α + (1-ρ)^K`. -/
theorem prop3_false_alarm [Fintype Ω] [DecidableEq Ω] {K : ℕ} [NeZero K] (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω)
    (p : Fin K → Ω → ℝ) (τ α ρ : ℝ)
    (E : Finset Ω) (hE : prob w E ≤ (1 - ρ) ^ K)
    (jstar : Ω → Fin K)
    (hα : prob w (Finset.univ.filter fun ω => ω ∉ E ∧ τ < p (jstar ω) ω) ≤ α) :
    prob w (Finset.univ.filter fun ω => τ < minScore p ω) ≤ α + (1 - ρ) ^ K := by
  have hsub : (Finset.univ.filter fun ω => τ < minScore p ω)
      ⊆ (Finset.univ.filter fun ω => ω ∉ E ∧ τ < p (jstar ω) ω) ∪ E := by
    intro ω hω
    rw [Finset.mem_filter] at hω
    by_cases hωE : ω ∈ E
    · exact Finset.mem_union_right _ hωE
    · refine Finset.mem_union_left _ (Finset.mem_filter.2 ⟨Finset.mem_univ _, hωE, ?_⟩)
      have : minScore p ω ≤ p (jstar ω) ω :=
        Finset.inf'_le (fun j => p j ω) (Finset.mem_univ (jstar ω))
      linarith [hω.2]
  calc prob w (Finset.univ.filter fun ω => τ < minScore p ω)
      ≤ prob w ((Finset.univ.filter fun ω => ω ∉ E ∧ τ < p (jstar ω) ω) ∪ E) :=
        prob_mono w hw hsub
    _ ≤ prob w (Finset.univ.filter fun ω => ω ∉ E ∧ τ < p (jstar ω) ω) + prob w E :=
        prob_union_le w hw _ _
    _ ≤ α + (1 - ρ) ^ K := add_le_add hα hE

/-- **Proposition 3**, anomalous point: `Pr(m ≤ τ) ≤ K β`. -/
theorem prop3_miss [Fintype Ω] [DecidableEq Ω] {K : ℕ} [NeZero K] (w : Ω → ℝ) (hw : ∀ ω, 0 ≤ w ω)
    (p : Fin K → Ω → ℝ) (τ β : ℝ)
    (hβ : ∀ j, prob w (Finset.univ.filter fun ω => p j ω ≤ τ) ≤ β) :
    prob w (Finset.univ.filter fun ω => minScore p ω ≤ τ) ≤ K * β := by
  have hsub : (Finset.univ.filter fun ω => minScore p ω ≤ τ)
      ⊆ (Finset.univ : Finset (Fin K)).biUnion
          (fun j => Finset.univ.filter fun ω => p j ω ≤ τ) := by
    intro ω hω
    rw [Finset.mem_filter] at hω
    obtain ⟨j, -, hj⟩ := (Finset.inf'_le_iff (f := fun j => p j ω) Finset.univ_nonempty).1 hω.2
    exact Finset.mem_biUnion.2 ⟨j, Finset.mem_univ j, Finset.mem_filter.2 ⟨Finset.mem_univ _, hj⟩⟩
  calc prob w (Finset.univ.filter fun ω => minScore p ω ≤ τ)
      ≤ prob w ((Finset.univ : Finset (Fin K)).biUnion
          (fun j => Finset.univ.filter fun ω => p j ω ≤ τ)) := prob_mono w hw hsub
    _ ≤ ∑ j : Fin K, prob w (Finset.univ.filter fun ω => p j ω ≤ τ) :=
        prob_biUnion_le w hw _ _
    _ ≤ ∑ _j : Fin K, β := Finset.sum_le_sum fun j _ => hβ j
    _ = K * β := by simp

end Formal
