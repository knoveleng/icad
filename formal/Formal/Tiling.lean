import Mathlib
import Formal.Join

/-!
# Proposition 8 (theory.md §4.11.1): tiling the two sides of the join separately

A side is an interval of positions `{lo, …, hi}`. Its window starts are
`{lo, lo+s, lo+2s, …}` (as long as the window fits) together with the end-aligned start
`hi - L + 1`.
-/

namespace Formal

/-- Window starts of one side `{lo, …, hi}` with stride `s` and window length `L`. -/
def sideStarts (lo hi s L : ℕ) : Set ℕ :=
  {u | (∃ i, u = lo + i * s ∧ u + L ≤ hi + 1) ∨ u + L = hi + 1}

/-- Every window of a side lies inside the side, when the side holds a window. -/
theorem sideStarts_within (lo hi s L u : ℕ) (hlen : lo + L ≤ hi + 1)
    (hu : u ∈ sideStarts lo hi s L) : lo ≤ u ∧ u + L ≤ hi + 1 := by
  rcases hu with ⟨i, rfl, h⟩ | h
  · exact ⟨Nat.le_add_right _ _, h⟩
  · omega

/-- Every point of a side is covered by a window of the side, when `1 ≤ s ≤ L` and the side
holds a window. -/
theorem sideStarts_cover (lo hi s L t : ℕ) (hs : 1 ≤ s) (hsL : s ≤ L) (hlen : lo + L ≤ hi + 1)
    (hlo : lo ≤ t) (hhi : t ≤ hi) :
    ∃ u ∈ sideStarts lo hi s L, InWindow L u t := by
  by_cases h : hi + 1 ≤ t + L
  · exact ⟨hi + 1 - L, Or.inr (by omega), by unfold InWindow; omega⟩
  · have h1 : (t - lo) / s * s ≤ t - lo := Nat.div_mul_le_self _ _
    have h2 : t - lo < (t - lo) / s * s + s := Nat.lt_div_mul_add hs
    refine ⟨lo + (t - lo) / s * s, Or.inl ⟨(t - lo) / s, rfl, ?_⟩, ?_⟩
    · generalize (t - lo) / s * s = q at h1 h2
      omega
    · unfold InWindow
      generalize (t - lo) / s * s = q at h1 h2
      omega

/-- **Proposition 8**, no crossing: with `b ≥ L` and `m ≥ L`, every window of the separate
tiling is admissible and none is crossing. -/
theorem prop8_no_crossing (n b m L s u : ℕ) (hn : n = b + m) (hb : L ≤ b) (hm : L ≤ m)
    (hu : u ∈ sideStarts 1 b s L ∪ sideStarts (b + 1) n s L) :
    IsWindow n L u ∧ ¬ Crossing b L u := by
  rw [crossing_iff]
  unfold IsWindow
  rcases hu with hu | hu
  · have := sideStarts_within 1 b s L u (by omega) hu
    omega
  · have := sideStarts_within (b + 1) n s L u (by omega) hu
    omega

/-- **Proposition 8**, coverage: every point of the sequence is covered by a window of the
separate tiling (stride `1 ≤ s ≤ L`). -/
theorem prop8_cover (n b m L s t : ℕ) (hn : n = b + m) (hb : L ≤ b) (hm : L ≤ m)
    (hs : 1 ≤ s) (hsL : s ≤ L) (ht1 : 1 ≤ t) (htn : t ≤ n) :
    ∃ u ∈ sideStarts 1 b s L ∪ sideStarts (b + 1) n s L, InWindow L u t := by
  by_cases h : t ≤ b
  · obtain ⟨u, hu, hin⟩ := sideStarts_cover 1 b s L t hs hsL (by omega) ht1 h
    exact ⟨u, Or.inl hu, hin⟩
  · obtain ⟨u, hu, hin⟩ := sideStarts_cover (b + 1) n s L t hs hsL (by omega) (by omega) htn
    exact ⟨u, Or.inr hu, hin⟩

/-- **Proposition 8**, last claim: where the test is shorter than one window (`m < L`), no
admissible window can contain a test point without crossing, so no such tiling exists. -/
theorem prop8_no_tiling_short_test (n b m L u t : ℕ) (hn : n = b + m) (hm : m < L)
    (hu : IsWindow n L u) (ht : InWindow L u t) (hbt : b < t) :
    Crossing b L u :=
  thm1_part1 n b m L u t hn hm hu ht hbt

end Formal
