import Mathlib

/-!
Claim C34 — proof of Lemma 5.1, layers of a face of a quadrangulation, §5, line 434.

Verbatim: "Observe that in the BFS-traversal, for each quadrangle q = (q_1, q_2, q_3, q_4) we have
that w.l.o.g. q_1 ∈ L_i, q_2, q_4 ∈ L_{i+1}. We add edge (q_2, q_4) to triangulate q"

Translation: `a b c d` are the BFS layers of q1 q2 q3 q4 in cyclic order. G is bipartite
(Section 5), so no edge is intra-layer and adjacent vertices lie in layers differing by
exactly one. The w.l.o.g. (relabelling the cycle) amounts to: some pair of opposite vertices
shares a layer, so the added diagonal is intra-layer.
Deviations from the paper: the conclusion is the relabelling-invariant form (a = c ∨ b = d).
-/

namespace PaperAudit.C34

/-- Layers of adjacent vertices in a bipartite BFS-layered graph differ by exactly one. -/
def step (a b : ℕ) : Prop := a = b + 1 ∨ b = a + 1

def claim : Prop :=
  ∀ a b c d : ℕ, step a b → step b c → step c d → step d a → a = c ∨ b = d

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro a b c d h1 h2 h3 h4
  unfold step at *
  omega

end PaperAudit.C34
