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
