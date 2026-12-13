import Mathlib
import Formal.MinReferences

/-!
# Proposition 4 (theory.md §4.7): false-alarm rate after calibration

Three layers.

1. `prop4_counting_core`: for any finite family of reals, the number of positions whose value
   is strictly above the `k`-th smallest of the *other* values is at most `N - k`.
   "`v i` is strictly above the `k`-th smallest of the others" is expressed without sorting as
   "at least `k` of the others are strictly below `v i`" (`Exceeds`).
2. `prop4_exchangeable`: on a finite weighted sample space, if the vector `(S_j)_j` is
   exchangeable (its law is invariant under permutations of the indices), the probability that
   a given coordinate exceeds the `k`-th smallest of the others is at most `(N-k)/N`.
3. `prop4_calibration`: the statement of the paper, for `N = n+1`, with the calibration level
   `κ̂` any statistic such that at least `k` calibration scores are `≤ κ̂` (the `k`-th smallest
   calibration score has this property), and `q (n+1) ≤ k`: `Pr(S > κ̂) ≤ 1 - q`.
-/

open Finset

namespace Formal

noncomputable section

open Classical

variable {ι : Type*} [Fintype ι]

/-- `x i` is strictly above the `k`-th smallest of the other coordinates: at least `k` other
coordinates are strictly below it. -/
def Exceeds (k : ℕ) (x : ι → ℝ) (i : ι) : Prop :=
  k ≤ (Finset.univ.filter fun j => j ≠ i ∧ x j < x i).card

/-- **Proposition 4**, counting core: at most `N - k` positions exceed the `k`-th smallest of
the others. (`N - k` is truncated subtraction: for `k > N` no position does.) -/
theorem prop4_counting_core (k : ℕ) (v : ι → ℝ) :
    (Finset.univ.filter fun i => Exceeds k v i).card ≤ Fintype.card ι - k := by
  set A := Finset.univ.filter fun i => Exceeds k v i with hA
  rcases A.eq_empty_or_nonempty with h0 | hne
  · rw [h0]; simp
  · obtain ⟨i, hiA, hmin⟩ := Finset.exists_min_image A v hne
    have hik : Exceeds k v i := (Finset.mem_filter.1 hiA).2
    have hsub : (Finset.univ.filter fun j => j ≠ i ∧ v j < v i) ⊆ Finset.univ \ A := by
      intro j hj
      rw [Finset.mem_filter] at hj
      rw [Finset.mem_sdiff]
      refine ⟨Finset.mem_univ _, fun hjA => ?_⟩
      have := hmin j hjA
      linarith [hj.2.2]
    have h1 := Finset.card_le_card hsub
    have h2 : (Finset.univ \ A).card = Fintype.card ι - A.card := by
      rw [Finset.card_sdiff_of_subset (Finset.subset_univ A), Finset.card_univ]
    have h3 : A.card ≤ Fintype.card ι := Finset.card_le_univ A
    unfold Exceeds at hik
    omega

/-- Exchangeability of a finite family of random variables on a finite weighted sample space:
the law of the vector is invariant under every permutation of the indices. -/
def Exchangeable {Ω : Type*} [Fintype Ω] (w : Ω → ℝ) (S : ι → Ω → ℝ) : Prop :=
  ∀ (σ : Equiv.Perm ι) (B : (ι → ℝ) → Prop),
    prob w (Finset.univ.filter fun ω => B (fun j => S (σ j) ω))
      = prob w (Finset.univ.filter fun ω => B (fun j => S j ω))

theorem exceeds_swap (k : ℕ) (x : ι → ℝ) (i l : ι) :
    Exceeds k (fun j => x (Equiv.swap i l j)) l ↔ Exceeds k x i := by
  unfold Exceeds
  have : (Finset.univ.filter fun j => j ≠ l ∧ x (Equiv.swap i l j) < x (Equiv.swap i l l)).card
      = (Finset.univ.filter fun j => j ≠ i ∧ x j < x i).card := by
    apply Finset.card_equiv (Equiv.swap i l)
    intro j
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Equiv.swap_apply_right]
    have : Equiv.swap i l j = i ↔ j = l :=
      ⟨fun h => by have := congrArg (Equiv.swap i l) h; simpa using this,
        fun h => by rw [h, Equiv.swap_apply_right]⟩
    rw [Ne, Ne, this]
  rw [this]

