import Mathlib

/-!
Claim C05 — inequality (2.4), §2, paper lines 39–43.

Verbatim: "Hence from Theorem 2.1 we can easily see that I_A^2 ≥ (4πA − κA^2)/(4πA − A^2)"

Translation: `L` stands for inf_Λ L (≥ 0), which satisfies (2.3) `L² ≥ 4πA − κA²` (an infimum of
lengths all satisfying (2.3) satisfies it too); `Lbar` stands for inf L̄ on the round sphere, which
by the equality case satisfies `Lbar² = 4πA − A²`; `I_A = L / Lbar`.
Deviations from the paper: A ∈ (0,4π) (l. 25); lengths nonnegative.
-/

namespace PaperAudit.C05

open Real

def claim : Prop :=
  ∀ (A κ L Lbar : ℝ), 0 < A → A < 4 * π → 0 ≤ L → 0 ≤ Lbar →
    L ^ 2 ≥ 4 * π * A - κ * A ^ 2 →
    Lbar ^ 2 = 4 * π * A - A ^ 2 →
    (L / Lbar) ^ 2 ≥ (4 * π * A - κ * A ^ 2) / (4 * π * A - A ^ 2)

end PaperAudit.C05
