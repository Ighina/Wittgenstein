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
