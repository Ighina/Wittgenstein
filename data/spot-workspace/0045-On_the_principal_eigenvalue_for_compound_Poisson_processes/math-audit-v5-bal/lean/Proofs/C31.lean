import Mathlib

/-!
Claim C31 — proof of Proposition 4.7, (3) ⇒ (4), §4.3, paper lines 490–503.

Verbatim: "where we used the fact \( D-y_{k-1} \subset D-D \subset A \)."
The step asserted is |(D - y_{k-1}) ∩ A| / |A| = |D - y_{k-1}| / |A| = |D| / |A| for
y_{k-1} ∈ D (l. 498–499).

Translation: ℝ^d with Lebesgue measure rendered as a finite-dimensional real normed space with an
additive Haar measure μ (see C14). `D - y` is the image of D under v ↦ v - y. "D - D ⊂ A" is
`∀ x ∈ D, ∀ z ∈ D, x - z ∈ A` (pointwise, as used in the proof at l. 503).
Deviations from the paper: none.
-/

namespace PaperAudit.C31

open MeasureTheory

def claim : Prop :=
  ∀ (E : Type) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure]
    (D A : Set E) (y : E),
    y ∈ D → (∀ x ∈ D, ∀ z ∈ D, x - z ∈ A) →
    μ ((fun v => v - y) '' D ∩ A) = μ D

end PaperAudit.C31

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C31.lean): DO NOT EDIT ====

namespace PaperAudit.C31

theorem proved : claim := by
  intro E _ _ _ _ _ μ _ D A y hy h
  have hsub : (fun v => v - y) '' D ⊆ A := by
    rintro _ ⟨x, hx, rfl⟩
    exact h x hx y hy
  rw [Set.inter_eq_left.2 hsub]
  have : (fun v : E => v - y) '' D = (fun v => v + y) ⁻¹' D := by
    ext v
    simp only [Set.mem_image, Set.mem_preimage]
    constructor
    · rintro ⟨x, hx, rfl⟩; simpa using hx
    · intro hv; exact ⟨v + y, hv, by simp⟩
  rw [this]
  exact MeasureTheory.measure_preimage_add_right μ y D

end PaperAudit.C31
