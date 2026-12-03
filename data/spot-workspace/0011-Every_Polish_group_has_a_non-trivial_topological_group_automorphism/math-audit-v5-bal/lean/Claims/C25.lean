import Mathlib

/-!
Claim C25 — §3, paper line 120.

Verbatim: "...uniquely homogeneous locally compact Polish spaces are homeomorphic to their
homeomorphism groups and thus carry the structure of boolean locally compact Polish groups with no
non-trivial topological automorphisms"

Translation: the group-theoretic core used for Theorem 3.1: a topological group that is uniquely
homogeneous as a space is Boolean (`g * g = 1`) and its only topological automorphism is the
identity.
Deviations from the paper: stated for every topological group (local compactness / Polishness and
the identification with the homeomorphism group are not needed for this core and are dropped;
this generalises). `G : Type`.
-/

namespace PaperAudit.C25

/-- The paper's definition (l. 114). -/
def UniquelyHomogeneous (X : Type) [TopologicalSpace X] : Prop :=
  ∀ p q : X, ∃! h : X ≃ₜ X, h p = q

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G],
    UniquelyHomogeneous G →
      (∀ g : G, g * g = 1) ∧ ∀ φ : G ≃ₜ* G, φ = ContinuousMulEquiv.refl G

end PaperAudit.C25
