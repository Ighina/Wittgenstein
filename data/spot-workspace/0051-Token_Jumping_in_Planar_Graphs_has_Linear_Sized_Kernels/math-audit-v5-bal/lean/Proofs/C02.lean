import Mathlib

/-!
Claim C02 — proof of Theorem 1, paper line 11.

Verbatim: "Let \( X := I_s \cup I_t \) and note that \( |X| \leq 2k \)."

Translation: I_s, I_t are finite vertex sets of size k; X is their union.
Deviations from the paper: none (independence of I_s, I_t is not needed and omitted, which only
weakens the hypotheses).
-/

namespace PaperAudit.C02

def claim : Prop :=
  ∀ {V : Type} [DecidableEq V] (Is It : Finset V) (k : ℕ),
    Is.card = k → It.card = k → (Is ∪ It).card ≤ 2 * k

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ Is It k h1 h2
  have := Finset.card_union_le Is It
  omega

end PaperAudit.C02
