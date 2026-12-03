import Mathlib

/-!
Claim C15 — Theorem 2.1.16, Steps 1–2 (Hodge-number bookkeeping), §2.1, paper lines 204–210.

Verbatim: "h^{0,k}(X) = \sum_{i=0}^k h^{k-i}(R^i\pi_*\mathcal{O}_X). When k is odd h^{0,k} = 0 and
when k is even h^{0,k} = 1. We see immediately that H^j(R^i\pi_*\mathcal{O}_X) = 0 when i + j is
odd. When k is even, there is exactly one i ≤ k such that H^{k-i}(R^i\pi_*\mathcal{O}_X) is
non-zero. Step 2. We will show that H^i(R^i\pi_*\mathcal{O}_X) does not vanish. This will complete
the proof."

Translation: `a j i` is the dimension h^j(R^i π_* O_X) ∈ ℕ. The degeneration formula is taken as
hypothesis for 0 ≤ k ≤ 2n (h^{0,k}(X) = 1 for even k ≤ 2n, 0 for odd k, X irreducible
hyperkähler of dimension 2n). Step 2's output a i i ≠ 0 (i ≤ n) is a hypothesis. The conclusion
"cohomology as for ℙⁿ" for 0 ≤ i, j ≤ n is: a j i = 1 if i = j, else 0.
`k - i` is truncated subtraction but i ≤ k throughout `Finset.range (k+1)`.
Deviations from the paper: the range i, j ≤ n (dim B = n, implicit) is made explicit.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (n : ℕ) (a : ℕ → ℕ → ℕ),
    (∀ k, k ≤ 2 * n →
      (∑ i ∈ Finset.range (k + 1), a (k - i) i) = if Even k then 1 else 0) →
    (∀ i, i ≤ n → a i i ≠ 0) →
    ∀ i j, i ≤ n → j ≤ n → a j i = if i = j then 1 else 0

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

theorem proved : claim := by
  intro n a hsum hdiag i j hi hj
  -- antidiagonal facts
  have key : ∀ k, k ≤ 2 * n → ∀ i ≤ k, a (k - i) i ≠ 0 → Even k ∧ (a (k - i) i = 1) := by
    intro k hk i hik hne
    have hs := hsum k hk
    by_cases hev : Even k
    · refine ⟨hev, ?_⟩
      rw [if_pos hev] at hs
      have hmem : i ∈ Finset.range (k + 1) := Finset.mem_range.2 (by omega)
      have := Finset.add_sum_erase _ (fun i => a (k - i) i) hmem
      omega
    · rw [if_neg hev] at hs
      exact absurd (Finset.sum_eq_zero_iff.1 hs i (Finset.mem_range.2 (by omega))) hne
  by_cases hij : i = j
  · subst hij
    rw [if_pos rfl]
    have := key (2 * i) (by omega) i (by omega) (by simpa [two_mul] using hdiag i hi)
    simpa [two_mul] using this.2
  · rw [if_neg hij]
    by_contra hne
    have hk : j + i ≤ 2 * n := by omega
    obtain ⟨hev, hone⟩ := key (j + i) hk i (by omega) (by simpa using hne)
    obtain ⟨m, hm⟩ := hev
    have hmn : m ≤ n := by omega
    have hd := key (j + i) hk m (by omega) (by
      have : j + i - m = m := by omega
      rw [this]; exact hdiag m hmn)
    have hs := hsum (j + i) hk
    rw [if_pos ⟨m, hm⟩] at hs
    have h2 : j + i - m = m := by omega
    have hmem1 : i ∈ Finset.range (j + i + 1) := Finset.mem_range.2 (by omega)
    have hmem2 : m ∈ Finset.range (j + i + 1) := Finset.mem_range.2 (by omega)
    have hmi : m ≠ i := by omega
    have hsub : ({i, m} : Finset ℕ) ⊆ Finset.range (j + i + 1) := by
      intro x hx; simp at hx; rcases hx with rfl | rfl <;> assumption
    have := Finset.sum_le_sum_of_subset (f := fun x => a (j + i - x) x) hsub
    rw [Finset.sum_pair (Ne.symm hmi)] at this
    have e1 : a (j + i - i) i = 1 := hone
    have e2 : a (j + i - m) m = 1 := hd.2
    omega

end PaperAudit.C15
