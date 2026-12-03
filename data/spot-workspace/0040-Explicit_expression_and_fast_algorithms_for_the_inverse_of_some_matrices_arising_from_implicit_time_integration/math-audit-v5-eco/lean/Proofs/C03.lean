import Mathlib

/-!
Claim C03 — Lemma 2.1 proof, evaluation at x = c_j, paper lines 182-194.

Verbatim: "\prod_{k \neq i,j} (c_j - c_k), i \neq j; \sum_{m \neq i}\prod_{k \neq i,m} (c_i - c_k), i = j"

Translation: Direct.
Deviations from the paper: none (distinctness of the nodes is the paper's standing assumption).
-/

namespace PaperAudit.C03


def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i ≤ n, ∀ j ≤ n,
      (∑ m ∈ (Finset.range (n + 1)).erase i,
          ∏ k ∈ ((Finset.range (n + 1)).erase i).erase m, (c j - c k))
        = if i ≠ j then ∏ k ∈ ((Finset.range (n + 1)).erase i).erase j, (c j - c k)
          else ∑ m ∈ (Finset.range (n + 1)).erase i,
            ∏ k ∈ ((Finset.range (n + 1)).erase i).erase m, (c i - c k)

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

-- Case i = j: both sides are the same sum. Case i ≠ j: only the m = j term survives.
theorem proved : claim := by
  intro n c hc i hi j hj
  by_cases hij : i = j
  · subst hij; simp
  · rw [if_pos hij]
    have hj' : j ∈ (Finset.range (n + 1)).erase i := by
      simp [Finset.mem_erase, Finset.mem_range]; exact ⟨fun h => hij h.symm, by omega⟩
    rw [Finset.sum_eq_single j]
    · intro m hm hmj
      apply Finset.prod_eq_zero (i := j)
      · simp only [Finset.mem_erase] at hj' ⊢
        exact ⟨fun h => hmj h.symm, hj'⟩
      · simp
    · intro h; exact absurd hj' h

end PaperAudit.C03