/-- **Proposition 4**, exchangeable form: the probability that coordinate `l` exceeds the
`k`-th smallest of the other coordinates is at most `(N - k)/N`. -/
theorem prop4_exchangeable {Ω : Type*} [Fintype Ω] [Nonempty ι] (w : Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (hw1 : ∑ ω, w ω = 1)
    (S : ι → Ω → ℝ) (hS : Exchangeable w S) (k : ℕ) (l : ι) :
    prob w (Finset.univ.filter fun ω => Exceeds k (fun j => S j ω) l)
      ≤ ((Fintype.card ι - k : ℕ) : ℝ) / Fintype.card ι := by
  have hN : (0 : ℝ) < Fintype.card ι := by exact_mod_cast Fintype.card_pos
  -- every coordinate has the same exceedance probability
  have hsame : ∀ i, prob w (Finset.univ.filter fun ω => Exceeds k (fun j => S j ω) i)
      = prob w (Finset.univ.filter fun ω => Exceeds k (fun j => S j ω) l) := by
    intro i
    have h := hS (Equiv.swap i l) (fun x => Exceeds k x l)
    rw [← h]
    congr 1
    apply Finset.filter_congr
    intro ω _
    exact (exceeds_swap k (fun j => S j ω) i l).symm
  -- the sum of these probabilities is the expected number of exceeding coordinates
  have hsum : ∑ i, prob w (Finset.univ.filter fun ω => Exceeds k (fun j => S j ω) i)
      = ∑ ω, w ω * ((Finset.univ.filter fun i => Exceeds k (fun j => S j ω) i).card : ℝ) := by
    unfold prob
    simp only [Finset.sum_filter]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun ω _ => ?_
    rw [← Finset.sum_filter, Finset.sum_const, nsmul_eq_mul, mul_comm]
  have hle : ∑ ω, w ω * ((Finset.univ.filter fun i => Exceeds k (fun j => S j ω) i).card : ℝ)
      ≤ ∑ ω, w ω * ((Fintype.card ι - k : ℕ) : ℝ) := by
    refine Finset.sum_le_sum fun ω _ => mul_le_mul_of_nonneg_left ?_ (hw ω)
    exact_mod_cast prop4_counting_core k (fun j => S j ω)
  rw [← Finset.sum_mul, hw1, one_mul] at hle
  rw [← hsum, Finset.sum_congr rfl (fun i _ => hsame i), Finset.sum_const, Finset.card_univ,
    nsmul_eq_mul] at hle
  rw [le_div_iff₀ hN]
  linarith

/-- **Proposition 4** (the paper's statement). `S j` for `j < n` (i.e. `j ≠ Fin.last n`) are
the calibration scores, `S (Fin.last n)` is the score of a normal point after the prefix.
`κ` is a calibration level with at least `k` calibration scores at or below it, which holds for
the `k`-th smallest calibration score `S_(k)`. If `q (n+1) ≤ k` then `Pr(S > κ̂) ≤ 1 - q`. -/
theorem prop4_calibration {Ω : Type*} [Fintype Ω] (n : ℕ) (w : Ω → ℝ)
    (hw : ∀ ω, 0 ≤ w ω) (hw1 : ∑ ω, w ω = 1)
    (S : Fin (n + 1) → Ω → ℝ) (hS : Exchangeable w S) (k : ℕ) (hk : k ≤ n)
    (κ : Ω → ℝ)
    (hκ : ∀ ω, k ≤ (Finset.univ.filter fun j => j ≠ Fin.last n ∧ S j ω ≤ κ ω).card)
    (q : ℝ) (hq : q * (n + 1) ≤ k) :
    prob w (Finset.univ.filter fun ω => κ ω < S (Fin.last n) ω) ≤ 1 - q := by
  have h1 : prob w (Finset.univ.filter fun ω => κ ω < S (Fin.last n) ω)
      ≤ prob w (Finset.univ.filter fun ω => Exceeds k (fun j => S j ω) (Fin.last n)) := by
    apply prob_mono w hw
    intro ω hω
    rw [Finset.mem_filter] at hω ⊢
    refine ⟨Finset.mem_univ _, ?_⟩
    unfold Exceeds
    refine (hκ ω).trans (Finset.card_le_card ?_)
    intro j hj
    simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hj ⊢
    exact ⟨hj.1, lt_of_le_of_lt hj.2 hω.2⟩
  have h2 := prop4_exchangeable w hw hw1 S hS k (Fin.last n)
  rw [Fintype.card_fin] at h2
  have hN : (0 : ℝ) < ((n + 1 : ℕ) : ℝ) := by positivity
  have h3 : (((n + 1 - k : ℕ) : ℝ)) / ((n + 1 : ℕ) : ℝ) ≤ 1 - q := by
    rw [div_le_iff₀ hN, Nat.cast_sub (by omega)]
    push_cast
    nlinarith
  linarith

end

end Formal
