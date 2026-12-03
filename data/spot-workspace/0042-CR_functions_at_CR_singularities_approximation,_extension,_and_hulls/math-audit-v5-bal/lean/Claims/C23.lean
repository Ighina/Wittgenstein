import Mathlib

/-!
Claim C23 — Example 3.13, paper line 173.

Verbatim: "In particular, DH(X) contains the torus 𝕋² given by |z₁| = |z₂| = 1. … It is a relatively
routine computation that DH(𝕋²) = 𝔻²."

Translation: 𝕋² = {|z₁| = |z₂| = 1} ⊂ ℂ × ℂ; 𝔻² is read as the CLOSED bidisc
{|z₁| ≤ 1, |z₂| ≤ 1} (with the open bidisc the equality is false: (1, 0) lies on the attached
disc ζ ↦ (1, ζ)). Analytic disc and DH as in eq. (2) / l. 85 (same definitions as C22).
Deviations from the paper: 𝔻² read as closed (assumptions.md); the paper's D in l. 85 is the
domain of a continuous disc, i.e. closed.
-/

namespace PaperAudit.C23

open Metric Set

/-- φ is an analytic disc attached to `X` (paper l. 85). -/
def IsAttachedDisc (X : Set (ℂ × ℂ)) (φ : ℂ → ℂ × ℂ) : Prop :=
  ContinuousOn φ (closedBall (0 : ℂ) 1) ∧ DifferentiableOn ℂ φ (ball (0 : ℂ) 1) ∧
    MapsTo φ (sphere (0 : ℂ) 1) X

/-- The disc hull, eq. (2). -/
def DH (X : Set (ℂ × ℂ)) : Set (ℂ × ℂ) :=
  {z | ∃ φ : ℂ → ℂ × ℂ, IsAttachedDisc X φ ∧ ∃ ζ ∈ closedBall (0 : ℂ) 1, φ ζ = z}

/-- The torus 𝕋². -/
def T2 : Set (ℂ × ℂ) := {z | ‖z.1‖ = 1 ∧ ‖z.2‖ = 1}

def claim : Prop :=
  DH T2 = {z | ‖z.1‖ ≤ 1 ∧ ‖z.2‖ ≤ 1}

end PaperAudit.C23
