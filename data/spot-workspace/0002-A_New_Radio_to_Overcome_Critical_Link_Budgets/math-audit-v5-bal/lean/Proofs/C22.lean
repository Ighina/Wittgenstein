import Mathlib

/-!
Claim C22 — §V, paper line 198.

Verbatim: "At 70 MHz, i.e. 40% above the edge of the channel band, the PSD has already decayed to −80 dB."

Translation: 100 MHz channel centred at 0 (Fig. 9 axis), edge at 50 MHz; 'x% above the edge' = edge·(1 + x/100).
Deviations from the paper: Centring of the band is implicit.
-/

open scoped Matrix

namespace PaperAudit.C22


def claim : Prop :=
  (70 : ℚ) = (1 + 40 / 100) * (100 / 2)

end PaperAudit.C22

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C22.lean): DO NOT EDIT ====

namespace PaperAudit.C22

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim; norm_num

end PaperAudit.C22
