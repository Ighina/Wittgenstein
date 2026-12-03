import Mathlib

/-!
Claim C01 — phase-gate perturbation bound, Method, paper line 23.

Verbatim: "Observe that ||P(α) − P(α + Δα)|| = [ (1 − cos Δα)^2 + sin^2 Δα ]^{1/2} ≤ |Δα|."

Translation: P(α) = diag(1, e^{iα}) (Eq. (2)), so P(α) − P(α+Δα) = diag(0, e^{iα} − e^{i(α+Δα)}).
The operator norm of a diagonal matrix diag(0, z) is |z|; the claim is rendered on that entry:
‖e^{iα} − e^{i(α+Δα)}‖ = sqrt((1 − cos Δα)^2 + sin^2 Δα) and that quantity is ≤ |Δα|.
Deviations from the paper: the operator norm is replaced by the modulus of the only nonzero
diagonal entry (standard fact, not restated in Lean).
-/

namespace PaperAudit.C01

open Complex

def claim : Prop :=
  ∀ α Δ : ℝ,
    ‖Complex.exp ((α : ℂ) * I) - Complex.exp (((α + Δ : ℝ) : ℂ) * I)‖
        = Real.sqrt ((1 - Real.cos Δ) ^ 2 + Real.sin Δ ^ 2) ∧
      Real.sqrt ((1 - Real.cos Δ) ^ 2 + Real.sin Δ ^ 2) ≤ |Δ|

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
open Complex in
theorem proved : claim := by
  intro α Δ
  have key : (1 - Real.cos Δ) ^ 2 + Real.sin Δ ^ 2 = 2 - 2 * Real.cos Δ := by
    nlinarith [Real.sin_sq_add_cos_sq Δ]
  constructor
  · have hre : (Complex.exp ((α : ℂ) * I) - Complex.exp (((α + Δ : ℝ) : ℂ) * I)).re
        = Real.cos α - Real.cos (α + Δ) := by
      rw [Complex.sub_re, Complex.exp_ofReal_mul_I_re, Complex.exp_ofReal_mul_I_re]
    have him : (Complex.exp ((α : ℂ) * I) - Complex.exp (((α + Δ : ℝ) : ℂ) * I)).im
        = Real.sin α - Real.sin (α + Δ) := by
      rw [Complex.sub_im, Complex.exp_ofReal_mul_I_im, Complex.exp_ofReal_mul_I_im]
    rw [Complex.norm_eq_sqrt_sq_add_sq, hre, him]
    congr 1
    rw [Real.cos_add, Real.sin_add]
    nlinarith [Real.sin_sq_add_cos_sq α]
  · rw [key]
    have := Real.one_sub_sq_div_two_le_cos (x := Δ)
    calc Real.sqrt (2 - 2 * Real.cos Δ) ≤ Real.sqrt (Δ ^ 2) :=
          Real.sqrt_le_sqrt (by nlinarith)
      _ = |Δ| := Real.sqrt_sq_eq_abs Δ

end PaperAudit.C01
