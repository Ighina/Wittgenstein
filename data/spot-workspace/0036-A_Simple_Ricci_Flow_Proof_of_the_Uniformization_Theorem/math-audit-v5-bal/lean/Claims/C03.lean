import Mathlib

/-!
Claim C03 — equality case on the round sphere, §2, paper line 39.

Verbatim: "It is obvious that the equality can be achieved for ∀A ∈ (0,4π) on the round sphere"

Translation: the round sphere of area 4π (curvature κ = 1); a geodesic disk (spherical cap)
of geodesic radius ρ ∈ (0,π) has area A = 2π(1 − cos ρ) and boundary length L = 2π sin ρ.
The claim is that every A ∈ (0,4π) is the area of such a cap, and that the cap satisfies
equality in (2.3) with κ = 1: L² = 4πA − A².
Deviations from the paper: the cap area/perimeter formulas are standard and supplied by us.
-/

namespace PaperAudit.C03

open Real

def claim : Prop :=
  (∀ A : ℝ, 0 < A → A < 4 * π → ∃ ρ : ℝ, 0 < ρ ∧ ρ < π ∧ 2 * π * (1 - Real.cos ρ) = A) ∧
  (∀ ρ : ℝ, 0 < ρ → ρ < π →
    (2 * π * Real.sin ρ) ^ 2 = 4 * π * (2 * π * (1 - Real.cos ρ)) - (2 * π * (1 - Real.cos ρ)) ^ 2)

end PaperAudit.C03
