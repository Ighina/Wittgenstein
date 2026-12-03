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
