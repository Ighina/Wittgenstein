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
