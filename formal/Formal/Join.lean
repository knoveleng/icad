import Mathlib
import Formal.Coverage

/-!
# Theorem 1, Corollaries 2 and 3 (theory.md §4.11.1): windows crossing a join

Positions are natural numbers `1, …, n`; the prefix is `{1, …, b}` and the test is
`{b+1, …, n}` with `n = b + m`. A window of length `L` starting at `u` covers
`{u, …, u+L-1}`.
-/

open Finset

namespace Formal

/-- `u` is an admissible window start in a sequence of length `n`: `1 ≤ u` and
`u + L - 1 ≤ n`. -/
def IsWindow (n L u : ℕ) : Prop := 1 ≤ u ∧ u + L ≤ n + 1

/-- Position `t` lies in the window starting at `u`. -/
def InWindow (L u t : ℕ) : Prop := u ≤ t ∧ t < u + L

/-- The window starting at `u` contains points on both sides of the join after `b`. -/
def Crossing (b L u : ℕ) : Prop :=
  ∃ p t, InWindow L u p ∧ InWindow L u t ∧ p ≤ b ∧ b < t

theorem crossing_iff (b L u : ℕ) : Crossing b L u ↔ u ≤ b ∧ b + 1 < u + L := by
  unfold Crossing InWindow
  constructor
  · rintro ⟨p, t, hp, ht, hpb, hbt⟩
    omega
  · rintro ⟨h1, h2⟩
    exact ⟨u, b + 1, by omega, by omega, h1, by omega⟩

/-- **Theorem 1 (1)**: if the test is shorter than a window (`m < L`), every window that
contains a test point is crossing. -/
theorem thm1_part1 (n b m L u t : ℕ) (hn : n = b + m) (hm : m < L)
    (hu : IsWindow n L u) (ht : InWindow L u t) (hbt : b < t) :
    Crossing b L u := by
  rw [crossing_iff]
  unfold IsWindow at hu
  unfold InWindow at ht
  omega

/-- **Theorem 1 (2)**, offsets: a test point at offset `j` after the join that lies in a
crossing window has `j ≤ L - 1`. -/
theorem thm1_part2 (b L u j : ℕ) (hc : Crossing b L u) (hj : InWindow L u (b + j)) :
    j ≤ L - 1 := by
  rw [crossing_iff] at hc
  unfold InWindow at hj
  omega

open Classical in
/-- **Theorem 1 (2)**, count: at most `L - 1` test offsets lie in some crossing window. -/
theorem thm1_part2_count (n b m L : ℕ) :
    ((Finset.Icc 1 m).filter fun j =>
        ∃ u, IsWindow n L u ∧ Crossing b L u ∧ InWindow L u (b + j)).card ≤ L - 1 := by
  have hsub : ((Finset.Icc 1 m).filter fun j =>
        ∃ u, IsWindow n L u ∧ Crossing b L u ∧ InWindow L u (b + j)) ⊆ Finset.Icc 1 (L - 1) := by
    intro j hj
    rw [Finset.mem_filter, Finset.mem_Icc] at hj
    obtain ⟨⟨h1, _⟩, u, _, hc, hin⟩ := hj
    rw [Finset.mem_Icc]
    exact ⟨h1, thm1_part2 b L u j hc hin⟩
  have h := Finset.card_le_card hsub
  rw [Nat.card_Icc] at h
  omega

open Classical in
/-- **Theorem 1 (2)**, fraction: at most a fraction `(L-1)/m` of the test points is affected. -/
theorem thm1_part2_fraction (n b m L : ℕ) (hL : 1 ≤ L) :
    (((Finset.Icc 1 m).filter fun j =>
        ∃ u, IsWindow n L u ∧ Crossing b L u ∧ InWindow L u (b + j)).card : ℝ) / m
      ≤ ((L : ℝ) - 1) / m := by
  have h := thm1_part2_count n b m L
  have h' : (((Finset.Icc 1 m).filter fun j =>
        ∃ u, IsWindow n L u ∧ Crossing b L u ∧ InWindow L u (b + j)).card : ℝ) ≤ (L : ℝ) - 1 := by
    have : (((L - 1 : ℕ)) : ℝ) = (L : ℝ) - 1 := by rw [Nat.cast_sub hL]; simp
    rw [← this]
    exact_mod_cast h
  exact div_le_div_of_nonneg_right h' (Nat.cast_nonneg m)

