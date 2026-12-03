import Mathlib

/-!
Claim C01 — Itai–Rodeh characterisation, Introduction, paper line 11.

Verbatim: "An equivalent characterization is: G contains a triangle iff M^3 has a non-zero
entry on its main diagonal."

Translation: G is a finite simple graph (`SimpleGraph`, undirected, loopless), M is
`G.adjMatrix ℕ`; "G contains a triangle" is `¬ G.CliqueFree 3`.
Deviations from the paper: none (simplicity is the paper's standing convention, l. 50).
-/

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
    (¬ G.CliqueFree 3) ↔ ∃ i : V, ((G.adjMatrix ℕ) ^ 3) i i ≠ 0

end PaperAudit.C01
