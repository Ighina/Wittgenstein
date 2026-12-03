import Mathlib

/-!
Claim C27 — Lemma 1 exponents, paper line 156.

Verbatim: "satisfies the conditions in the first part of Lemma 1 with δ = 2/3 ... second part
of Lemma 1 with δ = 1/2. Once again, the lemma yields ... O(m^(4/3)) time"

Translation: Lemma 1 (l. 150) gives exponent 1 + δ/2 (first part) and 1 + δ/(1+δ) (second
part).
Deviations from the paper: arithmetic only.
-/

namespace PaperAudit.C27

def claim : Prop :=
  (1 : ℚ) + (2 / 3) / 2 = 4 / 3 ∧ (1 : ℚ) + (1 / 2) / (1 + 1 / 2) = 4 / 3

end PaperAudit.C27

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim; constructor <;> norm_num

end PaperAudit.C27
