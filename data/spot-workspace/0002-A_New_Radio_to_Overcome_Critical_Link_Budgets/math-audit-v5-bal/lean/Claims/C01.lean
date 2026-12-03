import Mathlib

/-!
Claim C01 — Eq. (1), §III.A, paper lines 36–43.

Verbatim: "The N × N space-time transmit matrix T_b^BF has rank one.  (T_b^BF = φ x_b, φ ∈ ℂ^{N×1}, x_b ∈ ℂ^{1×N})"

Translation: φ x_b is `Matrix.vecMulVec φ x` (outer product).
Deviations from the paper: `φ ≠ 0`, `x ≠ 0` are implicit in the paper (otherwise the rank is 0).
-/

open scoped Matrix

namespace PaperAudit.C01


def claim : Prop :=
  ∀ (N : ℕ) (φ x : Fin N → ℂ), φ ≠ 0 → x ≠ 0 → (Matrix.vecMulVec φ x).rank = 1

end PaperAudit.C01
