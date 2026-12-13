import Mathlib

/-!
# Proposition 6 (theory.md §4.9): coverage of anomaly lengths

`L = 512`, resolutions `K = {1,2,4,8,16,32}`. An anomaly of `ℓ` original points lasts `ℓ/k`
points at resolution `k`; the prior's segment lengths are `[4, L/2] = [4, 256]`.

The length at resolution `k` is the real number `ℓ/k` (no rounding). A remark at the end
records what changes when `ℓ/k` is rounded down.
-/

namespace Formal

/-- The resolutions of the pipeline. -/
def resolutions : Finset ℕ := {1, 2, 4, 8, 16, 32}

/-- **Proposition 6**: an anomaly of (real) length `ℓ` falls in `[4, 256]` at some resolution
of `{1,2,4,8,16,32}` if and only if `4 ≤ ℓ ≤ 8192`. -/
theorem prop6_coverage (ℓ : ℝ) :
    (∃ k ∈ resolutions, 4 ≤ ℓ / (k : ℝ) ∧ ℓ / (k : ℝ) ≤ 256) ↔ 4 ≤ ℓ ∧ ℓ ≤ 8192 := by
  constructor
  · rintro ⟨k, hk, h1, h2⟩
    simp only [resolutions, Finset.mem_insert, Finset.mem_singleton] at hk
    rcases hk with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num at h1 h2 <;>
      constructor <;> linarith
  · rintro ⟨h1, h2⟩
    by_cases c1 : ℓ ≤ 256
    · exact ⟨1, by decide, by norm_num; exact ⟨h1, c1⟩⟩
    by_cases c2 : ℓ ≤ 512
    · exact ⟨2, by decide, by norm_num; constructor <;> linarith⟩
    by_cases c3 : ℓ ≤ 1024
    · exact ⟨4, by decide, by norm_num; constructor <;> linarith⟩
    by_cases c4 : ℓ ≤ 2048
    · exact ⟨8, by decide, by norm_num; constructor <;> linarith⟩
    by_cases c5 : ℓ ≤ 4096
    · exact ⟨16, by decide, by norm_num; constructor <;> linarith⟩
    · exact ⟨32, by decide, by norm_num; constructor <;> linarith⟩

/-- **Proposition 6**, the union of the intervals: `⋃_k [4k, 256k] = [4, 8192]` as sets of
reals. -/
theorem prop6_union_intervals :
    (⋃ k ∈ resolutions, Set.Icc (4 * (k : ℝ)) (256 * (k : ℝ))) = Set.Icc (4 : ℝ) 8192 := by
  ext ℓ
  simp only [Set.mem_iUnion, Set.mem_Icc, exists_prop]
  rw [← prop6_coverage ℓ]
  refine exists_congr fun k => and_congr_right fun hk => ?_
  have hk0 : (0 : ℝ) < k := by
    simp only [resolutions, Finset.mem_insert, Finset.mem_singleton] at hk
    rcases hk with rfl | rfl | rfl | rfl | rfl | rfl <;> norm_num
  rw [le_div_iff₀ hk0, div_le_iff₀ hk0]

/-- **Proposition 6**, single resolution: with `k = 1` only, the range ends at 256. -/
theorem prop6_single_resolution (ℓ : ℝ) :
    (4 ≤ ℓ / ((1 : ℕ) : ℝ) ∧ ℓ / ((1 : ℕ) : ℝ) ≤ 256) ↔ 4 ≤ ℓ ∧ ℓ ≤ 256 := by
  simp

/-- Consecutive intervals overlap: `256 k ≥ 4 (2k)`, the step used in the paper's proof. -/
theorem prop6_overlap (k : ℝ) (hk : 0 ≤ k) : 4 * (2 * k) ≤ 256 * k := by linarith

/-- Remark (not in the paper): if the length at resolution `k` is the *rounded-down* integer
`⌊ℓ/k⌋`, the covered range is `[4, 8223]`, not `[4, 8192]`; the "only if" direction of
Proposition 6 needs the unrounded length. -/
theorem prop6_coverage_floor (ℓ : ℕ) :
    (∃ k ∈ resolutions, 4 ≤ ℓ / k ∧ ℓ / k ≤ 256) ↔ 4 ≤ ℓ ∧ ℓ ≤ 8223 := by
  constructor
  · rintro ⟨k, hk, h1, h2⟩
    simp only [resolutions, Finset.mem_insert, Finset.mem_singleton] at hk
    rcases hk with rfl | rfl | rfl | rfl | rfl | rfl <;> omega
  · rintro ⟨h1, h2⟩
    by_cases c1 : ℓ ≤ 256
    · exact ⟨1, by decide, by omega⟩
    by_cases c2 : ℓ ≤ 512
    · exact ⟨2, by decide, by omega⟩
    by_cases c3 : ℓ ≤ 1024
    · exact ⟨4, by decide, by omega⟩
    by_cases c4 : ℓ ≤ 2048
    · exact ⟨8, by decide, by omega⟩
    by_cases c5 : ℓ ≤ 4096
    · exact ⟨16, by decide, by omega⟩
    · exact ⟨32, by decide, by omega⟩

end Formal
