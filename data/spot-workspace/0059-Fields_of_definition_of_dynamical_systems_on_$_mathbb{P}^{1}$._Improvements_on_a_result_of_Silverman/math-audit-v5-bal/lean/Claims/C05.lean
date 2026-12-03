import Mathlib

/-!
Claim C05 — proof of Lemma 4, converse inclusion, §1, paper line 93.

Verbatim: "On the other hand, if σ ∈ Gal(K/k_ξ), then there exists f ∈ PGL₂(K) such that
φ^σ = f ∘ φ ∘ f⁻¹. Since φ^σ = τ_σ ∘ φ ∘ τ_σ⁻¹, this implies that τ_σ ∘ f⁻¹ is an element
of 𝒩_φ mapping to σ."

Translation: the inference uses only the monoid laws of composition of self-maps of P¹_K.
Composition `∘` is multiplication in an arbitrary monoid `M`; τ_σ and f are units of `M`.
"is an element of 𝒩_φ" is "commutes with φ" (l. 77). The map to Gal(K/k) (l. 78–80),
restricted to the units involved, is a group hom `χ : Mˣ →* G`; f ∈ PGL₂(K) is K-linear,
so `χ f = 1`; τ_σ is the Galois action of σ, so `χ τ = s`; "mapping to σ" is
`χ (τ * f⁻¹) = s`. The two displayed equalities for φ^σ are combined into the single
hypothesis `f * φ * f⁻¹ = τ * φ * τ⁻¹`.
Deviations from the paper: the paper's specific monoid and Galois group are generalised to
an arbitrary monoid and group; the inference as written uses no other property of them.
-/

namespace PaperAudit.C05

def claim : Prop :=
  ∀ (M : Type) [Monoid M] (G : Type) [Group G] (χ : Mˣ →* G) (s : G) (τ f : Mˣ) (φ : M),
    (f : M) * φ * ((f⁻¹ : Mˣ) : M) = (τ : M) * φ * ((τ⁻¹ : Mˣ) : M) → χ f = 1 → χ τ = s →
      ((τ * f⁻¹ : Mˣ) : M) * φ = φ * ((τ * f⁻¹ : Mˣ) : M) ∧ χ (τ * f⁻¹) = s

end PaperAudit.C05
