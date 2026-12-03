import Mathlib

/-!
Claim C09 — proof of Claim 2, paper line 31.

Verbatim: "Since G is planar, it is K_3,3-free, so |C_Y| ≤ 2 for all such Y."
("such Y": Y ⊆ X with |Y| ≥ 3, l. 29.)

Translation: C_Y := {v ∈ V(G) : N(v) ∩ X = Y} (l. 11), rendered as `X.filter (G.Adj v) = Y`.
"K_{3,3}-free" = no (not necessarily induced) subgraph isomorphic to K_{3,3}, defined below.
Deviations from the paper: planarity is replaced by its consequence K_{3,3}-freeness, which is
the only property of planarity the paper uses at this step (l. 31).
-/

namespace PaperAudit.C09

/-- `G` has no subgraph isomorphic to `K_{3,3}`: there are no six distinct vertices
`a₁ a₂ a₃ b₁ b₂ b₃` with every `aᵢ` adjacent to every `bⱼ`. -/
def K33Free {V : Type} (G : SimpleGraph V) : Prop :=
  ∀ a₁ a₂ a₃ b₁ b₂ b₃ : V, [a₁, a₂, a₃, b₁, b₂, b₃].Nodup →
    ¬ (∀ a ∈ [a₁, a₂, a₃], ∀ b ∈ [b₁, b₂, b₃], G.Adj a b)

/-- The X-projection class `C_Y = {v : N(v) ∩ X = Y}` (paper l. 11). -/
def projClass {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (X Y : Finset V) : Finset V :=
  Finset.univ.filter (fun v => X.filter (fun x => G.Adj v x) = Y)

def claim : Prop :=
  ∀ {V : Type} [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
    K33Free G → ∀ X Y : Finset V, Y ⊆ X → 3 ≤ Y.card → (projClass G X Y).card ≤ 2

end PaperAudit.C09
