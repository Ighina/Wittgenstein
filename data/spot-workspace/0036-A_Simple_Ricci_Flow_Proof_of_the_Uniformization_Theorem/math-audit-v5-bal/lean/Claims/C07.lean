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
