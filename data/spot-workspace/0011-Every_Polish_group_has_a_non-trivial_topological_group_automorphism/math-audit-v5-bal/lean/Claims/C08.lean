import Mathlib

/-!
Claim C08 — Lemma 2.2, §2, paper lines 53–55.

Verbatim: "Let G be a Polish group and H a dense subgroup of G. Then every topological
automorphism of H extends uniquely to a topological automorphism of G."

Translation: `H : Subgroup G` with the subspace topology (Mathlib instance), dense as a set.
"extends" means `ψ h = φ h` for `h ∈ H`; uniqueness via `∃!`.
Deviations from the paper: `G : Type`.
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G]
    (H : Subgroup G), Dense (H : Set G) →
    ∀ φ : H ≃ₜ* H, ∃! ψ : G ≃ₜ* G, ∀ h : H, ψ (h : G) = ((φ h : H) : G)

end PaperAudit.C08
