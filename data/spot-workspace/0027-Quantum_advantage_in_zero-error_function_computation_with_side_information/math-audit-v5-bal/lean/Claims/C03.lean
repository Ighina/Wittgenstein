import Mathlib

/-!
Claim C03 — Proposition 2, §III, paper line 92.

Verbatim: "Proposition 2. \(G \boxtimes (H_1 \cup H_1) = G \boxtimes H_1 \cup G \boxtimes H_1\)."

Translation: Graph union on a common vertex type is `⊔`.
Deviations from the paper: the printed statement repeats H_1 (a typo making it trivial); formalised as the intended distributive law with H_1, H_2 on a common vertex type W.
-/

namespace PaperAudit.C03

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

def claim : Prop :=
  ∀ (V W : Type) (G : SimpleGraph V) (H₁ H₂ : SimpleGraph W),
    strongProd G (H₁ ⊔ H₂) = strongProd G H₁ ⊔ strongProd G H₂

end PaperAudit.C03
