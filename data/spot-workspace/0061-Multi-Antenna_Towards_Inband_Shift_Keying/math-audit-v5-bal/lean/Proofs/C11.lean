import Mathlib

/-!
Claim C11 — Eq. (4), second display (φ_l), §II, paper lines 67–72.

Verbatim: "φ_l(s) = π/2 − φ(s) = { 0 for s = 0 ; π for s = 1 }"

Translation: φ from eq. (3): `phi false = π/2` (s = 0), `phi true = -π/2` (s = 1). The claim is
the closed form of φ_l at both symbol values.
Deviations from the paper: none.
-/

namespace PaperAudit.C11

/-- The MSK mapping of eq. (3); `false` is s = 0, `true` is s = 1. -/
noncomputable def phi : Bool → ℝ
  | false => Real.pi / 2
  | true => -(Real.pi / 2)

def claim : Prop :=
  Real.pi / 2 - phi false = 0 ∧ Real.pi / 2 - phi true = Real.pi

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim phi
  constructor <;> ring

end PaperAudit.C11
