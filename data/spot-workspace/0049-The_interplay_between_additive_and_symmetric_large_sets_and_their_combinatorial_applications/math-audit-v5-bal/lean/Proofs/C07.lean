import Mathlib

/-!
Claim C07 — l. 131.

Verbatim: "Clearly, c ∈ ℤ if and only if l divides k^2 - k = k(k-1)."

Translation: c ∈ ℤ rendered as existence of an integer c with (la+k)(lb+k) = lc+k; for all integers a, b and l ≠ 0. Deviations: none.
-/

namespace PaperAudit.C07


def claim : Prop :=
  ∀ (l k a b : ℤ), l ≠ 0 →
    ((∃ c : ℤ, (l * a + k) * (l * b + k) = l * c + k) ↔ l ∣ k * (k - 1))

end PaperAudit.C07

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C07.lean): DO NOT EDIT ====

namespace PaperAudit.C07

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro l k a b hl
  constructor
  · rintro ⟨c, hc⟩
    exact ⟨c - l * a * b - k * (a + b), by linear_combination hc⟩
  · rintro ⟨m, hm⟩
    exact ⟨l * a * b + k * (a + b) + m, by linear_combination hm⟩

end PaperAudit.C07
