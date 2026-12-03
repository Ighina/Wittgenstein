import Mathlib

/-!
Claim C04 — proof of Lemma 4, first inclusion, §1, paper lines 88–91.

Verbatim: "If σ is the image of f ∈ 𝒩_φ, then
φ^σ = τ_σ ∘ φ ∘ τ_σ⁻¹ = (τ_σ ∘ f⁻¹) ∘ φ ∘ (τ_σ ∘ f⁻¹)⁻¹.
Since τ_σ ∘ f⁻¹ ∈ PGL₂(K) is K-linear, this implies that σ ∈ Gal(K/k_ξ)."

Translation: the step uses only the monoid laws of composition of self-maps of P¹_K.
Composition `∘` is multiplication in an arbitrary monoid `M`; τ_σ and f are units of `M`;
`f ∈ 𝒩_φ` is `f * φ = φ * f` (l. 77). The map 𝒩_φ → Gal(K/k) (l. 78–80), restricted to
the units involved, is a group hom `χ : Mˣ →* G`; "σ is the image of f" is `χ f = s`, and
τ_σ is the standard Galois action of σ, so `χ τ = s` (l. 86). "τ_σ ∘ f⁻¹ is K-linear" is
`χ (τ * f⁻¹) = 1`. The last inference (K-linear conjugator ⇒ σ ∈ Gal(K/k_ξ)) is the
definition of k_ξ (l. 9) and is not further formalised.
Deviations from the paper: the paper's specific monoid and Galois group are generalised to
an arbitrary monoid and group; the step uses no other property.
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (M : Type) [Monoid M] (G : Type) [Group G] (χ : Mˣ →* G) (s : G) (τ f : Mˣ) (φ : M),
    (f : M) * φ = φ * (f : M) → χ f = s → χ τ = s →
      ((τ : M) * φ * ((τ⁻¹ : Mˣ) : M) =
        ((τ * f⁻¹ : Mˣ) : M) * φ * (((τ * f⁻¹)⁻¹ : Mˣ) : M)) ∧ χ (τ * f⁻¹) = 1

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro M _ G _ χ s τ f φ h hf hτ
  refine ⟨?_, ?_⟩
  · have key : ((f⁻¹ : Mˣ) : M) * φ * (f : M) = φ := by
      rw [mul_assoc, ← h, ← mul_assoc]; simp
    rw [mul_inv_rev, inv_inv]
    simp only [Units.val_mul]
    calc (τ : M) * φ * ((τ⁻¹ : Mˣ) : M)
        = (τ : M) * (((f⁻¹ : Mˣ) : M) * φ * (f : M)) * ((τ⁻¹ : Mˣ) : M) := by rw [key]
      _ = _ := by simp only [mul_assoc]
  · rw [map_mul, map_inv, hf, hτ, mul_inv_cancel]

end PaperAudit.C04
