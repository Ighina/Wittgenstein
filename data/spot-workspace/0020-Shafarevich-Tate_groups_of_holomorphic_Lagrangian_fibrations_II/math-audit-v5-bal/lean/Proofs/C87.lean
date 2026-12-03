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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C87.lean): DO NOT EDIT ====

namespace PaperAudit.C87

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

lemma fr {G V : Type} [AddCommGroup G] [Module ℚ G] [FiniteDimensional ℚ G]
    [AddCommGroup V] [Module ℚ V]
    (f : G →ₗ[ℚ] V) (lam : V →ₗ[ℚ] ℚ) (hne : lam ∘ₗ f ≠ 0) :
    Module.finrank ℚ (LinearMap.range f)
      = Module.finrank ℚ ((LinearMap.ker (lam ∘ₗ f)).map f) + 1 := by
  rw [map_ker_comp]
  set R := LinearMap.range f
  set l' : R →ₗ[ℚ] ℚ := lam ∘ₗ R.subtype
  have h1 := LinearMap.finrank_range_add_finrank_ker l'
  have hrange : Module.finrank ℚ (LinearMap.range l') = 1 := by
    apply le_antisymm
    · simpa using Submodule.finrank_le (LinearMap.range l')
    · apply Nat.pos_of_ne_zero
      intro h0
      rw [Submodule.finrank_eq_zero] at h0
      apply hne
      ext x
      have : l' ⟨f x, ⟨x, rfl⟩⟩ = 0 := by
        have : l' ⟨f x, ⟨x, rfl⟩⟩ ∈ LinearMap.range l' := ⟨_, rfl⟩
        rw [h0] at this; simpa using this
      simpa [l'] using this
  have h2 : Module.finrank ℚ (LinearMap.ker l') = Module.finrank ℚ (R ⊓ LinearMap.ker lam : Submodule ℚ V) := by
    have : (LinearMap.ker l').map R.subtype = R ⊓ LinearMap.ker lam := by
      ext y
      simp only [Submodule.mem_map, LinearMap.mem_ker, Submodule.mem_inf]
      constructor
      · rintro ⟨x, hx, rfl⟩; exact ⟨x.2, hx⟩
      · rintro ⟨hy, hl⟩; exact ⟨⟨y, hy⟩, hl, rfl⟩
    rw [← this]
    exact (Submodule.equivMapOfInjective R.subtype R.injective_subtype _).finrank_eq
  omega

theorem proved : claim := by
  intro H Hφ V _ _ _ _ _ _ _ _ r rφ lam b2 b2φ c hφ h hne hmap
  have e := fr r lam hne
  refine ⟨fun hne' => ?_, fun h0 => ?_⟩
  · have e' := fr rφ lam hne'
    rw [hmap] at e
    omega
  · have : LinearMap.ker (lam ∘ₗ rφ) = ⊤ := by rw [h0]; exact LinearMap.ker_zero
    rw [this, Submodule.map_top] at hmap
    rw [hmap] at e
    omega

end PaperAudit.C87
