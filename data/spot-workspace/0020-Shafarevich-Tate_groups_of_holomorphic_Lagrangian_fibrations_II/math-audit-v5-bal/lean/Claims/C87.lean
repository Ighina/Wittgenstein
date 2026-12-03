import Mathlib

/-!
Claim C87 — Proposition 5.3.9, proof (rank argument), §5.3, paper lines 899–918.

Verbatim: "b₂(X^φ) − b₂(X) = rk r^φ − rk r. Since X is hyperkähler, the subspace H²(X)⁰ has
codimension 1 in H²(X), hence rk r = dim r(H²(X)⁰) + 1 = dim r^φ(H²(X^φ)⁰) + 1 ... If there is a
class in H²(X^φ) restricting non-trivially to a smooth fiber, then H²(X^φ)⁰ is a hyperplane ...
rk r^φ = dim r^φ(H²(X^φ)⁰) + 1 = rk r. In this case, b₂(X) = b₂(X^φ). Otherwise,
H²(X^φ)⁰ = H²(X^φ), hence rk r^φ = dim r^φ(H²(X^φ)⁰) = rk r − 1, and b₂(X) = b₂(X^φ) + 1."

Translation: H = H²(X,ℚ), Hφ = H²(X^φ,ℚ) finite-dimensional; V = H⁰(R²π_*ℚ); r, rφ the
restriction maps; λ : V → ℚ the fibre-degree functional, so H²(X)⁰ = ker (λ ∘ r) and
H²(X^φ)⁰ = ker (λ ∘ rφ). Inputs taken as hypotheses: formula (12) for X^φ and for X with the same
constant c = b₂(B) + dim H¹(R¹π_*ℚ); λ ∘ r ≠ 0 (X hyperkähler: a Kähler class restricts
non-trivially); r(H²(X)⁰) = r^φ(H²(X^φ)⁰) (Cor 5.3.7 / 5.3.8).
Claim: (λ ∘ rφ ≠ 0 → b₂(X^φ) = b₂(X)) and (λ ∘ rφ = 0 → b₂(X^φ) = b₂(X) − 1).
Deviations from the paper: (12) for X, codimension 1 of H²(X)⁰, and Cor 5.3.7/5.3.8 enter as
hypotheses (proved or cited elsewhere in the paper); dimensions are cast to ℤ.
-/

namespace PaperAudit.C87

def claim : Prop :=
  ∀ (H Hφ V : Type) [AddCommGroup H] [Module ℚ H] [FiniteDimensional ℚ H]
    [AddCommGroup Hφ] [Module ℚ Hφ] [FiniteDimensional ℚ Hφ] [AddCommGroup V] [Module ℚ V]
    (r : H →ₗ[ℚ] V) (rφ : Hφ →ₗ[ℚ] V) (lam : V →ₗ[ℚ] ℚ) (b2 b2φ c : ℤ),
    b2φ = c + (Module.finrank ℚ (LinearMap.range rφ) : ℤ) →
    b2 = c + (Module.finrank ℚ (LinearMap.range r) : ℤ) →
    lam ∘ₗ r ≠ 0 →
    (LinearMap.ker (lam ∘ₗ r)).map r = (LinearMap.ker (lam ∘ₗ rφ)).map rφ →
    (lam ∘ₗ rφ ≠ 0 → b2φ = b2) ∧ (lam ∘ₗ rφ = 0 → b2φ = b2 - 1)

end PaperAudit.C87
