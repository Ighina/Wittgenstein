import Mathlib

/-!
Claim C40 — Lemma 4.5 proof, sum–integral bound, §4.2, paper lines 260–270.

Verbatim: "= ∑_{j=1}^{n} (1 - j/n)^{|A^r_i|-1} (1/n) ≥ ∫_{1/n}^1 (1 - x)^{|A^r_i|-1} dx
= (1 - 1/n)^{|A^r_i|} / |A^r_i| ≥ (1 - (|A^r_i| / n)) / |A^r_i| ≥ 1 / (2|A^r_i|)
where the last inequality follows from |A^r_i|/n ≤ n^{-2/k} ≤ n^{-1/k} ≤ 1/2."

Translation: with m = |A^r_i| a positive integer and m/n ≤ 1/2 (the stated condition), the chain
asserts (1/n) · ∑_{j=1}^{n} (1 − j/n)^{m−1} ≥ 1/(2m). The intermediate integral is not part of the
statement (it is the proof route). `m - 1` is natural subtraction, harmless since m ≥ 1.
Deviations from the paper: none.
-/

namespace PaperAudit.C40

def claim : Prop :=
  ∀ (n m : ℕ), 1 ≤ m → 2 * m ≤ n →
    1 / (2 * (m : ℝ)) ≤ (∑ j ∈ Finset.Icc 1 n, (1 - (j : ℝ) / n) ^ (m - 1)) * (1 / (n : ℝ))

end PaperAudit.C40
