import Mathlib

/-!
Claim C10 — anthropogenic share, paper lines 212–216.

Verbatim: "Ea (%) = (32.7 Pg/year × 100) / 760 Pg/yr = 4.3%"

Translation: the printed value 4.3 is rounded to one decimal; tolerance 0.05.
Deviations from the paper: none beyond the rounding tolerance.
-/

namespace PaperAudit.C10

def claim : Prop :=
  |(32.7 : ℝ) * 100 / 760 - 4.3| ≤ 0.05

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
  unfold claim
  rw [abs_le]; constructor <;> norm_num

end PaperAudit.C10
