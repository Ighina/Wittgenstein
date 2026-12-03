import Mathlib

/-!
Claim C02 — Proposition 1, §III, paper line 90.

Verbatim: "Proposition 1. \(G \boxtimes H = G \lor H\)."

Translation: Strong and OR products per Definition 3 (l. 68-84), as graphs on V × W; equality of SimpleGraphs.
Deviations from the paper: none
-/

namespace PaperAudit.C02

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) (G : SimpleGraph V) (H : SimpleGraph W), strongProd G H = orProd G H

end PaperAudit.C02
