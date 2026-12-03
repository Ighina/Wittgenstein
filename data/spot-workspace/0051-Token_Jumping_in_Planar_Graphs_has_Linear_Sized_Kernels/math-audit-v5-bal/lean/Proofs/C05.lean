import Mathlib

/-!
Claim C05 — proof of Claim 1, paper line 23.

Verbatim: "Since \( G[C_1] \) is planar, it is 4-colorable. By Pigeonhole, \( C_1 \) contains an
independent set \( I_m \) (for middle) of size \( 4k / 4 = k \)."

Translation: `S` plays C_1, `c` is a proper 4-colouring of G[S] (proper on every edge with both
ends in S), |S| ≥ 4k. Conclusion: an independent set I ⊆ S with |I| = k.
Deviations from the paper: 4-colourability of the planar graph G[C_1] (Four Colour Theorem) is
taken as the hypothesis on `c`; planarity itself is not formalised (Mathlib has no planar graphs).
-/

namespace PaperAudit.C05

def claim : Prop :=
  ∀ {V : Type} [DecidableEq V] (G : SimpleGraph V) (S : Finset V) (c : V → Fin 4) (k : ℕ),
    (∀ u ∈ S, ∀ v ∈ S, G.Adj u v → c u ≠ c v) →
    4 * k ≤ S.card →
    ∃ I : Finset V, I ⊆ S ∧ G.IsIndepSet (I : Set V) ∧ I.card = k

end PaperAudit.C05

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ G S c k hc hk
  rcases Nat.eq_zero_or_pos k with rfl | hpos
  · exact ⟨∅, by simp, by simp, by simp⟩
  obtain ⟨y, -, hy⟩ := Finset.exists_lt_card_fiber_of_mul_lt_card_of_maps_to
    (s := S) (t := (Finset.univ : Finset (Fin 4))) (f := c) (n := k - 1)
    (fun a _ => Finset.mem_univ _) (by simp; omega)
  obtain ⟨I, hI, hIc⟩ := Finset.exists_subset_card_eq (s := S.filter fun x => c x = y) (n := k) (by omega)
  refine ⟨I, fun x hx => (Finset.mem_filter.1 (hI hx)).1, ?_, hIc⟩
  intro a ha b hb hab hadj
  have ha' := Finset.mem_filter.1 (hI ha)
  have hb' := Finset.mem_filter.1 (hI hb)
  exact hc a ha'.1 b hb'.1 hadj (ha'.2.trans hb'.2.symm)

end PaperAudit.C05
