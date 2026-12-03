import Mathlib

/-!
Claim C12 — exp(−70) ≤ 10^{−30}, Analysis, paper line 82.

Verbatim: "≤ exp(−70) ≤ 10^{-30},"

Translation: `Real.exp (-70) ≤ 1 / 10 ^ 30`.
Deviations from the paper: none.
-/

namespace PaperAudit.C12

def claim : Prop :=
  Real.exp (-70) ≤ 1 / (10 : ℝ) ^ 30

end PaperAudit.C12

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

theorem proved : claim := by
  unfold claim
  have h1 : (2.7182818283 : ℝ) < Real.exp 1 := Real.exp_one_gt_d9
  have h2 : (2.7182818283 : ℝ) ^ 70 ≤ Real.exp 1 ^ 70 :=
    pow_le_pow_left₀ (by norm_num) h1.le 70
  have h3 : Real.exp 70 = Real.exp 1 ^ 70 := by
    rw [← Real.exp_nat_mul]; norm_num
  have h4 : (10 : ℝ) ^ 30 ≤ Real.exp 70 := by
    rw [h3]; refine le_trans ?_ h2; norm_num
  rw [Real.exp_neg]
  exact one_div (10 ^ 30 : ℝ) ▸ inv_anti₀ (by positivity) h4

end PaperAudit.C12
