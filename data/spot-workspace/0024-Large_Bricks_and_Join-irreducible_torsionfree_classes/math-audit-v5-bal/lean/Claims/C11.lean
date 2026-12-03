import Mathlib

/-!
Claim C11 — proof of Proposition 2.9 (⇒), §2, paper lines 57–59.

Verbatim: "assume that the monobrick is not directed. If the monobrick is empty, then f = 0 thus
it is not join irreducible. So assume it is non-empty. Then we can find f-simples B₁, B₂ such
that B₁↑ := {B ∈ simp(f) | B₁ ≺ B} and B₂↑ are disjoint."

Translation: simp(f) with ≺ is a partial order `P` (Remark 2.2). Directed (Definition 2.8,
l. 53): `P` nonempty and every finite subset has an upper bound. "B₁↑ and B₂↑ are disjoint"
is: no `c` with `B₁ ≤ c` and `B₂ ≤ c`.
Deviations from the paper: none (the nonemptiness hypothesis is the paper's "So assume it is
non-empty", l. 57). The poset is abstracted to an arbitrary partial order in `Type`.
-/

namespace PaperAudit.C11

/-- Definition 2.8 (l. 53). -/
def IsDirectedPoset (P : Type) [PartialOrder P] : Prop :=
  Nonempty P ∧ ∀ s : Finset P, ∃ u : P, ∀ x ∈ s, x ≤ u

def claim : Prop :=
  ∀ (P : Type) [PartialOrder P], Nonempty P → ¬ IsDirectedPoset P →
    ∃ b₁ b₂ : P, ¬ ∃ c : P, b₁ ≤ c ∧ b₂ ≤ c

end PaperAudit.C11
