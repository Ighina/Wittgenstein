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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C31.lean): DO NOT EDIT ====

namespace PaperAudit.C31

open MeasureTheory Filter Topology in
theorem proved : claim := by
  intro G _ _ _ _ _ _ _ _ μ _ Ω f fn hΩ hf hlim hsupp g hg
  by_contra hgΩ
  have hfg : 0 < f g := by
    have : max (f g) 0 ≠ 0 := hg
    rcases le_or_gt (f g) 0 with h | h
    · exact absurd (max_eq_right h) this
    · exact h
  set W : Set G := {x | 0 < f x} ∩ Ωᶜ with hW
  have hWo : IsOpen W := (isOpen_lt continuous_const hf).inter hΩ.isOpen_compl
  have hWpos : 0 < μ W := hWo.measure_pos μ ⟨g, hfg, hgΩ⟩
  have hae : ∀ᵐ x ∂μ, x ∉ W := by
    filter_upwards [hlim] with x hx hxW
    have hle : ∀ n, fn n x ≤ 0 := by
      intro n
      by_contra h
      push_neg at h
      apply hxW.2
      apply hsupp n
      show max (fn n x) 0 ≠ 0
      rw [max_eq_left h.le]; exact h.ne'
    have := le_of_tendsto' hx hle
    exact absurd hxW.1 (not_lt.mpr this)
  have : μ W = 0 := measure_eq_zero_iff_ae_notMem.mpr hae
  exact hWpos.ne' this

end PaperAudit.C31
