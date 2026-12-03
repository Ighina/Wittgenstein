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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Counterexample: n = 2, c = (-2, 3, 5), i = 2, j = 1 (the i ≠ j branch fails).
theorem refuted : ¬ claim := by
  intro h
  have := h 2 (by norm_num) (fun k => if k = 0 then -2 else if k = 1 then 3 else 5)
    (by
      intro a ha b hb hab
      interval_cases a <;> interval_cases b <;> simp_all <;> norm_num at hab)
    2 (by norm_num) 1 (by norm_num)
  have e : ((Finset.range (2 + 1)).erase 2).val.map
      (fun k : ℕ => if k = 0 then (-2:ℝ) else if k = 1 then 3 else 5) = (-2:ℝ) ::ₘ {3} := by
    have h2 : (Finset.range (2 + 1)).erase 2 = {0, 1} := by decide
    rw [h2]; simp
  rw [e] at this
  simp [Finset.sum_range_succ] at this
  have h3 : ((Finset.range 3).erase 1) = {0, 2} := by decide
  rw [h3] at this
  norm_num [Finset.prod_pair] at this

end PaperAudit.C01
