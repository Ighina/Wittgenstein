import Mathlib

/-!
Claim C07 — Proposition 4 (second inequality), §III, paper line 96.

Verbatim: "Proposition 4. \(\chi(G \boxtimes H) \leq \chi(G \lor H) \leq \chi(G)\chi(H)\)."

Translation: χ is `chromaticNumber : ℕ∞`; this file is χ(G∨H) ≤ χ(G)χ(H).
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C07

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).chromaticNumber ≤ G.chromaticNumber * H.chromaticNumber

end PaperAudit.C07
