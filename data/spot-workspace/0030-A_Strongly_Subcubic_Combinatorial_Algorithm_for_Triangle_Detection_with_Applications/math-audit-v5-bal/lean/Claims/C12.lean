import Mathlib

/-!
Claim C12 — exp(−70) ≤ 10^{−30}, Analysis, paper line 82.

Verbatim: "≤ exp(−70) ≤ 10^{-30},"

Translation: `Real.exp (-70) ≤ 1 / 10 ^ 30`.
Deviations from the paper: none.
-/

namespace PaperAudit.C12

def claim : Prop :=
  Real.exp (-70) ≤ 1 / (10 : ℝ) ^ 30

end PaperAudit.C12
