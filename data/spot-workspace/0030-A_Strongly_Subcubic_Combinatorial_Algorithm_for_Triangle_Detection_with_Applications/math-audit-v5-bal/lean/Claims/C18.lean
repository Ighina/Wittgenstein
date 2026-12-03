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
