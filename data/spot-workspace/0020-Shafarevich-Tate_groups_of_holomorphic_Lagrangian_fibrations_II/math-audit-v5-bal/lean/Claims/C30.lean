import Mathlib

/-!
Claim C30 — Lemma 3.0.2, §3, paper lines 324–328.

Verbatim: "Let φ be an r-torsion element in III. Cover B by small open subsets Ui and represent φ
by a Čech cocycle (φij), φij ∈ Aut⁰_{X/B}(Uij). Then we can choose φij in such a way that rφij is
the identity automorphism of Xij for each i, j."

Translation: the group law of Aut⁰_{X/B} is written additively (as the paper does, l. 326–328).
r-torsion of the class means r·φ_ij = β_j − β_i for some 0-cochain β. Every element of Aut⁰ is
exp(v) of a vertical vector field (Def 1.1.4): modelled by a surjective additive map e from a
ℂ-vector space V (vertical vector fields) onto G. Claim: there is a 0-cochain γ with
r·(φ_ij + γ_i − γ_j) = 0, i.e. the cohomologous cocycle φ_ij + γ_i − γ_j works.
Deviations from the paper: all sections are taken in one abelian group G (restrictions to U_ij
suppressed); this is the algebraic content of the lemma.
-/

namespace PaperAudit.C30

def claim : Prop :=
  ∀ (ι V G : Type) [AddCommGroup V] [Module ℂ V] [AddCommGroup G]
    (e : V →+ G), Function.Surjective e →
    ∀ (r : ℕ), 0 < r → ∀ (φ : ι → ι → G) (β : ι → G),
      (∀ i j, r • φ i j = β j - β i) →
      ∃ γ : ι → G, ∀ i j, r • (φ i j + γ i - γ j) = 0

end PaperAudit.C30
