import Mathlib

/-!
Claim C30 — Theorem 3 exponent, paper line 162.

Verbatim: "in time O(n^(2+β/3) log n). Substituting β = 7/3 ... yields the claimed bound."
(claimed bound: O(n^(25/9) log n), l. 160)

Translation: 2 + (7/3)/3 = 25/9.
Deviations from the paper: arithmetic only.
-/

namespace PaperAudit.C30

def claim : Prop :=
  (2 : ℚ) + (7 / 3) / 3 = 25 / 9

end PaperAudit.C30

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C30.lean): DO NOT EDIT ====

namespace PaperAudit.C30

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by unfold claim; norm_num

end PaperAudit.C30
