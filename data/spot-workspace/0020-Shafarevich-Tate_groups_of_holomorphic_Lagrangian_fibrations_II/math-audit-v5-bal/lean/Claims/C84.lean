import Mathlib

/-!
Claim C84 — Corollary 5.3.8, §5.3, paper lines 878–887.

Verbatim: "Let H²(X)⁰ (resp. H²(X^φ)⁰) denote the subspace of classes ... that restrict trivially
to a smooth fiber. Then im r ∩ im r^φ = r(H²(X)⁰) = r^φ(H²(X^φ)⁰)." Proof: "The image of the
restriction map r (resp. r^φ) coincides with the kernel of d₂ (resp. d₂^φ). By Proposition 5.3.6
a class ξ lies in the kernel of both d₂ and d₂^φ if and only if λ_ξ = 0 ..."

Translation: H = H²(X,ℚ), Hφ = H²(X^φ,ℚ), V = H⁰(R²π_*ℚ), W = H²(R¹π_*ℚ); r, rφ the restriction
maps; d₂, d₂^φ the differentials; λ : V → ℚ the fibre-degree functional (a class restricts
trivially to a smooth fibre iff λ of its image is 0, l. 814–816); Prop 5.3.6 as hypothesis
d₂^φ = d₂ + λ(·)φ̄; φ̄ ≠ 0 (the case of Cor 5.3.8). H²(X)⁰ = ker (λ ∘ r), H²(X^φ)⁰ = ker (λ ∘ rφ).
Deviations from the paper: im r = ker d₂ and im r^φ = ker d₂^φ are hypotheses (stated in the
proof, l. 887, from the Leray spectral sequence); λ is ℚ-valued.
-/

namespace PaperAudit.C84

def claim : Prop :=
  ∀ (H Hφ V W : Type) [AddCommGroup H] [Module ℚ H] [AddCommGroup Hφ] [Module ℚ Hφ]
    [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    (d2 d2φ : V →ₗ[ℚ] W) (lam : V →ₗ[ℚ] ℚ) (φbar : W),
    (∀ ξ, d2φ ξ = d2 ξ + lam ξ • φbar) → φbar ≠ 0 →
    ∀ (r : H →ₗ[ℚ] V) (rφ : Hφ →ₗ[ℚ] V),
      LinearMap.range r = LinearMap.ker d2 → LinearMap.range rφ = LinearMap.ker d2φ →
      LinearMap.range r ⊓ LinearMap.range rφ = (LinearMap.ker (lam ∘ₗ r)).map r ∧
      (LinearMap.ker (lam ∘ₗ r)).map r = (LinearMap.ker (lam ∘ₗ rφ)).map rφ

end PaperAudit.C84
