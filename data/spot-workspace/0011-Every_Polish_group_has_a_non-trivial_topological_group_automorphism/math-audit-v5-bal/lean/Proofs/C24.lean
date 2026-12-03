import Mathlib

/-!
Claim C24 — Theorem 3.1, §3, paper line 126.

Verbatim: "A non-trivial Polish group cannot be uniquely homogeneous."

Translation: uniquely homogeneous (l. 114: "for any two points p, q ∈ X there is a unique
homeomorphism carrying p to q") = `∀ p q, ∃! h : X ≃ₜ X, h p = q`; non-trivial group =
`Nontrivial G` (more than one element).
Deviations from the paper: `G : Type`.
-/

namespace PaperAudit.C24

/-- The paper's definition (l. 114). -/
def UniquelyHomogeneous (X : Type) [TopologicalSpace X] : Prop :=
  ∀ p q : X, ∃! h : X ≃ₜ X, h p = q

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    Nontrivial G → ¬ UniquelyHomogeneous G

end PaperAudit.C24

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C24.lean): DO NOT EDIT ====

namespace PaperAudit.C24

theorem refuted : ¬ claim := by
  intro hc
  letI : TopologicalSpace (Multiplicative (ZMod 2)) := ⊥
  haveI : DiscreteTopology (Multiplicative (ZMod 2)) := ⟨rfl⟩
  have two : ∀ a b c : Multiplicative (ZMod 2), a ≠ c → b ≠ c → a = b := by decide
  have hU : UniquelyHomogeneous (Multiplicative (ZMod 2)) := by
    intro p q
    have key : ∀ h1 h2 : Multiplicative (ZMod 2) ≃ₜ Multiplicative (ZMod 2),
        h1 p = h2 p → h1 = h2 := by
      intro h1 h2 e
      ext x
      by_cases hx : x = p
      · subst hx; exact e
      · exact two _ _ (h2 p) (fun h => hx (h1.injective (h.trans e.symm)))
          (fun h => hx (h2.injective h))
    let sw : Multiplicative (ZMod 2) ≃ₜ Multiplicative (ZMod 2) :=
      { toEquiv := Equiv.swap p q
        continuous_toFun := continuous_of_discreteTopology
        continuous_invFun := continuous_of_discreteTopology }
    refine ⟨sw, ?_, ?_⟩
    · exact Equiv.swap_apply_left p q
    · intro h' hh
      exact key h' sw (hh.trans (Equiv.swap_apply_left p q).symm)
  exact hc (Multiplicative (ZMod 2)) inferInstance hU

end PaperAudit.C24
