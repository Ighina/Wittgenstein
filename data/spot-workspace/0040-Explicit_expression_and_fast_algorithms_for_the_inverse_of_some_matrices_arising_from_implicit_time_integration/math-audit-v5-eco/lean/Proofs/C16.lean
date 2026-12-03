import Mathlib

/-!
Claim C16 — Eq. (3.10), paper lines 518-529.

Verbatim: "\frac{\psi(c_{i+1})}{\psi(c_i)} = -\prod_{k \neq i,i+1}^n \frac{(c_{i+1} - c_k)}{(c_i - c_k)}"

Translation: Section-3 reading `psi(c_i) = ∏_{k≠i}(c_i-c_k)` (3.3).
Deviations from the paper: `0 ≤ i < n` as in the definition of g~.
-/

namespace PaperAudit.C16


def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i, i < n →
      (∏ k ∈ (Finset.range (n + 1)).erase (i + 1), (c (i + 1) - c k)) /
          (∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k))
        = -∏ k ∈ ((Finset.range (n + 1)).erase i).erase (i + 1), ((c (i + 1) - c k) / (c i - c k))

end PaperAudit.C16

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16

theorem proved : claim := by
  intro n c hc i hi
  have hne : c i ≠ c (i+1) := fun h => by
    have := hc i (by omega) (i+1) (by omega) h; omega
  have hmem1 : i ∈ (Finset.range (n + 1)).erase (i + 1) := by simp; omega
  have hmem2 : (i+1) ∈ (Finset.range (n + 1)).erase i := by simp; omega
  have e1 := (Finset.mul_prod_erase _ (fun k => c (i+1) - c k) hmem1).symm
  have e2 := (Finset.mul_prod_erase _ (fun k => c i - c k) hmem2).symm
  rw [Finset.erase_right_comm] at e1
  rw [e1, e2, Finset.prod_div_distrib]
  have h1 : c i - c (i+1) ≠ 0 := sub_ne_zero.mpr hne
  have h2 : c (i+1) - c i = -(c i - c (i+1)) := by ring
  have hQ : ∏ k ∈ ((Finset.range (n + 1)).erase i).erase (i+1), (c i - c k) ≠ 0 := by
    rw [Finset.prod_ne_zero_iff]
    intro k hk
    simp at hk
    refine sub_ne_zero.mpr fun h => ?_
    have := hc i (by omega) k (by omega) h; omega
  rw [h2]
  field_simp

end PaperAudit.C16
