import Mathlib

/-!
Claim C26 — proof of Proposition 3.9, §3, paper lines 173–177.

Verbatim: "By Proposition 2.9 the poset of f−simples is directed. We show that the graph G
underlying the Hasse quiver of this poset is connected. Let F₁ and F₂ be two isomorphism classes
of f−simples. Then by directedness there exists a third isoclass F₃ with F₁ ≤ F₃ and F₂ ≤ F₃.
As all the isoclasses involved correspond to finite-dimensional modules, the poset of objects
smaller than F₃ has finite height, therefore we have finite paths in the Hasse quiver
connecting F₁ and F₂ to F₃. This proves that the graph G is connected."

Translation: the poset of f-simples is a partial order `P`; finite-dimensionality is a strictly
monotone `d : P → ℕ` (dimension; notation.md). Directed: Definition 2.8. The graph underlying
the Hasse quiver is Mathlib's `SimpleGraph.hasse P` (`a ~ b ↔ a ⋖ b ∨ b ⋖ a`).
Deviations from the paper: the dimension function is the paper's "finite-dimensional modules"
(l. 175); the poset is abstracted.
-/

namespace PaperAudit.C26

/-- Definition 2.8 (l. 53). -/
def IsDirectedPoset (P : Type) [PartialOrder P] : Prop :=
  Nonempty P ∧ ∀ s : Finset P, ∃ u : P, ∀ x ∈ s, x ≤ u

def claim : Prop :=
  ∀ (P : Type) [PartialOrder P] (d : P → ℕ), StrictMono d → IsDirectedPoset P →
    (SimpleGraph.hasse P).Connected

end PaperAudit.C26
