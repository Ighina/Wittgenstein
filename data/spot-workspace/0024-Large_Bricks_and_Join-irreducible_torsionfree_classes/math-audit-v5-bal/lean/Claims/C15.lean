import Mathlib

/-!
Claim C15 — order-theoretic core of Corollary 2.10, §2, paper lines 75 and 77.

Verbatim (l. 75): "the monobrick of f-simple modules is directed and has finite height (i.e. it
has a maximum)." (l. 77): "the monobrick being directed and of finite height means that there
exists a top element."

Translation: the poset `P` of f-simples (Remark 2.2), whose elements are finite-dimensional
modules; a proper monomorphism strictly increases dimension, modelled by a strictly monotone
`d : P → ℕ` (notation.md, l. 39). Directed: Definition 2.8 (l. 53). Finite height: there is a
uniform bound `n` on the size of chains (every chain is finite with at most `n` elements).
"Has a maximum": a greatest element. The claim is the paper's "i.e." equivalence.
Deviations from the paper: the dimension function `d` is the implicit finite-dimensionality
of Λ-mod (l. 21, l. 39); without it the "⇐" direction is false for abstract posets.
-/

namespace PaperAudit.C15

/-- Definition 2.8 (l. 53). -/
def IsDirectedPoset (P : Type) [PartialOrder P] : Prop :=
  Nonempty P ∧ ∀ s : Finset P, ∃ u : P, ∀ x ∈ s, x ≤ u

/-- Finite height: chains have uniformly bounded finite size. -/
def FiniteHeight (P : Type) [PartialOrder P] : Prop :=
  ∃ n : ℕ, ∀ s : Set P, IsChain (· ≤ ·) s → s.Finite ∧ s.ncard ≤ n

def claim : Prop :=
  ∀ (P : Type) [PartialOrder P] (d : P → ℕ), StrictMono d →
    ((IsDirectedPoset P ∧ FiniteHeight P) ↔ ∃ t : P, IsGreatest Set.univ t)

end PaperAudit.C15
