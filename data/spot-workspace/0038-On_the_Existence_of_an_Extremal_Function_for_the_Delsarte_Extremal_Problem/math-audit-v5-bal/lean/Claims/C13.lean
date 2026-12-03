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
