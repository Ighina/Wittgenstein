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
