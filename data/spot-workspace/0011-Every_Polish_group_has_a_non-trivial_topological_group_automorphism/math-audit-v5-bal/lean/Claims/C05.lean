import Mathlib

/-!
Claim C05 — §2 remark, paper lines 42–44.

Verbatim: "...when κ = n < ω, the automorphism group of G is precisely the general linear
group GL_n(Z_2) because every group automorphism of a Boolean group is a linear
Z_2-automorphism."

Translation: G a Z₂-vector space with G ≅ (Z₂)ⁿ (κ = n). Two conclusions:
(a) every group automorphism `f : AddAut G` is Z₂-linear;
(b) the automorphism group is isomorphic (as a group) to `GL (Fin n) (ZMod 2)`; Mathlib gives
`AddAut G` an additive group structure (composition written `+`), so it is wrapped in
`Multiplicative`.
Deviations from the paper: `G : Type`. (Version 2: conclusion (b) added after statement audit.)
-/

namespace PaperAudit.C05

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] (n : ℕ),
    Nonempty (G ≃ₗ[ZMod 2] (Fin n → ZMod 2)) →
      (∀ (f : AddAut G) (c : ZMod 2) (x : G), f (c • x) = c • f x) ∧
      Nonempty (Multiplicative (AddAut G) ≃* GL (Fin n) (ZMod 2))

end PaperAudit.C05
