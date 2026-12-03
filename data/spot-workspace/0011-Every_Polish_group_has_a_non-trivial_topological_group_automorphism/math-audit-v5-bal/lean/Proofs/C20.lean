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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open scoped Pointwise in
theorem proved : claim := by
  intro G _ _ L U H h hsub
  have hd : Dense (L + U) := by
    rw [dense_iff_closure_eq]
    have := interior_compl (s := L + U)
    rw [h] at this
    have h2 : (closure (L + U))ᶜ = ∅ := this.symm
    simpa using h2
  exact hd.mono hsub

end PaperAudit.C20
