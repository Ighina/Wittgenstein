import Mathlib

/-!
Claim C15 — Lemma 3.8, paper line 133 (definition: Definition 3.3, lines 100–105).

Verbatim (Lemma 3.8): "If X ⊂ ℂⁿ is compact, then SADH_q(X) is compact."
Verbatim (Def. 3.3): "Let q ∈ X ⊂ C^n. For ε > 0 let X_ε denote the ε-neighborhood of X. Define
SADH_q(X) = {z ∈ C^n : for each ε > 0, ∃ a continuous family of analytic discs φ_t : 𝔻 → C^n,
t ∈ [0, 1], z = φ₁(0), φ_t(∂𝔻) ⊂ X_ε ∀ t ∈ [0, 1], φ₀ ≡ q, and
‖φ_t(0) − q‖ is a strictly increasing function of t}"

Translation (notation.md): ℂⁿ is `EuclideanSpace ℂ (Fin n)` (Euclidean norm, Remark 3.5 default).
An analytic disc is continuous on the closed unit disc and holomorphic on the open disc (l. 85).
"Continuous family" is read as joint continuity of (t, ζ) ↦ φ_t(ζ) on [0,1] × closed disc.
X_ε is `Metric.thickening ε X` = {x | infEdist x X < ε}. "φ₀ ≡ q" is φ₀(ζ) = q on the closed disc.
"Strictly increasing function of t" is `StrictMonoOn` on [0, 1].
Deviations from the paper: none. (q ∈ X is a hypothesis of Definition 3.3.)
-/

namespace PaperAudit.C15

open Metric Set

/-- The shrinking approximate disc hull SADH_q(X), eq. (4). -/
def SADH {n : ℕ} (q : EuclideanSpace ℂ (Fin n)) (X : Set (EuclideanSpace ℂ (Fin n))) :
    Set (EuclideanSpace ℂ (Fin n)) :=
  {z | ∀ ε : ℝ, 0 < ε → ∃ Φ : ℝ → ℂ → EuclideanSpace ℂ (Fin n),
      ContinuousOn (fun p : ℝ × ℂ => Φ p.1 p.2) (Icc (0 : ℝ) 1 ×ˢ closedBall (0 : ℂ) 1) ∧
      (∀ t ∈ Icc (0 : ℝ) 1, DifferentiableOn ℂ (Φ t) (ball (0 : ℂ) 1)) ∧
      z = Φ 1 0 ∧
      (∀ t ∈ Icc (0 : ℝ) 1, MapsTo (Φ t) (sphere (0 : ℂ) 1) (thickening ε X)) ∧
      (∀ ζ ∈ closedBall (0 : ℂ) 1, Φ 0 ζ = q) ∧
      StrictMonoOn (fun t : ℝ => ‖Φ t 0 - q‖) (Icc (0 : ℝ) 1)}

def claim : Prop :=
  ∀ (n : ℕ) (q : EuclideanSpace ℂ (Fin n)) (X : Set (EuclideanSpace ℂ (Fin n))),
    q ∈ X → IsCompact X → IsCompact (SADH q X)

end PaperAudit.C15
