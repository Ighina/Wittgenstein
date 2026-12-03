import Mathlib

/-!
Claim C40 — 2^{7/9} < 1.715, Theorem 5, paper line 202.

Verbatim: "in O*(2^{7n/9}) = O(1.715^n) time"

Translation: O*(2^{7n/9}) ⊆ O(1.715^n) requires 2^{7/9} < 1.715 (strict, to absorb the
poly(n) factor). Stated as `(2 : ℝ) ^ ((7 : ℝ) / 9) < 1.715`.
Deviations from the paper: none.
-/

namespace PaperAudit.C40

def claim : Prop :=
  (2 : ℝ) ^ ((7 : ℝ) / 9) < 1.715

end PaperAudit.C40

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C40.lean): DO NOT EDIT ====

namespace PaperAudit.C40

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim
  have h0 : (0:ℝ) ≤ (2:ℝ) ^ ((7:ℝ)/9) := by positivity
  have h9 : ((2:ℝ) ^ ((7:ℝ)/9)) ^ 9 = 128 := by
    rw [← Real.rpow_natCast, ← Real.rpow_mul (by norm_num)]
    norm_num
  refine lt_of_pow_lt_pow_left₀ 9 (by norm_num) ?_
  rw [h9]; norm_num

end PaperAudit.C40
