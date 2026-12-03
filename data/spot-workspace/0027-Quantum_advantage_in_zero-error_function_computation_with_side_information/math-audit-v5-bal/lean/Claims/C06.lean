import Mathlib

/-!
Claim C06 — Proposition 4 (first inequality), §III, paper line 96.

Verbatim: "Proposition 4. \(\chi(G \boxtimes H) \leq \chi(G \lor H) \leq \chi(G)\chi(H)\)."

Translation: χ is Mathlib's `chromaticNumber : ℕ∞`; this file is χ(G⊠H) ≤ χ(G∨H).
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C06

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (strongProd G H).chromaticNumber ≤ (orProd G H).chromaticNumber

end PaperAudit.C06
