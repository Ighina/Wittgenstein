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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro P _ hne hnd
  classical
  by_contra hcon
  push_neg at hcon
  apply hnd
  refine ⟨hne, fun s => ?_⟩
  induction s using Finset.induction_on with
  | empty =>
    obtain ⟨p⟩ := hne
    exact ⟨p, by simp⟩
  | insert a s ha ih =>
    obtain ⟨u, hu⟩ := ih
    obtain ⟨c, hc1, hc2⟩ := hcon a u
    refine ⟨c, ?_⟩
    intro x hx
    rcases Finset.mem_insert.mp hx with rfl | hx
    · exact hc1
    · exact (hu x hx).trans hc2

end PaperAudit.C11
