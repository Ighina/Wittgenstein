import Mathlib

/-!
Claim C09 — |A| ≥ deg(a) ≥ x, Analysis, paper line 76.

Verbatim: "Let A = N+({a, b, c}) (recall (1)). Then clearly |A| ≥ deg(a) ≥ x."

Translation: context (l. 74, l. 92): T = {a,b,c} is a triangle none of whose vertices has
low degree, i.e. deg > x. N⁺(U) = U ∪ N(U) (eq. (1), l. 46) is
`U ∪ U.biUnion G.neighborFinset`.
Deviations from the paper: the high-degree hypothesis (deg > x for a, b, c) is the paper's
context at this point (l. 74, l. 92), stated as binders.
-/

namespace PaperAudit.C09

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (x : ℕ) (a b c : V),
    G.Adj a b → G.Adj a c → G.Adj b c →
    x < G.degree a → x < G.degree b → x < G.degree c →
    G.degree a ≤ (({a, b, c} : Finset V) ∪ ({a, b, c} : Finset V).biUnion (fun v => G.neighborFinset v)).card ∧
      x ≤ G.degree a

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ G _ x a b c hab hac hbc ha hb hc
  refine ⟨?_, ha.le⟩
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  apply Finset.card_le_card
  intro v hv
  apply Finset.mem_union_right
  rw [Finset.mem_biUnion]
  exact ⟨a, by simp, by simpa using hv⟩

end PaperAudit.C09
