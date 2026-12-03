import Mathlib

/-!
Claim C18 — §V, paper line 154.

Verbatim: "In order to cope with the spectral mask, we set T = 18.375. This results in a subcarrier spacing of 5.74 MHz."

Translation: Spacing = sample rate / N = (T / symbol period) / N, in MHz, with symbol period 200 ns and N = 16 (eq. (7): subcarrier n is n/N cycles per sample). '5.74' read as rounded to two decimals (|error| ≤ 0.005).
Deviations from the paper: The spacing formula is implicit in the paper (eq. (7)).
-/

open scoped Matrix

namespace PaperAudit.C18


def claim : Prop :=
  |((18375 / 1000 : ℚ) / (200 / 10 ^ 9)) / 16 / 10 ^ 6 - 574 / 100| ≤ 5 / 1000

end PaperAudit.C18

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim; rw [abs_le]; constructor <;> norm_num

end PaperAudit.C18
