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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C84.lean): DO NOT EDIT ====

namespace PaperAudit.C84

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

lemma map_ker_comp {G V : Type} [AddCommGroup G] [Module ℚ G] [AddCommGroup V] [Module ℚ V]
    (f : G →ₗ[ℚ] V) (lam : V →ₗ[ℚ] ℚ) :
    (LinearMap.ker (lam ∘ₗ f)).map f = LinearMap.range f ⊓ LinearMap.ker lam := by
  ext y
  simp only [Submodule.mem_map, LinearMap.mem_ker, LinearMap.comp_apply, Submodule.mem_inf,
    LinearMap.mem_range]
  constructor
  · rintro ⟨x, hx, rfl⟩; exact ⟨⟨x, rfl⟩, hx⟩
  · rintro ⟨⟨x, rfl⟩, hx⟩; exact ⟨x, hx, rfl⟩

theorem proved : claim := by
  intro H Hφ V W _ _ _ _ _ _ _ _ d2 d2φ lam φbar h hne r rφ hr hrφ
  have key : ∀ y, (d2φ y = 0 ∧ lam y = 0) ↔ (d2 y = 0 ∧ lam y = 0) := by
    intro y
    rw [h y]
    constructor
    · rintro ⟨h1, h2⟩; rw [h2, zero_smul, add_zero] at h1; exact ⟨h1, h2⟩
    · rintro ⟨h1, h2⟩; refine ⟨?_, h2⟩; rw [h2, zero_smul, add_zero, h1]
  have e1 : LinearMap.range r ⊓ LinearMap.ker lam
      = LinearMap.range rφ ⊓ LinearMap.ker lam := by
    ext y
    simp only [Submodule.mem_inf, hr, hrφ, LinearMap.mem_ker]
    exact (key y).symm
  have e0 : LinearMap.range r ⊓ LinearMap.range rφ = LinearMap.range r ⊓ LinearMap.ker lam := by
    ext y
    simp only [Submodule.mem_inf, hr, hrφ, LinearMap.mem_ker]
    constructor
    · rintro ⟨h1, h2⟩
      rw [h y, h1, zero_add] at h2
      exact ⟨h1, (smul_eq_zero.1 h2).resolve_right hne⟩
    · rintro ⟨h1, h2⟩
      refine ⟨h1, ?_⟩
      rw [h y, h1, h2, zero_smul, add_zero]
  rw [map_ker_comp, map_ker_comp, e0]
  exact ⟨rfl, e1⟩

end PaperAudit.C84
