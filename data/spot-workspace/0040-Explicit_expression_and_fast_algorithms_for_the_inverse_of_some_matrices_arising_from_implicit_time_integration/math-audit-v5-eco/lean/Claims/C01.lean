import Mathlib

/-!
Claim C01 — Lemma 2.1, paper lines 125-148.

Verbatim: "\sum_{k=0}^{n} (-1)^{n-k} k c_j^{k-1} \sigma_{n-k}(c_0,...,c_{i-1},c_{i+1},...,c_n) = \prod_{k\ne j}(c_j-c_k) (i\ne j); \sum_{m\ne i}\prod_{k\ne i,m}(c_j-c_k) (i=j)"

Translation: sigma_{n-k} of the n numbers other than c_i is `Multiset.esymm` of the multiset of those values; nodes `c : ℕ → ℝ` with injectivity on `0..n`; the factor `k` kills the `k = 0` term, so ℕ-truncated `k - 1` is harmless.
Deviations from the paper: `1 ≤ n` is implicit. Reals only (paper allows complex; V is declared real).
-/

namespace PaperAudit.C01


def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i ≤ n, ∀ j ≤ n,
      (∑ k ∈ Finset.range (n + 1),
          (-1 : ℝ) ^ (n - k) * (k : ℝ) * c j ^ (k - 1) *
            Multiset.esymm (((Finset.range (n + 1)).erase i).val.map c) (n - k))
        = if i ≠ j then ∏ k ∈ (Finset.range (n + 1)).erase j, (c j - c k)
          else ∑ m ∈ (Finset.range (n + 1)).erase i,
            ∏ k ∈ ((Finset.range (n + 1)).erase i).erase m, (c j - c k)

end PaperAudit.C01
