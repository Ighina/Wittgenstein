import Mathlib

/-!
Claim C19 — B ≥ 2, §3 proof of Theorem 3.2, line 99.

Verbatim: "Since B = (A² + (4π − A)²)/(A(4π − A)) ≥ 2"

Translation: for A ∈ (0,4π) (l. 25, l. 87).
-/

namespace PaperAudit.C19

open Real

def claim : Prop :=
  ∀ A : ℝ, 0 < A → A < 4 * π → (A ^ 2 + (4 * π - A) ^ 2) / (A * (4 * π - A)) ≥ 2

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro A hA hA4
  have h : 0 < A * (4 * Real.pi - A) := mul_pos hA (by linarith)
  rw [ge_iff_le, le_div_iff₀ h]
  nlinarith [sq_nonneg (A - 2 * Real.pi)]

end PaperAudit.C19