open Classical in
/-- **Theorem 1 (3)**, all windows containing the test point at offset `j`: there are `L`
of them, provided `L ≤ b + j` and `j + L - 1 ≤ m`. -/
theorem thm1_part3_total (n b m L j : ℕ) (hn : n = b + m)
    (hbj : L ≤ b + j) (hmj : j + L ≤ m + 1) :
    ((Finset.Icc 1 n).filter fun u => IsWindow n L u ∧ InWindow L u (b + j)).card = L := by
  have : ((Finset.Icc 1 n).filter fun u => IsWindow n L u ∧ InWindow L u (b + j))
      = Finset.Icc (b + j + 1 - L) (b + j) := by
    ext u
    rw [Finset.mem_filter, Finset.mem_Icc, Finset.mem_Icc]
    unfold IsWindow InWindow
    omega
  rw [this, Nat.card_Icc]
  omega

open Classical in
/-- **Theorem 1 (3)**, crossing windows containing the test point at offset `j ≥ 1`: there are
`L - j` of them, provided `L ≤ b + j` and `j + L - 1 ≤ m`. -/
theorem thm1_part3_crossing (n b m L j : ℕ) (hn : n = b + m) (hj1 : 1 ≤ j)
    (hbj : L ≤ b + j) (hmj : j + L ≤ m + 1) :
    ((Finset.Icc 1 n).filter fun u =>
        IsWindow n L u ∧ InWindow L u (b + j) ∧ Crossing b L u).card = L - j := by
  have : ((Finset.Icc 1 n).filter fun u =>
        IsWindow n L u ∧ InWindow L u (b + j) ∧ Crossing b L u)
      = Finset.Icc (b + j + 1 - L) b := by
    ext u
    rw [Finset.mem_filter, Finset.mem_Icc, Finset.mem_Icc, crossing_iff]
    unfold IsWindow InWindow
    omega
  rw [this, Nat.card_Icc]
  omega

open Classical in
/-- **Theorem 1 (3)** as stated in the paper: with `b ≥ L`, `m ≥ 2L` and `1 ≤ j ≤ L - 1`, the
fraction of the windows containing the test point at offset `j` that are crossing is
`(L - j)/L`. -/
theorem thm1_part3 (n b m L j : ℕ) (hn : n = b + m) (hb : L ≤ b) (hm : 2 * L ≤ m)
    (hj1 : 1 ≤ j) (hjL : j ≤ L - 1) :
    (((Finset.Icc 1 n).filter fun u =>
        IsWindow n L u ∧ InWindow L u (b + j) ∧ Crossing b L u).card : ℝ)
      / (((Finset.Icc 1 n).filter fun u => IsWindow n L u ∧ InWindow L u (b + j)).card : ℝ)
      = ((L : ℝ) - j) / L := by
  rw [thm1_part3_total n b m L j hn (by omega) (by omega),
    thm1_part3_crossing n b m L j hn hj1 (by omega) (by omega),
    Nat.cast_sub (by omega)]

/-! ## Corollary 2 -/

/-- **Corollary 2**: at resolution `k` the test has `⌊m/k⌋` points, and this is shorter than a
window exactly when `m < kL`. -/
theorem cor2_short_iff (m k L : ℕ) (hk : 0 < k) : m / k < L ↔ m < k * L := by
  rw [Nat.div_lt_iff_lt_mul hk, Nat.mul_comm]

