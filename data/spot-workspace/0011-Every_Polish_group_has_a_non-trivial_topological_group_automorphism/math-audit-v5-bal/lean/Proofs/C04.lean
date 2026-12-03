import Mathlib

/-!
Claim C04 — §2 remark, paper line 41.

Verbatim: "In the former case, G is discrete" (the former case: G countable with a Polish group
topology).

Translation: a countable Polish group carries the discrete topology.
Deviations from the paper: `G : Type`; Booleanness (context) is dropped, which generalises.
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G]
    [Countable G], DiscreteTopology G

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro G _ _ _ _ _
  have : BaireSpace G := inferInstance
  have hU : (⋃ g : G, ({g} : Set G)) = Set.univ := by
    ext x; simp
  obtain ⟨g, hg⟩ := nonempty_interior_of_iUnion_of_closed (fun g : G => (isClosed_singleton : IsClosed ({g} : Set G))) (by rw [hU])
  have hopen : IsOpen ({g} : Set G) := by
    obtain ⟨x, hx⟩ := hg
    have : interior ({g} : Set G) = {g} := by
      have h1 : interior ({g} : Set G) ⊆ {g} := interior_subset
      have : x = g := h1 hx
      subst this
      exact Set.Subset.antisymm h1 (by simpa using hx)
    rw [← this]; exact isOpen_interior
  have h1 : IsOpen ({1} : Set G) := by
    have := (Homeomorph.mulLeft g⁻¹).isOpenMap _ hopen
    simpa using this
  exact discreteTopology_of_isOpen_singleton_one h1

end PaperAudit.C04
