import Mathlib

/-!
Claim C04 — Eq. (2.8) first equality, paper lines 198-212.

Verbatim: "\frac{\prod_{k=0}^{n-1} (c_n - c_k)}{\prod_{k=0}^{i-1} (c_i - c_k) \prod_{k=0}^{n-i-1} (c_{n-k} - c_i)} = \frac{\prod_{k=0}^{n-1} (c_n - c_k)}{(-1)^{n-i} \prod_{k \neq i}^n (c_i - c_k)}"

Translation: Direct, ℕ-indexed nodes.
Deviations from the paper: `0 < i < n` stated at l. 198.
-/

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i, 0 < i → i < n →
      (∏ k ∈ Finset.range n, (c n - c k)) /
          ((∏ k ∈ Finset.range i, (c i - c k)) *
            ∏ k ∈ Finset.range (n - i), (c (n - k) - c i))
        = (∏ k ∈ Finset.range n, (c n - c k)) /
          ((-1 : ℝ) ^ (n - i) * ∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k))

end PaperAudit.C04
