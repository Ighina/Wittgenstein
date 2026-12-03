import Mathlib

/-!
Claim C13 — Theorem 3, proof, paper line 104.

Verbatim: "Hence (g + K) ∩ U ≠ ∅ for at most countably many cosets g + K of K, otherwise this
would contradict the finiteness of the Haar measure of U."

Translation: G an LCA (Hausdorff) additive group with Borel σ-algebra and a Haar measure μ;
K an open additive subgroup; U open with μ U < ∞. The cosets of K meeting U are the
classes q ∈ G ⧸ K having a representative in U; the claim is that this set is countable.
Deviations from the paper: none.
-/

namespace PaperAudit.C13

open MeasureTheory

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] [MeasurableSpace G] [BorelSpace G]
    (μ : Measure G) [μ.IsAddHaarMeasure] (K : AddSubgroup G) (U : Set G),
    IsOpen (K : Set G) → IsOpen U → μ U < ⊤ →
      Set.Countable {q : G ⧸ K | ∃ g ∈ U, (QuotientAddGroup.mk g : G ⧸ K) = q}

end PaperAudit.C13

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C13.lean): DO NOT EDIT ====

namespace PaperAudit.C13

open MeasureTheory Filter Topology in
theorem proved : claim := by
  intro G _ _ _ _ _ _ _ μ _ K U hK hU hfin
  haveI : DiscreteTopology (G ⧸ K) := QuotientAddGroup.discreteTopology hK
  let A : G ⧸ K → Set G := fun q => U ∩ (QuotientAddGroup.mk ⁻¹' {q})
  have hAo : ∀ q, IsOpen (A q) := fun q =>
    hU.inter ((isOpen_discrete {q}).preimage continuous_quotient_mk')
  have hdisj : Pairwise (Function.onFun Disjoint A) := by
    intro p q hpq
    refine Set.disjoint_left.mpr ?_
    rintro x ⟨_, hx⟩ ⟨_, hx'⟩
    exact hpq (by simpa using hx.symm.trans hx')
  have hc := Measure.countable_meas_pos_of_disjoint_of_meas_iUnion_ne_top μ
    (fun q => (hAo q).measurableSet) hdisj
    (ne_top_of_le_ne_top hfin.ne (measure_mono (Set.iUnion_subset fun q => Set.inter_subset_left)))
  refine hc.mono ?_
  rintro q ⟨g, hg, rfl⟩
  exact (hAo _).measure_pos μ ⟨g, hg, rfl⟩

end PaperAudit.C13
