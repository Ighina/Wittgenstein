import Mathlib

/-!
Claim C24 — Eq. (10), §VI, paper lines 218–220.

Verbatim: "If the link budget is critical, SNR is low, that means SNR ≪ 1. In that case, the logarithm in (9) is well approximated by a linear function. We have R ≈ SNR / ln 2."

Translation: 'Well approximated for SNR ≪ 1' made precise as a second-order error bound: 0 ≤ x/ln2 − log₂(1+x) ≤ x²/(2 ln 2) for x ≥ 0.
Deviations from the paper: The quantitative error bound is our rendering of '≈'.
-/

open scoped Matrix

namespace PaperAudit.C24


def claim : Prop :=
  ∀ x : ℝ, 0 ≤ x →
    0 ≤ x / Real.log 2 - Real.logb 2 (1 + x) ∧
    x / Real.log 2 - Real.logb 2 (1 + x) ≤ x ^ 2 / (2 * Real.log 2)

end PaperAudit.C24
