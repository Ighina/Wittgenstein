import Mathlib

/-!
Claim C09 — partial-fraction identity, §2, paper lines 190–200.

Verbatim: "Q(X) = 1/((X−a_1)⋯(X−a_q)) = ∑_{j=1}^q A_j/(X−a_j), where
A_j = 1/((a_j−a_1)⋯(a_j−a_{j−1})·(a_j−a_{j+1})⋯(a_j−a_q))."

Translation: indices `Fin q`; A_j = 1 / ∏_{i ≠ j} (a_j − a_i); the identity at every point X of
an arbitrary field distinct from all a_i (the paper's a_j lie in a number field κ).
Version 2 (after statement audit): q ≥ 1 added — at q = 0 both sides are junk (empty product
vs empty sum); the paper's Q has at least one factor, and Theorem 2.1 uses q ≥ 2 (l. 213).
Deviations from the paper: 1 ≤ q (implicit); X ≠ a_i for all i (implicit: Q has poles there; Lean's x/0 = 0
would otherwise change the meaning). Distinctness of the a_j is stated at l. 204.
-/

namespace PaperAudit.C09

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (q : ℕ), 1 ≤ q → ∀ (a : Fin q → K), Function.Injective a →
    ∀ X : K, (∀ i, X ≠ a i) →
      1 / ∏ i, (X - a i) = ∑ j, A a j / (X - a j)

end PaperAudit.C09
