import Mathlib

/-!
Claim C19 — Proposition 8, §V, paper line 148.

Verbatim: "Proposition 8. \(\xi(G) \leq \chi(G)\)."

Translation: ξ = `orthRank` (Definition 4: non-adjacent vertices get orthogonal vectors), cast to ℕ∞; χ = `chromaticNumber`.
Deviations from the paper: graphs taken finite (l. 142) and with at least one vertex (for V empty the ℕ∞ chromatic number is 0 while ξ ≥ 1 by the d ≥ 1 floor of Definition 4 — an encoding artefact).
-/

namespace PaperAudit.C19

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V), (orthRank G : ℕ∞) ≤ G.chromaticNumber

end PaperAudit.C19
