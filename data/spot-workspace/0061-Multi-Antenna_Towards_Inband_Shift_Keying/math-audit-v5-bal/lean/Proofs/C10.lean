import Mathlib

/-!
Claim C10 — Eq. (4), first display (φ_u), §II, paper lines 60–66.

Verbatim: "φ_u(s) = φ(s) − π/2 = { 0 for s = 0 ; −π for s = 1 }"

Translation: φ from eq. (3): `phi false = π/2` (s = 0), `phi true = -π/2` (s = 1). The claim is
the closed form of φ_u at both symbol values.
Deviations from the paper: none.
-/

namespace PaperAudit.C10

/-- The MSK mapping of eq. (3); `false` is s = 0, `true` is s = 1. -/
noncomputable def phi : Bool → ℝ
  | false => Real.pi / 2
  | true => -(Real.pi / 2)

def claim : Prop :=
  phi false - Real.pi / 2 = 0 ∧ phi true - Real.pi / 2 = -Real.pi

end PaperAudit.C10

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C10.lean): DO NOT EDIT ====

namespace PaperAudit.C10

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim phi
  constructor <;> ring

end PaperAudit.C10
