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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C33.lean): DO NOT EDIT ====

namespace PaperAudit.C33

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have h1 : (cay {x : Fin 5 × Fin 5 | 4 ≤ x.1.val + x.2.val}).Adj (0,0) (2,2) := by
    simp only [cay, SimpleGraph.fromRel_adj]
    decide
  have h2 := h h1
  simp only [orProd, SimpleGraph.fromRel_adj] at h2
  revert h2
  decide

end PaperAudit.C33
