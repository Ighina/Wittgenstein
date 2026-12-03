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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ G _ hfree X Y hYX hY
  by_contra hcon
  push_neg at hcon
  obtain ⟨a1, ha1, a2, ha2, a3, ha3, h12, h13, h23⟩ := Finset.two_lt_card.1 hcon
  obtain ⟨b1, hb1, b2, hb2, b3, hb3, g12, g13, g23⟩ := Finset.two_lt_card.1 (by omega : 2 < Y.card)
  have key : ∀ a ∈ projClass G X Y, ∀ b ∈ Y, G.Adj a b := by
    intro a ha b hb
    have := (Finset.mem_filter.1 ha).2
    rw [← this] at hb
    exact (Finset.mem_filter.1 hb).2
  have dis : ∀ a ∈ projClass G X Y, ∀ b ∈ Y, a ≠ b := by
    intro a ha b hb h
    subst h
    exact G.loopless.irrefl _ (key a ha a hb)
  apply hfree a1 a2 a3 b1 b2 b3
  · simp only [List.nodup_cons, List.mem_cons, List.not_mem_nil, or_false, not_or, List.nodup_nil, and_true]
    refine ⟨⟨h12, h13, dis _ ha1 _ hb1, dis _ ha1 _ hb2, dis _ ha1 _ hb3⟩,
      ⟨h23, dis _ ha2 _ hb1, dis _ ha2 _ hb2, dis _ ha2 _ hb3⟩,
      ⟨dis _ ha3 _ hb1, dis _ ha3 _ hb2, dis _ ha3 _ hb3⟩, ⟨g12, g13⟩, g23, not_false⟩
  · intro a ha b hb
    simp only [List.mem_cons, List.not_mem_nil, or_false] at ha hb
    rcases ha with rfl | rfl | rfl <;> rcases hb with rfl | rfl | rfl <;>
      exact key _ (by assumption) _ (by assumption)

end PaperAudit.C09
