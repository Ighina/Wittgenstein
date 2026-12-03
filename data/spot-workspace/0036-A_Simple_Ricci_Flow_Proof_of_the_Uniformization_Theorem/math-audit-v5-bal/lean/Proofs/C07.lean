import Mathlib

/-!
Claim C07 — the lower bound is < 1 for non-standard metrics, §2, paper line 45.

Verbatim: "Thus the tight lower bound (4πA − κA^2)/(4πA − A^2) is less than 1 for non-standard metrics."

Translation: "non-standard" ⇒ κ > 1 (previous sentence, l. 45); A ∈ (0,4π) (l. 25).
-/

namespace PaperAudit.C07

open Real

def claim : Prop :=
  ∀ (κ A : ℝ), 1 < κ → 0 < A → A < 4 * π →
    (4 * π * A - κ * A ^ 2) / (4 * π * A - A ^ 2) < 1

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
  intro κ A hκ hA hA4
  have h : 0 < 4 * Real.pi * A - A ^ 2 := by nlinarith
  rw [div_lt_one h]
  nlinarith [sq_pos_of_pos hA]

end PaperAudit.C07
