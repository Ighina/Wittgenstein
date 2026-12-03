import Mathlib

/-!
Claim C24 — Lemma 3.8, §3, paper line 159.

Verbatim: "Let G be a non-empty connected graph, then G contains a spanning tree (i.e. an
acyclic connected subgraph containing all the vertices)."

Translation: `G : SimpleGraph V` on an arbitrary (possibly infinite) vertex type; a spanning
tree is a subgraph `T ≤ G` on the same vertex set with `T.IsTree` (connected and acyclic).
Deviations from the paper: "graph" is read as a simple graph (the paper applies it to the
underlying graph of a Hasse quiver, which has no loops or multiple edges). `G.Connected` in
Mathlib already includes nonemptiness; the explicit `Nonempty V` is the paper's "non-empty".
-/

namespace PaperAudit.C24

def claim : Prop :=
  ∀ (V : Type) (G : SimpleGraph V), Nonempty V → G.Connected →
    ∃ T : SimpleGraph V, T ≤ G ∧ T.IsTree

end PaperAudit.C24

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C24.lean): DO NOT EDIT ====

namespace PaperAudit.C24

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
theorem proved : claim := by
  intro V G _ h
  exact h.exists_isTree_le

-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C24
