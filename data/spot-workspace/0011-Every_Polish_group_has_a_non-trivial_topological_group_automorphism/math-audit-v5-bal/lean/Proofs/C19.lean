import Mathlib

/-!
Claim C19 — proof of Theorem 1.1, paper line 110.

Verbatim: "Note that U ⊆ span(Y) since if there were a u ∈ U \ span(Y), then certainly Y ∪ {u}
would be a linearly independent subset of U strictly larger than Y, contradicting the maximality
of the latter."

Translation: Y ⊆ U is a ⊆-maximal Z₂-linearly independent subset of U ⇒ U ⊆ span Y.
Deviations from the paper: stated for any Z₂-vector space G and any subset U (topology unused).
-/

namespace PaperAudit.C19

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] (U Y : Set G),
    Y ⊆ U → LinearIndependent (ZMod 2) (Subtype.val : Y → G) →
    (∀ Z : Set G, Y ⊆ Z → Z ⊆ U → LinearIndependent (ZMod 2) (Subtype.val : Z → G) → Z = Y) →
    U ⊆ Submodule.span (ZMod 2) Y

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

theorem proved : claim := by
  intro G _ _ U Y hYU hli hmax u hu
  by_contra hn
  have hnY : u ∉ Y := fun h => hn (Submodule.subset_span h)
  have hli0 : LinearIndepOn (ZMod 2) (id : G → G) Y := hli
  have hn' : (id u : G) ∉ Submodule.span (ZMod 2) ((id : G → G) '' Y) := by
    simpa using hn
  have hli' : LinearIndependent (ZMod 2) (Subtype.val : ↥(insert u Y) → G) :=
    LinearIndepOn.insert hli0 hn'
  have := hmax (insert u Y) (Set.subset_insert _ _) (Set.insert_subset hu hYU) hli'
  exact hnY (this ▸ Set.mem_insert u Y)

end PaperAudit.C19
