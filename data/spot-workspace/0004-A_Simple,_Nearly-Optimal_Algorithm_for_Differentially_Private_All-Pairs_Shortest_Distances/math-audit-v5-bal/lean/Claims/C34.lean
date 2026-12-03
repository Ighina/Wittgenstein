import Mathlib

/-!
Claim C34 — Lemma 4.3 proof, probability identity, §4.2, paper lines 240–243.

Verbatim: "Now, suppose that 1 ≤ i < k-1 ... hence,
P[u ∈ A^r_i] = n^{-(i+2)/k} + (1-n^{-(i+2)/k}) · (n^{1-(i+1)/k} - n^{1-(i+2)/k}) /
(n - n^{1-(i+2)/k}) = n^{-(i+1)/k}"

Translation: the displayed algebraic identity, for natural numbers n ≥ 2 and k, i with
1 ≤ i < k − 1 (the inductive step's range). Powers with real exponents are `Real.rpow`.
Deviations from the paper: n ≥ 2 implicit (n = |V|; needed so that the denominator is
non-zero).
-/

namespace PaperAudit.C34

def claim : Prop :=
  ∀ (n k i : ℕ), 2 ≤ n → 1 ≤ i → i + 1 < k →
    (n : ℝ) ^ (-((i : ℝ) + 2) / k) +
        (1 - (n : ℝ) ^ (-((i : ℝ) + 2) / k)) *
          (((n : ℝ) ^ (1 - ((i : ℝ) + 1) / k) - (n : ℝ) ^ (1 - ((i : ℝ) + 2) / k)) /
            ((n : ℝ) - (n : ℝ) ^ (1 - ((i : ℝ) + 2) / k))) =
      (n : ℝ) ^ (-((i : ℝ) + 1) / k)

end PaperAudit.C34
