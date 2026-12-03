import Mathlib

/-!
Claim C38 — Lemma 4.4 proof, Chernoff tail value, §4.2, paper lines 294–298.

Verbatim: "P[X_i ≤ E[X_i]/2] ≤ e^{-E[X_i]/8} ≤ exp(-(50/8) · n^{1/k} log n)
= n^{-(50/8)n^{1/k}} ≤ 1/(2n^3)"

Translation: the last two relations, i.e. exp(−(50/8) · n^{1/k} · log n) ≤ 1/(2n³), for
natural n ≥ 2 and k ≥ 1. `log` is `Real.log` (with natural log, exp(·) = n^{−(50/8) n^{1/k}}
exactly as printed). Real powers are `Real.rpow`.
Deviations from the paper: n ≥ 2 implicit; k ≥ 1 (the section has k ≥ 2, l. 222 — this only
widens the range).
-/

namespace PaperAudit.C38

def claim : Prop :=
  ∀ (n k : ℕ), 2 ≤ n → 1 ≤ k →
    Real.exp (-(50 / 8) * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n) ≤ 1 / (2 * (n : ℝ) ^ 3)

end PaperAudit.C38
