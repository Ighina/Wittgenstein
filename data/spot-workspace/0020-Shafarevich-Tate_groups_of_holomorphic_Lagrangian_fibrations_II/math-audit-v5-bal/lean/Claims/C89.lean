import Mathlib

/-!
Claim C89 — Proposition 5.3.10, proof of the forward direction, §5.3, paper lines 922–928.

Verbatim: "By Proposition 5.3.6 0 = d₂^φ(h̄) = d₂(h̄) + λ_h φ̄. Therefore, φ̄ = −d₂(h̄)/λ_h is in
the image of d₂."

Translation: as in C83; h̄ ∈ V with d₂^φ(h̄) = 0 (h̄ comes from H²(X^φ)) and λ_h ≠ 0 (h restricts
non-trivially to a smooth fibre). Claim: φ̄ ∈ im d₂.
Deviations from the paper: λ ℚ-valued as in C83.
-/

namespace PaperAudit.C89

def claim : Prop :=
  ∀ (V W : Type) [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    (d2 d2φ : V →ₗ[ℚ] W) (lam : V →ₗ[ℚ] ℚ) (φbar : W),
    (∀ ξ, d2φ ξ = d2 ξ + lam ξ • φbar) →
    ∀ h, d2φ h = 0 → lam h ≠ 0 → φbar ∈ LinearMap.range d2

end PaperAudit.C89
