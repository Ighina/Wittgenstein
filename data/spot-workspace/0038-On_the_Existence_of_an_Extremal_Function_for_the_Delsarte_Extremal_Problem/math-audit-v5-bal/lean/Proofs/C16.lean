import Mathlib

/-!
Claim C16 — Theorem 3, proof, displays (2)–(4), paper lines 114–128.

Verbatim: "and since supp(f_n)_+ is contained in H, we have that f_n(g) ≤ 0 for all g ∈ G\H."
… "(4)  ∫_H f_n|_H(g) dλ_H(g) = ∫_H f_n(g) dλ_G(g) ≥ ∫_G f_n(g) dλ_G(g)."

Translation: G an LCA group with Haar measure μ; f : G → ℝ integrable; H a measurable set
(the open subgroup); f ≤ 0 off H. Conclusion ∫_G f ≤ ∫_H f (set integral w.r.t. μ, which
is the paper's ∫_H f dλ_G = ∫_H f|_H dλ_H with λ_H = λ_G|_H).
Deviations from the paper: H only assumed measurable (an open subgroup is).
-/

namespace PaperAudit.C16

open MeasureTheory

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] [MeasurableSpace G] [BorelSpace G]
    (μ : Measure G) [μ.IsAddHaarMeasure] (f : G → ℝ) (H : Set G),
    MeasurableSet H → Integrable f μ → (∀ g, g ∉ H → f g ≤ 0) →
      ∫ g, f g ∂μ ≤ ∫ g in H, f g ∂μ

end PaperAudit.C16

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16

open MeasureTheory Filter Topology in
theorem proved : claim := by
  intro G _ _ _ _ _ _ _ μ _ f H hH hf h0
  have h1 := integral_add_compl hH hf
  have h2 : ∫ g in Hᶜ, f g ∂μ ≤ 0 := setIntegral_nonpos hH.compl (fun g hg => h0 g hg)
  linarith

end PaperAudit.C16
