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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C38.lean): DO NOT EDIT ====

namespace PaperAudit.C38

theorem proved : claim := by
  intro n k hn hk
  have hn1 : (1:ℝ) ≤ n := by exact_mod_cast (by omega : 1 ≤ n)
  have hn0 : (0:ℝ) < n := by linarith
  have hL : 0 ≤ Real.log n := Real.log_nonneg hn1
  have hN : 1 ≤ (n:ℝ) ^ ((1:ℝ)/k) := Real.one_le_rpow hn1 (by positivity)
  have h1 : Real.exp (-(50 / 8) * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n) ≤ Real.exp (-4 * Real.log n) := by
    apply Real.exp_le_exp.mpr
    nlinarith [mul_nonneg hL (sub_nonneg.mpr hN)]
  have h2 : Real.exp (-4 * Real.log n) = 1 / (n:ℝ)^4 := by
    have : Real.exp (4 * Real.log n) = (n:ℝ)^4 := by
      have := Real.exp_nat_mul (Real.log n) 4
      rw [Real.exp_log hn0] at this
      simpa using this
    rw [neg_mul, Real.exp_neg, this, one_div]
  refine h1.trans (h2.le.trans ?_)
  have h2n : (2:ℝ) ≤ n := by exact_mod_cast hn
  apply one_div_le_one_div_of_le (by positivity)
  nlinarith [pow_pos hn0 3]

end PaperAudit.C38
