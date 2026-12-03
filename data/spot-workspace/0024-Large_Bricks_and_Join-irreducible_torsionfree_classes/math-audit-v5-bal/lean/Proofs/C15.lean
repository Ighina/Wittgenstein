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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro P _ d hd
  classical
  constructor
  · rintro ⟨⟨hne, hdir⟩, n, hn⟩
    by_contra hno
    have hno' : ∀ t : P, ∃ x, ¬ x ≤ t := by
      intro t
      by_contra h
      push_neg at h
      exact hno ⟨t, Set.mem_univ _, fun x _ => h x⟩
    have ext : ∀ k : ℕ, ∃ s : Finset P, IsChain (· ≤ ·) (s : Set P) ∧ s.card = k := by
      intro k
      induction k with
      | zero => exact ⟨∅, by simp, by simp⟩
      | succ k ih =>
        obtain ⟨s, hs, hc⟩ := ih
        obtain ⟨u, hu⟩ := hdir s
        obtain ⟨x, hx⟩ := hno' u
        obtain ⟨w, hw⟩ := hdir {u, x}
        have huw : u ≤ w := hw u (by simp)
        have hxw : x ≤ w := hw x (by simp)
        have huw' : u < w := lt_of_le_of_ne huw (by
          intro h; apply hx; rw [← h] at hxw; exact hxw)
        have hws : w ∉ s := fun h => lt_irrefl _ (lt_of_lt_of_le huw' (hu w h))
        refine ⟨insert w s, ?_, by rw [Finset.card_insert_of_notMem hws, hc]⟩
        rw [Finset.coe_insert]
        refine hs.insert fun b hb _ => Or.inr ?_
        exact (hu b hb).trans huw
    obtain ⟨s, hs, hc⟩ := ext (n+1)
    have := (hn _ hs).2
    rw [Set.ncard_coe_finset] at this
    omega
  · rintro ⟨t, -, ht⟩
    refine ⟨⟨⟨t⟩, fun s => ⟨t, fun x _ => ht (Set.mem_univ x)⟩⟩, d t + 1, ?_⟩
    intro s hs
    have hinj : Set.InjOn d s := by
      intro x hx y hy hxy
      rcases hs.total hx hy with h | h
      · rcases lt_or_eq_of_le h with h' | h'
        · have := hd h'; omega
        · exact h'
      · rcases lt_or_eq_of_le h with h' | h'
        · have := hd h'; omega
        · exact h'.symm
    have hmaps : Set.MapsTo d s (Set.Iio (d t + 1)) := fun x _ => by
      have := hd.monotone (ht (Set.mem_univ x)); simp; omega
    have hfin : s.Finite := Set.Finite.of_injOn hmaps hinj (Set.finite_Iio _)
    refine ⟨hfin, ?_⟩
    have := Set.ncard_le_ncard_of_injOn d hmaps hinj (Set.finite_Iio _)
    simpa using this

end PaperAudit.C15
