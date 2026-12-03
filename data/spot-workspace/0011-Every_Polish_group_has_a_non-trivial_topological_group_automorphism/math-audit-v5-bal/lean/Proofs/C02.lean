import Mathlib

/-!
Claim C02 — §2 remark, paper lines 36–39.

Verbatim: "Given an abstract Boolean group G, we endow it with its canonical structure as a vector
space over the field of two elements Z_2. This vector space structure gives rise to a linear
isomorphism between G and a direct sum of κ copies of Z_2 for some cardinal κ."

Translation: a Boolean group with its canonical Z₂-vector-space structure is rendered
`[AddCommGroup G] [Module (ZMod 2) G]` (the Z₂-module structure on a Boolean group is unique).
A direct sum of κ copies of Z₂ is `ι →₀ ZMod 2` with `#ι = κ`.
Deviations from the paper: `G : Type`, the index type is in `Type`.
-/

namespace PaperAudit.C02

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G],
    ∃ ι : Type, Nonempty (G ≃ₗ[ZMod 2] (ι →₀ ZMod 2))

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro G _ _
  exact ⟨_, ⟨(Module.Basis.ofVectorSpace (ZMod 2) G).repr⟩⟩

end PaperAudit.C02
