import Mathlib

/-!
Claim C10 — proof of Claim 2, paper line 31.

Verbatim: "Thus, |C_3| ≤ 2(2|X|) ≤ 4(2k)."

Translation: x = |X| ∈ ℕ; the step 2(2|X|) ≤ 4(2k) uses |X| ≤ 2k (l. 11).
Deviations from the paper: none; |X| ≤ 2k is stated at l. 11.
-/

namespace PaperAudit.C10

def claim : Prop :=
  ∀ x k : ℕ, x ≤ 2 * k → 2 * (2 * x) ≤ 4 * (2 * k)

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
  intro x k h
  omega

end PaperAudit.C10
