import Mathlib

/-!
Claim C22 — Example 3.13, eqs. (8)–(9), paper lines 163–171.

Verbatim: "X = X₁ ∪ X₂ = { z ∈ ℂ² : |z₁| = |z₂| = 1 and Im z₂ ≥ 0 }
        ∪  { z ∈ ℂ² : |z₁| = 2, |z₂| = 1, and Im z₂ < 0 }.      (8)
… That is, we find that
DH(X) = {z ∈ ℂ² : |z₁| ≤ 1, |z₂| = 1, and Im z₂ ≥ 0}
∪ {z ∈ ℂ² : |z₁| ≤ 2, |z₂| = 1, and Im z₂ ≤ 0}.   (9)"

Translation (notation.md): ℂ² is `ℂ × ℂ`, |zᵢ| is `‖z.i‖` (per coordinate).
An analytic disc attached to X (l. 85) is φ continuous on the closed unit disc, holomorphic on the
open disc, with φ(∂𝔻) ⊂ X; "through z" means z ∈ φ(closed disc) (l. 85, "p ∈ φ(D)", D the domain
of φ). DH(X) is eq. (2). X is (8) exactly as printed, the right-hand side is (9) exactly as printed.
Deviations from the paper: none.
-/

namespace PaperAudit.C22

open Metric Set

/-- φ is an analytic disc attached to `X` (paper l. 85). -/
def IsAttachedDisc (X : Set (ℂ × ℂ)) (φ : ℂ → ℂ × ℂ) : Prop :=
  ContinuousOn φ (closedBall (0 : ℂ) 1) ∧ DifferentiableOn ℂ φ (ball (0 : ℂ) 1) ∧
    MapsTo φ (sphere (0 : ℂ) 1) X

/-- The disc hull, eq. (2). -/
def DH (X : Set (ℂ × ℂ)) : Set (ℂ × ℂ) :=
  {z | ∃ φ : ℂ → ℂ × ℂ, IsAttachedDisc X φ ∧ ∃ ζ ∈ closedBall (0 : ℂ) 1, φ ζ = z}

/-- The set `X` of eq. (8). -/
def X : Set (ℂ × ℂ) :=
  {z | ‖z.1‖ = 1 ∧ ‖z.2‖ = 1 ∧ 0 ≤ z.2.im} ∪ {z | ‖z.1‖ = 2 ∧ ‖z.2‖ = 1 ∧ z.2.im < 0}

def claim : Prop :=
  DH X = {z | ‖z.1‖ ≤ 1 ∧ ‖z.2‖ = 1 ∧ 0 ≤ z.2.im} ∪ {z | ‖z.1‖ ≤ 2 ∧ ‖z.2‖ = 1 ∧ z.2.im ≤ 0}

end PaperAudit.C22
