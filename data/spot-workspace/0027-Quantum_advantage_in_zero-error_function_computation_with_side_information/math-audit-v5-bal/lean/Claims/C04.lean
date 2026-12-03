import Mathlib

/-!
Claim C04 — Proposition 3 (equality), §III, paper line 94; proof App. A l. 376-381.

Verbatim: "Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\)."

Translation: α is Mathlib's `indepNum`; this file is the equality α(G∨H) = α(G)α(H).
Deviations from the paper: graphs taken finite (`Fintype` vertex types), as throughout the paper (l. 142).
-/

namespace PaperAudit.C04

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).indepNum = G.indepNum * H.indepNum

end PaperAudit.C04
