import Mathlib

/-!
Claim C15 — Theorem 1.1, paper line 11.

Verbatim: "Every Polish group with more than two elements admits a non-trivial topological
automorphism."

Translation: Polish group = group with a Polish topology making it a topological group (l. 1);
topological automorphism = `G ≃ₜ* G`; non-trivial = `≠ refl`; more than two elements = `2 < #G`.
Deviations from the paper: `G : Type`.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    2 < Cardinal.mk G → ∃ φ : G ≃ₜ* G, φ ≠ ContinuousMulEquiv.refl G

end PaperAudit.C15
