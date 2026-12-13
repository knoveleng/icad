import Mathlib

/-!
# Proposition 7 (theory.md §4.10): setting prefix scores to the minimum

Points are indexed by a finite type `ι`; `y t` says that point `t` is labelled anomalous,
`pre t` that it lies in the prefix. A point is flagged at threshold `τ` when its score is
strictly above `τ`. `mn` is any lower bound of the scores (in the paper, their minimum).

Precision is `TP/(TP+FP)` as a real number, with Lean's convention `0/0 = 0` when nothing is
flagged; recall is `TP/P`.
-/

open Finset

namespace Formal

noncomputable section

open Classical

variable {ι : Type*} [Fintype ι]

/-- The modified score: `mn` on the prefix, `s` elsewhere. -/
def prefixFloor (s : ι → ℝ) (pre : ι → Prop) (mn : ℝ) (t : ι) : ℝ :=
  if pre t then mn else s t

/-- Number of true positives at threshold `τ`. -/
def truePos (s : ι → ℝ) (y : ι → Prop) (τ : ℝ) : ℕ :=
  (Finset.univ.filter fun t => y t ∧ τ < s t).card

/-- Number of false positives at threshold `τ`. -/
def falsePos (s : ι → ℝ) (y : ι → Prop) (τ : ℝ) : ℕ :=
  (Finset.univ.filter fun t => ¬ y t ∧ τ < s t).card

/-- Recall at threshold `τ`. -/
def recallAt (s : ι → ℝ) (y : ι → Prop) (τ : ℝ) : ℝ :=
  (truePos s y τ : ℝ) / ((Finset.univ.filter fun t => y t).card : ℝ)

/-- Precision at threshold `τ`. -/
def precisionAt (s : ι → ℝ) (y : ι → Prop) (τ : ℝ) : ℝ :=
  (truePos s y τ : ℝ) / ((truePos s y τ : ℝ) + (falsePos s y τ : ℝ))

/-- **Proposition 7**: true positives are unchanged at every threshold. -/
theorem prop7_truePos_eq (s : ι → ℝ) (y pre : ι → Prop) (mn : ℝ)
    (hpre : ∀ t, pre t → ¬ y t) (τ : ℝ) :
    truePos (prefixFloor s pre mn) y τ = truePos s y τ := by
  unfold truePos
  congr 1
  apply Finset.filter_congr
  intro t _
  constructor
  · rintro ⟨hy, h⟩
    have : ¬ pre t := fun hp => hpre t hp hy
    simp only [prefixFloor, this, ↓reduceIte] at h
    exact ⟨hy, h⟩
  · rintro ⟨hy, h⟩
    have : ¬ pre t := fun hp => hpre t hp hy
    simp only [prefixFloor, this, ↓reduceIte]
    exact ⟨hy, h⟩

/-- **Proposition 7**: false positives do not increase at any threshold. -/
theorem prop7_falsePos_le (s : ι → ℝ) (y pre : ι → Prop) (mn : ℝ)
    (hmn : ∀ u, mn ≤ s u) (τ : ℝ) :
    falsePos (prefixFloor s pre mn) y τ ≤ falsePos s y τ := by
  unfold falsePos
  apply Finset.card_le_card
  intro t ht
  rw [Finset.mem_filter] at ht ⊢
  refine ⟨Finset.mem_univ _, ht.2.1, ?_⟩
  have h := ht.2.2
  unfold prefixFloor at h
  split_ifs at h
  · exact lt_of_lt_of_le h (hmn t)
  · exact h

/-- **Proposition 7**: recall is unchanged at every threshold. -/
theorem prop7_recall_eq (s : ι → ℝ) (y pre : ι → Prop) (mn : ℝ)
    (hpre : ∀ t, pre t → ¬ y t) (τ : ℝ) :
    recallAt (prefixFloor s pre mn) y τ = recallAt s y τ := by
  unfold recallAt
  rw [prop7_truePos_eq s y pre mn hpre τ]

/-- **Proposition 7**: precision does not decrease at any threshold. -/
theorem prop7_precision_ge (s : ι → ℝ) (y pre : ι → Prop) (mn : ℝ)
    (hpre : ∀ t, pre t → ¬ y t) (hmn : ∀ u, mn ≤ s u) (τ : ℝ) :
    precisionAt s y τ ≤ precisionAt (prefixFloor s pre mn) y τ := by
  unfold precisionAt
  rw [prop7_truePos_eq s y pre mn hpre τ]
  have hfp : (falsePos (prefixFloor s pre mn) y τ : ℝ) ≤ (falsePos s y τ : ℝ) := by
    exact_mod_cast prop7_falsePos_le s y pre mn hmn τ
  rcases Nat.eq_zero_or_pos (truePos s y τ) with h0 | hpos
  · rw [h0]; simp
  · have hT : (0 : ℝ) < (truePos s y τ : ℝ) := by exact_mod_cast hpos
    have hF : (0 : ℝ) ≤ (falsePos (prefixFloor s pre mn) y τ : ℝ) := Nat.cast_nonneg _
    exact div_le_div_of_nonneg_left hT.le (by linarith) (by linarith)

end

end Formal
