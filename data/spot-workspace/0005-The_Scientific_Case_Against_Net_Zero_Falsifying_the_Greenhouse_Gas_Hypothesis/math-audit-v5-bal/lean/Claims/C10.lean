import Mathlib

/-!
Claim C10 — anthropogenic share, paper lines 212–216.

Verbatim: "Ea (%) = (32.7 Pg/year × 100) / 760 Pg/yr = 4.3%"

Translation: the printed value 4.3 is rounded to one decimal; tolerance 0.05.
Deviations from the paper: none beyond the rounding tolerance.
-/

namespace PaperAudit.C10

def claim : Prop :=
  |(32.7 : ℝ) * 100 / 760 - 4.3| ≤ 0.05

end PaperAudit.C10
