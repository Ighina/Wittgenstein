import Mathlib

/-!
Claim C57 — Lemma 4.1.8, |K| identity, §4.1, paper line 766.

Verbatim: "|K| := (a+b+c)^3 + (a+b−c)^3 = 2(a+b)((a+b)^2 + 3c^2)."

Translation: a, b, c ∈ Z_p.
Deviations from the paper: none.
-/

namespace PaperAudit.C57

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (a + b + c) ^ 3 + (a + b - c) ^ 3 = 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2)

end PaperAudit.C57

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C57.lean): DO NOT EDIT ====

namespace PaperAudit.C57

theorem proved : claim := by
  intro p _ a b c
  ring

end PaperAudit.C57
