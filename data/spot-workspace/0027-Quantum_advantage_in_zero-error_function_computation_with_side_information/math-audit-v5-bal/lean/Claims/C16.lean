import Mathlib

/-!
Claim C16 — Proposition 6, §V, paper line 144; proof App. C-A l. 430-432.

Verbatim: "Proposition 6. If \(G \subseteq H\), then \(\xi(H) \leq \xi(G)\)."

Translation: ξ = `orthRank` (paper convention: non-adjacent ⇒ orthogonal); ⊆ is `≤`.
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C16

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V : Type) [Fintype V] (G H : SimpleGraph V), G ≤ H → orthRank H ≤ orthRank G

end PaperAudit.C16
