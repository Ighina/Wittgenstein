import Mathlib

/-!
Claim C33 — k-clique ⇔ triangle in the auxiliary graph (Theorem 4 proof), paper line 186.

Verbatim: "For every ℓ-clique C in G, create a corresponding vertex v(C) in an auxiliary
graph. Two vertices v(C_1) and v(C_2) are connected by an edge in the auxiliary graph, if and
only if C_1 ∪ C_2 forms a 2ℓ–clique in G. ... Furthermore, the graph G contains a k-clique if
and only if the auxiliary graph contains a triangle." (k = 3ℓ, l. 184)

Translation: vertices of `aux G ℓ` are ℓ-cliques `{C : Finset V // G.IsNClique ℓ C}`;
adjacency is `SimpleGraph.fromRel` of "C₁ ∪ C₂ is a 2ℓ-clique" (fromRel adds C₁ ≠ C₂, as a
simple graph must). k-clique = `G.IsNClique (3 * ℓ) S`; triangle = 3-clique of `aux G ℓ`.
Deviations from the paper: `1 ≤ ℓ` (the setting is k ≥ 3, l. 37; k = 3ℓ, l. 178).
-/

namespace PaperAudit.C33

/-- The Nešetřil–Poljak auxiliary graph on ℓ-cliques of `G`. -/
def aux {V : Type} [DecidableEq V] (G : SimpleGraph V) (ℓ : ℕ) :
    SimpleGraph {C : Finset V // G.IsNClique ℓ C} :=
  SimpleGraph.fromRel (fun C₁ C₂ => G.IsNClique (2 * ℓ) (C₁.1 ∪ C₂.1))

def claim : Prop :=
  ∀ (V : Type) [DecidableEq V] (G : SimpleGraph V) (ℓ : ℕ), 1 ≤ ℓ →
    ((∃ S : Finset V, G.IsNClique (3 * ℓ) S) ↔ ¬ (aux G ℓ).CliqueFree 3)

end PaperAudit.C33
