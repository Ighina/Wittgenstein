import Mathlib

/-!
Claim C14 — Lemma 4.5, second equality of the displayed limit, §4.1, paper lines 234–236.

Verbatim: "= \frac{1}{|D|} \int_D \mathbb{P}_x(J_1 \in D) dx = \frac{1}{|D|} \int_D \int_D j(x+u) du\, dx."

Translation:
* ℝ^d with Lebesgue measure is rendered as a nontrivial finite-dimensional real normed space `E`
  with an additive Haar measure `μ`; every such pair is linearly isomorphic to (ℝ^d, c·Lebesgue),
  d ≥ 1, and both sides of the identity transform identically under that isomorphism and scaling.
* `P_x(J₁ ∈ D)` is the probability that the walk started at x is in D after one jump,
  `P(x + J₁ ∈ D) = ∫_D j(u - x) du` (P_x = law started at x, l. 25; this is the reading under
  which α of l. 267 matches Theorem 2.1).
* Condition 4.1 (l. 161): j is a symmetric probability density: `0 ≤ j`, integrable, `∫ j = 1`,
  `j (-x) = j x`.
* |D| is `(μ D).toReal`; D bounded, open (l. 232) and nonempty (implicit: |D| > 0).
Deviations from the paper: `D.Nonempty` (implicit, needed for 1/|D|).
-/

namespace PaperAudit.C14

open MeasureTheory

def claim : Prop :=
  ∀ (E : Type) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E] [Nontrivial E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure]
    (j : E → ℝ) (D : Set E),
    (∀ x, 0 ≤ j x) → Integrable j μ → ∫ x, j x ∂μ = 1 → (∀ x, j (-x) = j x) →
    IsOpen D → Bornology.IsBounded D → D.Nonempty →
    (1 / (μ D).toReal) * ∫ x in D, (∫ u in D, j (u - x) ∂μ) ∂μ =
      (1 / (μ D).toReal) * ∫ x in D, (∫ u in D, j (x + u) ∂μ) ∂μ

end PaperAudit.C14
