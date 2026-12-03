import Mathlib

/-!
Claim C13 — 1 − t ≤ e^{−t}, Analysis, paper line 100.

Verbatim: "by applying the standard inequality 1 − x ≤ e^(−x) for 0 ≤ x ≤ 1/2."

Translation: the paper's local variable x is renamed t (it is not the degree threshold).
Deviations from the paper: none.
-/

namespace PaperAudit.C13

def claim : Prop :=
  ∀ t : ℝ, 0 ≤ t → t ≤ 1 / 2 → 1 - t ≤ Real.exp (-t)

end PaperAudit.C13

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C13.lean): DO NOT EDIT ====

namespace PaperAudit.C13

theorem proved : claim := by
  intro t _ _
  have := Real.add_one_le_exp (-t)
  linarith

end PaperAudit.C13
