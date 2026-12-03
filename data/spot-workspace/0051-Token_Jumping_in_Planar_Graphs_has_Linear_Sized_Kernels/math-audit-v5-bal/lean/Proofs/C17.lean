import Mathlib

/-!
Claim C17 — proof of Claim 4, paper line 72.

Verbatim: "that \( 2\alpha(H) \geq |V(H)| \) when \( H \) is a linear forest"

Translation: a linear forest ("disjoint union of paths", l. 72) is a finite acyclic simple graph
of maximum degree ≤ 2. 2α(H) ≥ |V(H)| is rendered as: there is an independent set I with
|V(H)| ≤ 2|I|.
Deviations from the paper: none.
-/

namespace PaperAudit.C17

def claim : Prop :=
  ∀ {V : Type} [Fintype V] [DecidableEq V] (H : SimpleGraph V) [DecidableRel H.Adj],
    H.IsAcyclic → (∀ v, H.degree v ≤ 2) →
    ∃ I : Finset V, H.IsIndepSet (I : Set V) ∧ Fintype.card V ≤ 2 * I.card

end PaperAudit.C17

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C17.lean): DO NOT EDIT ====

namespace PaperAudit.C17

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ H _ hac _
  classical
  let c := hac.coloringTwo
  have hsum := Finset.card_filter_add_card_filter_not (s := (Finset.univ : Finset V)) (fun v => c v = 0)
  rw [Finset.card_univ] at hsum
  by_cases h : Fintype.card V ≤ 2 * (Finset.univ.filter (fun v => c v = 0)).card
  · refine ⟨Finset.univ.filter (fun v => c v = 0), ?_, h⟩
    intro a ha b hb _ hadj
    simp at ha hb
    exact c.valid hadj (ha.trans hb.symm)
  · refine ⟨Finset.univ.filter (fun v => ¬ c v = 0), ?_, by omega⟩
    intro a ha b hb _ hadj
    simp at ha hb
    have h1 : ∀ x : Fin 2, ¬ x = 0 → x = 1 := by decide
    exact c.valid hadj ((h1 _ ha).trans (h1 _ hb).symm)

end PaperAudit.C17
