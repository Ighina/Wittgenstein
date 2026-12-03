import Mathlib

/-!
Claim C29 — proof of Proposition 4.7, radius condition, §4.3, paper line 476.

Verbatim: "The condition \( |A| \geq 2^d |D| \) is equivalent to \( \gamma \geq \alpha + \beta \) in Theorem 3.1"

Translation: α = β = ρ_D, γ = ρ_A, |D| = ω ρ_D^d, |A| = ω ρ_A^d, ω = ω_d > 0 (l. 118).
Deviations from the paper: `1 ≤ d` (implicit); radii positive.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∀ (d : ℕ) (ω ρD ρA : ℝ), 1 ≤ d → 0 < ω → 0 < ρD → 0 < ρA →
    (2 ^ d * (ω * ρD ^ d) ≤ ω * ρA ^ d ↔ ρD + ρD ≤ ρA)

end PaperAudit.C29
