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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C30.lean): DO NOT EDIT ====

namespace PaperAudit.C30

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim cay
  ext a b
  simp only [SimpleGraph.fromRel_adj, Set.mem_setOf_eq]
  revert a b
  decide

end PaperAudit.C30
