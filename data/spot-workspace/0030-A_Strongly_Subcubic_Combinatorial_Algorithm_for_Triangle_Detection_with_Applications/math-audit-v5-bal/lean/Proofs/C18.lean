import Mathlib

/-!
Claim C18 — Case 2.1, levels, paper lines 112–113.

Verbatim: "Case 2.1: Exactly one vertex, namely a, appears on level 1. Then b and c appear on
the next level (level 2) of the BFS tree."

Translation: BFS level of v from s = graph distance `G.dist s v`. Context (l. 109–110):
s ∉ {a,b,c}, s ∈ N(a). "Exactly one vertex of T, namely a, on level 1" = s ~ a, ¬ s ~ b,
¬ s ~ c. T = {a,b,c} is a triangle.
Deviations from the paper: none.
-/

namespace PaperAudit.C18

def claim : Prop :=
  ∀ (V : Type) (G : SimpleGraph V) (s a b c : V),
    G.Adj a b → G.Adj a c → G.Adj b c →
    s ≠ a → s ≠ b → s ≠ c →
    G.Adj s a → ¬ G.Adj s b → ¬ G.Adj s c →
    G.dist s b = 2 ∧ G.dist s c = 2

end PaperAudit.C18

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V G s a b c hab hac hbc hsa hsb hsc ha hnb hnc
  have key : ∀ y, G.Adj a y → s ≠ y → ¬ G.Adj s y → G.dist s y = 2 := by
    intro y hay hsy hn
    have hle : G.dist s y ≤ 2 := by
      have := SimpleGraph.dist_le (SimpleGraph.Walk.cons ha (SimpleGraph.Walk.cons hay SimpleGraph.Walk.nil))
      simpa using this
    have hr : G.Reachable s y := ⟨SimpleGraph.Walk.cons ha (SimpleGraph.Walk.cons hay SimpleGraph.Walk.nil)⟩
    have h0 : G.dist s y ≠ 0 := fun h => hsy ((SimpleGraph.Reachable.dist_eq_zero_iff hr).1 h)
    have h1 : G.dist s y ≠ 1 := fun h => hn (SimpleGraph.dist_eq_one_iff_adj.1 h)
    omega
  exact ⟨key b hab hsb hnb, key c hac hsc hnc⟩

end PaperAudit.C18
