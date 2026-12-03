import Mathlib

/-!
Claim C07 — Generalized binomial equals the binomial coefficient for c_k = k, paper lines 214-227.

Verbatim: "Setting c_n = n and c_i = i, it is clear that \binom{c_n}{c_i} is the binomial coefficient \binom{n}{i} = \frac{n!}{i!(n-i)!}"

Translation: `gb` per (2.8), (2.9) evaluated at `c k = k`, compared with `Nat.choose`.
Deviations from the paper: `1 ≤ n` implicit.
-/

namespace PaperAudit.C07

/-- Generalized binomial `binom(c_n, c_i)`: (2.8) for `0 < i < n`, (2.9) for `i = n` and `i = 0`.
Case `i = n` is tested first. -/
noncomputable def gb (n : ℕ) (c : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i = n then 1
  else if i = 0 then
    (-1 : ℝ) ^ n * (∏ k ∈ Finset.range n, (c n - c k)) / ∏ k ∈ Finset.range n, (c (n - k) - c 0)
  else
    (∏ k ∈ Finset.range n, (c n - c k)) /
      ((-1 : ℝ) ^ (n - i) * ∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k))

def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ i ≤ n, gb n (fun k => (k : ℝ)) i = (n.choose i : ℝ)

end PaperAudit.C07

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C07.lean): DO NOT EDIT ====

namespace PaperAudit.C07

-- Counterexample at n = 1, i = 0: gb evaluates to a value different from Nat.choose 1 0 = 1.
theorem refuted : ¬ claim := by
  intro h
  have := h 1 le_rfl 0 (by norm_num)
  norm_num [gb] at this

end PaperAudit.C07
