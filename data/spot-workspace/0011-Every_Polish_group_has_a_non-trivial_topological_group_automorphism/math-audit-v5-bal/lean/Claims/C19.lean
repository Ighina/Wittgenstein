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
