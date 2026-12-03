import Mathlib

/-!
Claim C06 — Proposition E.1, Appendix E, paper lines 461–464.

Verbatim: "Proposition E.1. For any x ∈ (0, 1), n > 0 and m ∈ ℤ^+, we have that,
(1-x)^{mx^{-1} log(n)} ≤ n^{-m}"

Translation: `log` is `Real.log` (the paper allows base 2 or e, l. 477; the statement is
base-independent in form since both sides are powers). Real powers are `Real.rpow`.
`x, n` are real, `m` a positive natural number.
Deviations from the paper: none.
-/

namespace PaperAudit.C06

def claim : Prop :=
  ∀ (x n : ℝ) (m : ℕ), 0 < x → x < 1 → 0 < n → 1 ≤ m →
    (1 - x) ^ ((m : ℝ) * x⁻¹ * Real.log n) ≤ n ^ (-(m : ℝ))

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
theorem refuted : ¬ claim := by
  intro h
  have h2 := h (1/2) (1/2) 1 (by norm_num) (by norm_num) (by norm_num) le_rfl
  have hl := Real.log_two_gt_d9
  have e1 : (1 - (1/2:ℝ)) = 1/2 := by norm_num
  rw [e1, Real.rpow_def_of_pos (by norm_num), Real.rpow_def_of_pos (by norm_num),
    Real.exp_le_exp] at h2
  have e2 : Real.log (1/2:ℝ) = - Real.log 2 := by simp
  rw [e2] at h2
  norm_num at h2
  nlinarith

end PaperAudit.C06
