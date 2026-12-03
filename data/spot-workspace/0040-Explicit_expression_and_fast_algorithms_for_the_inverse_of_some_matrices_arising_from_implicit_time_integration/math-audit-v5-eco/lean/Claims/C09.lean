import Mathlib

/-!
Claim C09 — Remark 1 diagonal identity, paper lines 286-290.

Verbatim: "\sum_{k=0, k \neq i}^n \frac{1}{i - k} = \sum_{p=1}^i \frac{1}{p} - \sum_{p=1}^{n-i} \frac{1}{p}"

Translation: Direct, over ℝ.
Deviations from the paper: none.
-/

namespace PaperAudit.C09


def claim : Prop :=
  ∀ (n i : ℕ), i ≤ n →
    ∑ k ∈ (Finset.range (n + 1)).erase i, (1 : ℝ) / ((i : ℝ) - (k : ℝ))
      = (∑ p ∈ Finset.Icc 1 i, (1 : ℝ) / p) - ∑ p ∈ Finset.Icc 1 (n - i), (1 : ℝ) / p

end PaperAudit.C09
