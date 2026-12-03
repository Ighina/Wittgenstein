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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

lemma add_lin {G : Type} [AddCommGroup G] [Module (ZMod 2) G] (f : AddAut G) (c : ZMod 2) (x : G) :
    f (c • x) = c • f x := by
  have : c = 0 ∨ c = 1 := by revert c; decide
  rcases this with rfl | rfl <;> simp

def aut2lin (G : Type) [AddCommGroup G] [Module (ZMod 2) G] :
    Multiplicative (AddAut G) ≃* (G ≃ₗ[ZMod 2] G) where
  toFun f := AddEquiv.toLinearEquiv (Multiplicative.toAdd f) (add_lin _)
  invFun g := Multiplicative.ofAdd g.toAddEquiv
  left_inv f := rfl
  right_inv g := by ext; rfl
  map_mul' f g := by ext; rfl

def conjE {G V : Type} [AddCommGroup G] [Module (ZMod 2) G] [AddCommGroup V] [Module (ZMod 2) V]
    (e : G ≃ₗ[ZMod 2] V) : (G ≃ₗ[ZMod 2] G) ≃* (V ≃ₗ[ZMod 2] V) where
  toFun g := e.symm.trans (g.trans e)
  invFun h := e.trans (h.trans e.symm)
  left_inv g := by ext x; simp
  right_inv h := by ext x; simp
  map_mul' g h := by ext x; simp

theorem proved : claim := by
  intro G _ _ n ⟨e⟩
  refine ⟨fun f c x => add_lin f c x, ⟨?_⟩⟩
  exact ((aut2lin G).trans (conjE e)).trans
    ((LinearMap.GeneralLinearGroup.generalLinearEquiv (ZMod 2) (Fin n → ZMod 2)).symm.trans
      Matrix.GeneralLinearGroup.toLin.symm)

end PaperAudit.C05
