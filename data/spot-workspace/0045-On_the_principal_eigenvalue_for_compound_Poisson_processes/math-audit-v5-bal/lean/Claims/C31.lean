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
