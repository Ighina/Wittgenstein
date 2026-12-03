import Mathlib

/-!
Claim C04 — Proposition 3 (equality), §III, paper line 94; proof App. A l. 376-381.

Verbatim: "Proposition 3. \(\alpha(G \lor H) = \alpha(G)\alpha(H) \leq \alpha(G \boxtimes H)\)."

Translation: α is Mathlib's `indepNum`; this file is the equality α(G∨H) = α(G)α(H).
Deviations from the paper: graphs taken finite (`Fintype` vertex types), as throughout the paper (l. 142).
-/

namespace PaperAudit.C04

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    (orProd G H).indepNum = G.indepNum * H.indepNum

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open Classical in
theorem proved : claim := by
  intro V W _ _ G H
  apply le_antisymm
  · obtain ⟨S, hS⟩ := (orProd G H).exists_isNIndepSet_indepNum
    have h1 : (S.image Prod.fst).card ≤ G.indepNum := by
      apply SimpleGraph.IsIndepSet.card_le_indepNum
      intro a ha a' ha' hne hadj
      simp only [Finset.coe_image, Set.mem_image, Finset.mem_coe] at ha ha'
      obtain ⟨⟨a0, b0⟩, hx, rfl⟩ := ha
      obtain ⟨⟨a1, b1⟩, hx', rfl⟩ := ha'
      have hne' : (a0, b0) ≠ (a1, b1) := fun h => hne (by simpa using congrArg Prod.fst h)
      exact hS.isIndepSet hx hx' hne' (by simp [orProd, SimpleGraph.fromRel_adj, hadj, hne'])
    have h2 : (S.image Prod.snd).card ≤ H.indepNum := by
      apply SimpleGraph.IsIndepSet.card_le_indepNum
      intro a ha a' ha' hne hadj
      simp only [Finset.coe_image, Set.mem_image, Finset.mem_coe] at ha ha'
      obtain ⟨⟨a0, b0⟩, hx, rfl⟩ := ha
      obtain ⟨⟨a1, b1⟩, hx', rfl⟩ := ha'
      have hne' : (a0, b0) ≠ (a1, b1) := fun h => hne (by simpa using congrArg Prod.snd h)
      exact hS.isIndepSet hx hx' hne' (by simp [orProd, SimpleGraph.fromRel_adj, hadj, hne'])
    calc (orProd G H).indepNum = S.card := hS.card_eq.symm
      _ ≤ ((S.image Prod.fst) ×ˢ (S.image Prod.snd)).card := by
        apply Finset.card_le_card
        intro x hx
        simp only [Finset.mem_product, Finset.mem_image]
        exact ⟨⟨x, hx, rfl⟩, ⟨x, hx, rfl⟩⟩
      _ = _ := Finset.card_product _ _
      _ ≤ _ := Nat.mul_le_mul h1 h2
  · obtain ⟨s, hs⟩ := G.exists_isNIndepSet_indepNum
    obtain ⟨t, ht⟩ := H.exists_isNIndepSet_indepNum
    have : (s ×ˢ t).card ≤ (orProd G H).indepNum := by
      apply SimpleGraph.IsIndepSet.card_le_indepNum
      rintro ⟨a, b⟩ hx ⟨a', b'⟩ hy hne hadj
      simp only [Finset.coe_product, Set.mem_prod, Finset.mem_coe] at hx hy
      simp only [orProd, SimpleGraph.fromRel_adj] at hadj
      rcases hadj with ⟨_, (h | h) | (h | h)⟩
      all_goals first
        | exact hs.isIndepSet hx.1 hy.1 (by rintro rfl; exact G.loopless.irrefl _ h) h
        | exact ht.isIndepSet hx.2 hy.2 (by rintro rfl; exact H.loopless.irrefl _ h) h
        | exact hs.isIndepSet hx.1 hy.1 (by rintro rfl; exact G.loopless.irrefl _ h) h.symm
        | exact ht.isIndepSet hx.2 hy.2 (by rintro rfl; exact H.loopless.irrefl _ h) h.symm
    rw [Finset.card_product, hs.card_eq, ht.card_eq] at this
    exact this

end PaperAudit.C04
