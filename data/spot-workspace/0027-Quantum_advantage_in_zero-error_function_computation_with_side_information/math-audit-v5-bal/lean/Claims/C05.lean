import Mathlib

/-!
Claim C05 — Proposition 3 (inequality), §III, paper line 94; proof App. A l. 383.

Verbatim: "Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\)."

Translation: α is `indepNum`; this file is α(G)α(H) ≤ α(G⊠H).
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C05

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    G.indepNum * H.indepNum ≤ (strongProd G H).indepNum

end PaperAudit.C05
