import Mathlib

/-!
Claim C16 — Corollary 2.11 as a DERIVATION (inference step "by exclusion"), §2, paper lines 79–81.

Verbatim: "So by exclusion we have: Corollary 2.11. Let f be a torsionfree class. Then f is
join irreducible, but not completely join irreducible if and only if the monobrick of f-simple
modules is directed and has infinite height."

Translation: this is a DERIVATION from Proposition 2.9 (`JI ↔ D`, l. 55) and Corollary 2.10
(`CJI ↔ D ∧ FH`, l. 75), "by exclusion". `JI`, `CJI`, `D`, `FH` are the propositions
"f join-irreducible", "f completely join-irreducible", "simp(f) directed", "simp(f) has finite
height"; "infinite height" is `¬ FH`. The two earlier results are the hypotheses because the
claim itself is the implication.
Deviations from the paper: none.
-/

namespace PaperAudit.C16

def claim : Prop :=
  ∀ (JI CJI D FH : Prop), (JI ↔ D) → (CJI ↔ D ∧ FH) → ((JI ∧ ¬ CJI) ↔ (D ∧ ¬ FH))

end PaperAudit.C16

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
theorem proved : claim := by
  intro JI CJI D FH h1 h2
  tauto

-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C16
