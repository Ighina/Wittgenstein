import Mathlib

/-!
Claim C24 — Theorem 3.1, §3, paper line 126.

Verbatim: "A non-trivial Polish group cannot be uniquely homogeneous."

Translation: uniquely homogeneous (l. 114: "for any two points p, q ∈ X there is a unique
homeomorphism carrying p to q") = `∀ p q, ∃! h : X ≃ₜ X, h p = q`; non-trivial group =
`Nontrivial G` (more than one element).
Deviations from the paper: `G : Type`.
-/

namespace PaperAudit.C24

/-- The paper's definition (l. 114). -/
def UniquelyHomogeneous (X : Type) [TopologicalSpace X] : Prop :=
  ∀ p q : X, ∃! h : X ≃ₜ X, h p = q

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    Nontrivial G → ¬ UniquelyHomogeneous G

end PaperAudit.C24
