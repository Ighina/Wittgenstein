import Mathlib

/-!
Claim C01 — Proposition 2.1, §2, paper lines 25–26.

Verbatim: "Let G be a topological group. If G is not abelian or it has an element of order
greater than 2, then G has a non-trivial topological automorphism."

Translation: topological automorphism = `G ≃ₜ* G` (group iso + homeomorphism, l. 1);
non-trivial = `≠ ContinuousMulEquiv.refl G`. "order greater than 2" includes infinite order,
rendered `orderOf x = 0 ∨ 2 < orderOf x` (Mathlib: `orderOf x = 0` iff infinite order).
Deviations from the paper: `G : Type` (universe 0).
-/

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G],
    ((∃ a b : G, a * b ≠ b * a) ∨ (∃ x : G, orderOf x = 0 ∨ 2 < orderOf x)) →
    ∃ φ : G ≃ₜ* G, φ ≠ ContinuousMulEquiv.refl G

end PaperAudit.C01
