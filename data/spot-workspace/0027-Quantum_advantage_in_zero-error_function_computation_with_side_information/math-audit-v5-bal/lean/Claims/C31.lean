import Mathlib

/-!
Claim C31 — §VI proof of Claim 3, paper line 276.

Verbatim: "\( C_{5} \vee C_{5} \) can also be written as \( C_{5} \vee C_{5} = Cay(\mathbb{Z}_{5}^{\times 2}, T) \) where \( T = \{ x \in \mathbb{Z}_{5}^{\times 2} : x_{1} \geq 4 \text{ or } x_{2} \geq 4 \} \)."

Translation: ℤ₅^{×2} = Fin 5 × Fin 5.
Deviations from the paper: none
-/

namespace PaperAudit.C31

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

/-- Cayley graph (Definition 6, l. 272, 299), additive: g ≠ h adjacent iff g - h ∈ S or h - g ∈ S. -/
def cay {Γ : Type} [AddGroup Γ] (S : Set Γ) : SimpleGraph Γ :=
  SimpleGraph.fromRel fun g h => g - h ∈ S

/-- The pentagon C₅. -/
abbrev C5 : SimpleGraph (Fin 5) := SimpleGraph.cycleGraph 5

def claim : Prop :=
  orProd C5 C5 = cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val ∨ 4 ≤ x.2.val}

end PaperAudit.C31
