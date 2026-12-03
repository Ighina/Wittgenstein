import Mathlib

/-!
Claim C03 — Eq. (2), §III.A, paper lines 45–50.

Verbatim: "h T_b^BF = h φ x_b."

Translation: h is a row vector, so h·M is `Matrix.vecMul h M`; hφ is the scalar `h ⬝ᵥ φ`.
Deviations from the paper: none
-/

open scoped Matrix

namespace PaperAudit.C03


def claim : Prop :=
  ∀ (N : ℕ) (h φ x : Fin N → ℂ),
    Matrix.vecMul h (Matrix.vecMulVec φ x) = (h ⬝ᵥ φ) • x

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro N h φ x
  ext j
  simp [Matrix.vecMul, Matrix.vecMulVec, dotProduct, Finset.sum_mul, mul_assoc]

end PaperAudit.C03