/-- **Corollary 2**: at every resolution `k` with `m < kL`, every window (in the downsampled
sequence of `b' + ⌊m/k⌋` points) that contains a test point is crossing. -/
theorem cor2_every_window_crossing (b' m k L u t : ℕ) (hk : 0 < k) (hm : m < k * L)
    (hu : IsWindow (b' + m / k) L u) (ht : InWindow L u t) (hbt : b' < t) :
    Crossing b' L u :=
  thm1_part1 (b' + m / k) b' (m / k) L u t rfl ((cor2_short_iff m k L hk).2 hm) hu ht hbt

/-- **Corollary 2**, table row `m = 1024`: case 1 holds exactly at `k = 4, 8, 16, 32`. -/
theorem cor2_table_1024 :
    resolutions.filter (fun k => 1024 < k * 512) = {4, 8, 16, 32} := by decide

/-- **Corollary 2**, table row `m = 4096`: case 1 holds exactly at `k = 16, 32`. -/
theorem cor2_table_4096 :
    resolutions.filter (fun k => 4096 < k * 512) = {16, 32} := by decide

/-- **Corollary 2**, table row `m = 16384`: case 1 holds at no resolution. -/
theorem cor2_table_16384 :
    resolutions.filter (fun k => 16384 < k * 512) = ∅ := by decide

/-- **Corollary 2**, table row `m ≥ 32768`: case 1 holds at no resolution, and at every
resolution the affected share `(L-1)/⌊m/k⌋` of the test is at most one half. -/
theorem cor2_table_large (m k : ℕ) (hm : 32768 ≤ m) (hk : k ∈ resolutions) :
    ¬ (m < k * 512) ∧ 2 * (512 - 1) ≤ m / k := by
  simp only [resolutions, Finset.mem_insert, Finset.mem_singleton] at hk
  rcases hk with rfl | rfl | rfl | rfl | rfl | rfl <;> omega

/-! ## Corollary 3 -/

/-- **Corollary 3**, window-averaged score: if `L - j` of the `L` windows give `pHi` and the
other `j` give `pLo`, the average is `pLo + (pHi - pLo) (L - j)/L`. -/
theorem cor3_window_average (pLo pHi : ℝ) (L j : ℕ) (hL : 0 < L) (hj : j ≤ L) :
    (((L - j : ℕ) : ℝ) * pHi + (j : ℝ) * pLo) / L
      = pLo + (pHi - pLo) * ((((L - j : ℕ) : ℝ)) / L) := by
  have hL' : (L : ℝ) ≠ 0 := by exact_mod_cast hL.ne'
  rw [Nat.cast_sub hj]
  field_simp
  ring

/-- The ramp of resolution `k` in original time: the point at offset `j` has offset `⌈j/k⌉`
at resolution `k`, and weight `w = (L - ⌈j/k⌉)/L` (zero beyond the ramp). -/
noncomputable def ramp (pLo pHi : ℝ) (L k j : ℕ) : ℝ :=
  pLo + (pHi - pLo) * ((((L - (j + k - 1) / k : ℕ) : ℝ)) / L)

/-- **Corollary 3**: each ramp is non-increasing in the offset `j`. -/
theorem cor3_ramp_antitone (pLo pHi : ℝ) (h : pLo ≤ pHi) (L k : ℕ) :
    Antitone (ramp pLo pHi L k) := by
  intro i j hij
  unfold ramp
  have h1 : (i + k - 1) / k ≤ (j + k - 1) / k := Nat.div_le_div_right (by omega)
  have h2 : (((L - (j + k - 1) / k : ℕ) : ℝ)) ≤ (((L - (i + k - 1) / k : ℕ) : ℝ)) := by
    exact_mod_cast Nat.sub_le_sub_left h1 L
  have h3 : (((L - (j + k - 1) / k : ℕ) : ℝ)) / L ≤ (((L - (i + k - 1) / k : ℕ) : ℝ)) / L :=
    div_le_div_of_nonneg_right h2 (Nat.cast_nonneg L)
  have h4 := mul_le_mul_of_nonneg_left h3 (sub_nonneg.2 h)
  linarith

/-- **Corollary 3**: the average over resolutions of the ramps is non-increasing in `j`. -/
theorem cor3_average_antitone (pLo pHi : ℝ) (h : pLo ≤ pHi) (L : ℕ) (Ks : Finset ℕ) :
    Antitone (fun j => (∑ k ∈ Ks, ramp pLo pHi L k j) / (Ks.card : ℝ)) := by
  intro i j hij
  exact div_le_div_of_nonneg_right
    (Finset.sum_le_sum fun k _ => cor3_ramp_antitone pLo pHi h L k hij) (Nat.cast_nonneg _)

end Formal
