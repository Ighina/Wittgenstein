import Mathlib

/-!
Claim C33 — §VI, equation (6), paper lines 254-256 (concluded at l. 274).

Verbatim: "Note \( V(C_{5} \vee C_{5}) = V(H_{5}^{2}(4)) = \mathbb{Z}_{5}^{\times 2} \). Thus, we conclude that ... H_{5}^{2}(4) \subseteq C_{5} \vee C_{5}. (6)"

Translation: ⊆ = spanning subgraph (l. 59) = `≤`; H_5^2(4) as in C32.
Deviations from the paper: none
-/

namespace PaperAudit.C33

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

/-- Cayley graph (Definition 6, l. 272, 299), additive: g ≠ h adjacent iff g - h ∈ S or h - g ∈ S. -/
def cay {Γ : Type} [AddGroup Γ] (S : Set Γ) : SimpleGraph Γ :=
  SimpleGraph.fromRel fun g h => g - h ∈ S

/-- The pentagon C₅. -/
abbrev C5 : SimpleGraph (Fin 5) := SimpleGraph.cycleGraph 5

def claim : Prop :=
  cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val + x.2.val} ≤ orProd C5 C5

end PaperAudit.C33
