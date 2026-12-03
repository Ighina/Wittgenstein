import Mathlib

/-!
Claim C17 — Proposition 7 (first inequality), §V, paper line 146; proof App. C-B l. 436.

Verbatim: "Proposition 7. \(\xi(G \lor H)\leq \xi(G \boxtimes H) \leq \xi(G)\xi(H)\)."

Translation: ξ = `orthRank`.
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C17

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    orthRank (orProd G H) ≤ orthRank (strongProd G H)

end PaperAudit.C17
