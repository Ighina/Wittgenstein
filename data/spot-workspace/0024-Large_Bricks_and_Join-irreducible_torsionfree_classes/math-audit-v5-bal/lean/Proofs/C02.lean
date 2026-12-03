import Mathlib

/-!
Claim C02 — Introduction, paper line 15.

Verbatim: "However, in general we might have torsionfree classes which are join-irreducible,
but not completely join-irreducible. Clearly, such classes can only occur when the lattice of
torsionfree classes is infinite."

Translation: the lattice of torsionfree classes is a complete lattice `L`. "Join-irreducible"
is Definition 2.1/2.7 (l. 51): `l` is not the bottom and `l = x ⊔ y → l = x ∨ l = y`.
"Completely join-irreducible" (l. 9): `l` cannot be written as the join of an arbitrary set of
strictly smaller elements, i.e. for every `S` with all elements `< l`, `sSup S ≠ l`.
The claim is the contrapositive "finite ⇒ every join-irreducible is completely join-irreducible".
Deviations from the paper: the lattice is abstracted to an arbitrary finite complete lattice
in universe `Type` (the claim is lattice-theoretic and the paper offers no other reason).
-/

namespace PaperAudit.C02

/-- Definition 2.7 (l. 51). -/
def JoinIrred {L : Type} [CompleteLattice L] (l : L) : Prop :=
  l ≠ ⊥ ∧ ∀ x y : L, l = x ⊔ y → l = x ∨ l = y

/-- Completely join-irreducible (l. 9). -/
def CompletelyJoinIrred {L : Type} [CompleteLattice L] (l : L) : Prop :=
  ∀ S : Set L, (∀ s ∈ S, s < l) → sSup S ≠ l

def claim : Prop :=
  ∀ (L : Type) [CompleteLattice L] [Finite L] (l : L), JoinIrred l → CompletelyJoinIrred l

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro L _ _ l ⟨hbot, hirr⟩ S hS hsup
  have hfin : S.Finite := Set.toFinite S
  have key : ∀ T : Set L, T.Finite → (∀ s ∈ T, s < l) → sSup T < l := by
    intro T hT
    induction T, hT using Set.Finite.induction_on with
    | empty =>
      intro _
      rw [sSup_empty]
      exact bot_lt_iff_ne_bot.mpr hbot
    | insert ha hT ih =>
      rename_i a T
      intro h
      rw [sSup_insert]
      have h1 := h a (Set.mem_insert _ _)
      have h2 := ih (fun s hs => h s (Set.mem_insert_of_mem _ hs))
      have hle : a ⊔ sSup T ≤ l := sup_le h1.le h2.le
      refine lt_of_le_of_ne hle (fun heq' => ?_)
      have heq : l = a ⊔ sSup T := heq'.symm
      rcases hirr _ _ heq with h3 | h3
      · exact h1.ne h3.symm
      · exact h2.ne h3.symm
  exact (key S hfin hS).ne hsup

end PaperAudit.C02
