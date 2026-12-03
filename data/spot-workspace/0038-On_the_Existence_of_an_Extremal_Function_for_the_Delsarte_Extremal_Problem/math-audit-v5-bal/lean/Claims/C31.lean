import Mathlib

/-!
Claim C31 — Theorem 8, proof, paper line 253.

Verbatim: "Continuity of $f$ and the fact that $f$ is a pointwise almost everywhere limit of the
functions $f_n$, each of which satisfying $\operatorname{supp}(f_n)_+ \subset \Omega$, implies
that $\operatorname{supp} f_+ \subset \Omega$."

Translation: G a σ-compact LCA group with Haar measure μ; Ω closed (Theorem 8 hypothesis,
l. 226); f continuous; f_n → f μ-a.e.; supp (f_n)_+ ⊂ Ω (supp is `Function.support`, no
closure, l. 17). Conclusion supp f_+ ⊂ Ω.
Deviations from the paper: the f_n are only assumed to be functions with supp (f_n)_+ ⊂ Ω
(their other properties are not used by this step).
-/

namespace PaperAudit.C31

open MeasureTheory Filter Topology

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] [SigmaCompactSpace G] [MeasurableSpace G]
    [BorelSpace G] (μ : Measure G) [μ.IsAddHaarMeasure] (Ω : Set G) (f : G → ℝ)
    (fn : ℕ → G → ℝ),
    IsClosed Ω → Continuous f →
    (∀ᵐ g ∂μ, Tendsto (fun n => fn n g) atTop (𝓝 (f g))) →
    (∀ n, Function.support (fun g => max (fn n g) 0) ⊆ Ω) →
      Function.support (fun g => max (f g) 0) ⊆ Ω

end PaperAudit.C31
