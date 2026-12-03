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
