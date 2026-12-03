import Mathlib

/-!
Claim C32 — §VI proof of Claim 3, paper line 274.

Verbatim: "notice that \( H_{5}^{2}(4) = Cay(\mathbb{Z}_{5}^{\times 2}, S) \) where \( S = \{ x \in \mathbb{Z}_{5}^{\times 2} : x_{1} + x_{2} \geq 4 \} \). Since \( x_{1} \geq 4 \) or \( x_{2} \geq 4 \) implies \( x_{1} + x_{2} \geq 4 \), we have \( E(C_{5} \vee C_{5}) \subseteq E(H_{5}^{2}(4)) \)."

Translation: Sum taken in ℕ (l. 270). E(A) ⊆ E(B) on the same vertex set is `A ≤ B`.
Deviations from the paper: none
-/

namespace PaperAudit.C32

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

/-- Cayley graph (Definition 6, l. 272, 299), additive: g ≠ h adjacent iff g - h ∈ S or h - g ∈ S. -/
def cay {Γ : Type} [AddGroup Γ] (S : Set Γ) : SimpleGraph Γ :=
  SimpleGraph.fromRel fun g h => g - h ∈ S

/-- The pentagon C₅. -/
abbrev C5 : SimpleGraph (Fin 5) := SimpleGraph.cycleGraph 5

def claim : Prop :=
  orProd C5 C5 ≤ cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val + x.2.val}

end PaperAudit.C32
