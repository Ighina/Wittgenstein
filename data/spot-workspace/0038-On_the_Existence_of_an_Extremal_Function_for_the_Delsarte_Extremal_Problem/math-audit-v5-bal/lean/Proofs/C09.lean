import Mathlib

/-!
Claim C09 — Lemma 2 (second part), paper line 90.

Verbatim: "Furthermore, if at least one of the \( K_n \)'s has non-empty interior, then
\( H \) is open."

Translation: as C08; H = `AddSubgroup.closure (⋃ n, K n)`.
Deviations from the paper: none (σ-compactness of the K_n kept as in the lemma's setting).
-/

namespace PaperAudit.C09

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] (K : ℕ → Set G),
    (∀ n, IsSigmaCompact (K n)) → (∃ n, (interior (K n)).Nonempty) →
      IsOpen ((AddSubgroup.closure (⋃ n, K n) : AddSubgroup G) : Set G)

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

theorem proved : claim := by
  intro G _ _ _ _ _ K _ ⟨n, x, hx⟩
  apply AddSubgroup.isOpen_of_mem_nhds (H := AddSubgroup.closure (⋃ n, K n)) (g := x)
  have hsub : interior (K n) ⊆ ((AddSubgroup.closure (⋃ n, K n) : AddSubgroup G) : Set G) :=
    fun y hy => AddSubgroup.subset_closure (Set.mem_iUnion.2 ⟨n, interior_subset hy⟩)
  exact Filter.mem_of_superset (isOpen_interior.mem_nhds hx) hsub

end PaperAudit.C09
