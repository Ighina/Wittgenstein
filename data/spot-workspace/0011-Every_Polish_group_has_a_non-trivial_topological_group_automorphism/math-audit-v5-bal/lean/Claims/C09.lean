import Mathlib

/-!
Claim C09 — Lemma 2.3, §2, paper lines 67–70.

Verbatim: "Let (G, +, τ) be a Boolean Hausdorff topological group. For every finite collection
{xi}i<n ⊆ G of Z₂-linearly independent elements, there exists an identity neighbourhood U such that
(1) for every two distinct elements x, x′ ∈ L := span{xi}i<n, (x + U) ∩ (x′ + U) = ∅; and
(2) FL := G \ (L + U) has empty interior."

Translation: Boolean group with its Z₂-structure = `[AddCommGroup G] [Module (ZMod 2) G]`;
the family is `x : Fin n → G`, independence `LinearIndependent (ZMod 2) x`;
L = `Submodule.span (ZMod 2) (Set.range x)`; translate `a + U` = `(a + ·) '' U`;
`L + U` is the pointwise sum of sets. "identity neighbourhood" = open set containing 0, as in the
proof (𝒫 ⊆ τ, l. 74).
Deviations from the paper: `G : Type`; identity neighbourhood read as open (l. 74).
-/

namespace PaperAudit.C09

open scoped Pointwise

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] [TopologicalSpace G]
    [IsTopologicalAddGroup G] [T2Space G] (n : ℕ) (x : Fin n → G),
    LinearIndependent (ZMod 2) x →
    ∃ U : Set G, IsOpen U ∧ (0 : G) ∈ U ∧
      (∀ a ∈ Submodule.span (ZMod 2) (Set.range x), ∀ b ∈ Submodule.span (ZMod 2) (Set.range x),
        a ≠ b → Disjoint ((a + ·) '' U) ((b + ·) '' U)) ∧
      interior (((Submodule.span (ZMod 2) (Set.range x) : Set G) + U)ᶜ) = ∅

end PaperAudit.C09
