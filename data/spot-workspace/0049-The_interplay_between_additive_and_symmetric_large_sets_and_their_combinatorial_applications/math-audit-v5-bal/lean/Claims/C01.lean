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
