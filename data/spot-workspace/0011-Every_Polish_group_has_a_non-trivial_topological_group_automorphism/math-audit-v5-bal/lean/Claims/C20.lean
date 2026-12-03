import Mathlib

/-!
Claim C20 — proof of Theorem 1.1, paper line 110.

Verbatim: "By item (2) of Lemma 2.3, H is dense in G since it contains the dense subset
U + span{x_i}_{i<n}."

Translation: if the complement of L + U has empty interior (item (2)), then L + U is dense, and any
subgroup H containing L + U is dense.
Deviations from the paper: stated for arbitrary sets L, U in an additive group (only (2) is used).
-/

namespace PaperAudit.C20

open scoped Pointwise

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] (L U : Set G) (H : AddSubgroup G),
    interior ((L + U)ᶜ) = ∅ → L + U ⊆ (H : Set G) → Dense (H : Set G)

end PaperAudit.C20
