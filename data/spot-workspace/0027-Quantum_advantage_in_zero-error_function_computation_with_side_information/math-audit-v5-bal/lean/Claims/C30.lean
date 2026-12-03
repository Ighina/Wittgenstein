import Mathlib

/-!
Claim C30 — §VI proof of Claim 3, paper line 276.

Verbatim: "Since \( C_{5} = Cay(\mathbb{Z}_{5}, \{ x \in \mathbb{Z}_{5} : x \geq 4 \}) \)"

Translation: ℤ₅ = Fin 5 with addition mod 5; 'x ≥ 4' compares the representative in {0,…,4} (l. 234, 270); C₅ = `cycleGraph 5`.
Deviations from the paper: none
-/

namespace PaperAudit.C30

/-- Cayley graph (Definition 6, l. 272, 299), additive: g ≠ h adjacent iff g - h ∈ S or h - g ∈ S. -/
def cay {Γ : Type} [AddGroup Γ] (S : Set Γ) : SimpleGraph Γ :=
  SimpleGraph.fromRel fun g h => g - h ∈ S

def claim : Prop :=
  SimpleGraph.cycleGraph 5 = cay {x : Fin 5 | 4 ≤ x.val}

end PaperAudit.C30
