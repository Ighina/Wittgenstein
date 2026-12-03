import Mathlib

/-!
Claim C27 — proof of Proposition 4.6, radius condition, §4.3, paper line 447.

Verbatim: "is equivalent to $|A| < |2D| = 2^d |D|$"

Translation: α = β = ρ_D (radius of D*), γ = ρ_A (radius of A*), |D| = ω ρ_D^d, |A| = ω ρ_A^d
with ω = ω_d > 0 (l. 118). The claim: (|α - β| < γ < α + β) ↔ |A| < 2^d |D|.
Deviations from the paper: `1 ≤ d` (implicit: ℝ^d, d ≥ 1); radii positive (sets of positive
measure, Theorem 3.1).
-/

namespace PaperAudit.C27

def claim : Prop :=
  ∀ (d : ℕ) (ω ρD ρA : ℝ), 1 ≤ d → 0 < ω → 0 < ρD → 0 < ρA →
    ((|ρD - ρD| < ρA ∧ ρA < ρD + ρD) ↔ ω * ρA ^ d < 2 ^ d * (ω * ρD ^ d))

end PaperAudit.C27
