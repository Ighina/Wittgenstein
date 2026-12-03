import Mathlib

/-!
Claim C05 — Proposition 3 (inequality), §III, paper line 94; proof App. A l. 383.

Verbatim: "Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\)."

Translation: α is `indepNum`; this file is α(G)α(H) ≤ α(G⊠H).
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C05

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    G.indepNum * H.indepNum ≤ (strongProd G H).indepNum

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
  intro V W _ _ G H
  classical
  obtain ⟨s, hs⟩ := G.exists_isNIndepSet_indepNum
  obtain ⟨t, ht⟩ := H.exists_isNIndepSet_indepNum
  have hind : (strongProd G H).IsIndepSet ((s ×ˢ t : Finset (V × W)) : Set (V × W)) := by
    have key : ∀ a b : V × W, a ∈ s ×ˢ t → b ∈ s ×ˢ t → a ≠ b →
        ¬ ((a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)) := by
      intro a b ha hb hab h
      rw [Finset.mem_product] at ha hb
      rcases h with ⟨h1 | h1, h2 | h2⟩
      · exact hab (Prod.ext h1 h2)
      · exact ht.isIndepSet ha.2 hb.2 h2.ne h2
      · exact hs.isIndepSet ha.1 hb.1 h1.ne h1
      · exact hs.isIndepSet ha.1 hb.1 h1.ne h1
    intro a ha b hb hab hadj
    simp only [Finset.mem_coe] at ha hb
    simp only [strongProd, SimpleGraph.fromRel_adj] at hadj
    obtain ⟨-, h | h⟩ := hadj
    · exact key a b ha hb hab h
    · exact key b a hb ha hab.symm h
  have := hind.card_le_indepNum
  rw [Finset.card_product, hs.card_eq, ht.card_eq] at this
  exact this

end PaperAudit.C05
