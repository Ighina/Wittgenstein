import Mathlib

/-!
Claim C21 — Lemma 5, proof, paper lines 162–165.

Verbatim: "k * \varphi_n(x) = \int_G k(x + g)\varphi_n(-g) \, d\lambda_G(g)"

Translation: convolution as defined at l. 55: (k * φ)(x) = ∫ k(y) φ(x − y) dλ(y). Claim:
for every x, ∫ k(y) φ(x − y) dμ(y) = ∫ k(x + g) φ(−g) dμ(g), μ a Haar measure on an LCA
group, k, φ : G → ℂ.
Deviations from the paper: no L² hypotheses (the identity is a change of variables; Lean's
Bochner integral is 0 on non-integrable functions on both sides).
-/

namespace PaperAudit.C21

open MeasureTheory

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] [MeasurableSpace G] [BorelSpace G]
    (μ : Measure G) [μ.IsAddHaarMeasure] (k φ : G → ℂ) (x : G),
    ∫ y, k y * φ (x - y) ∂μ = ∫ g, k (x + g) * φ (-g) ∂μ

end PaperAudit.C21

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C21.lean): DO NOT EDIT ====

namespace PaperAudit.C21

open MeasureTheory Filter Topology in
theorem proved : claim := by
  intro G _ _ _ _ _ _ _ μ _ k φ x
  have := integral_add_left_eq_self (μ := μ) (fun y => k y * φ (x - y)) x
  simp only [sub_add_cancel_left] at this
  exact this.symm

end PaperAudit.C21
