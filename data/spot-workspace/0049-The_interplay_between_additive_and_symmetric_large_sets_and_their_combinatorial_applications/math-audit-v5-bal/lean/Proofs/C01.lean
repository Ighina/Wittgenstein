import Mathlib

/-!
Claim C01 — Def 2.4, l. 90-92.

Verbatim: "e_j(X_1, …, X_n) = \sum_{1 \leq i_1 \leq \cdots \leq i_j \leq n} X_{i_1} \cdots X_{i_j} = \sum_{\emptyset \ne G \subseteq \{1, \ldots, n\}} \prod_{s \in G} X_s"

Translation: The claim is the equality of the two displayed sums (the first is the paper's definition of e_j). Index tuples `i : Fin j → Fin n` weakly increasing; variables evaluated at integers. Deviations: none.
-/

namespace PaperAudit.C01


def claim : Prop :=
  ∀ (n j : ℕ), 1 ≤ j → j ≤ n → ∀ X : Fin n → ℤ,
    (∑ i ∈ (Finset.univ.filter (fun i : Fin j → Fin n => ∀ a b : Fin j, a ≤ b → i a ≤ i b)),
        ∏ m : Fin j, X (i m)) =
      ∑ G ∈ (Finset.univ : Finset (Fin n)).powerset.filter (fun G => G.Nonempty), ∏ s ∈ G, X s

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have := h 2 1 le_rfl (by norm_num) (fun _ => 1)
  revert this
  decide +kernel

end PaperAudit.C01
