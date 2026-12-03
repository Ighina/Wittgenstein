import Mathlib

/-!
Claim C27 — proof of Proposition 3.9, §3, paper lines 179–181.

Verbatim: "Now by Lemma 3.8 we can find a spanning tree T in G, and consequently a directed
acyclic subquiver T' of the Hasse quiver containing all the vertices. Using the axiom of choice
we assign to each vertex v_i of T' an f−simple module V_i in the isoclass v_i and successively
to each edge v_i → v_j a non-zero map V_i → V_j (such a map exists by the definition of the order
on f−simples). This gives a directed system of f−simples consisting of monomorphisms (we don't
have any compatibility condition to check on the maps as the underlying graph is a tree),
therefore we can use Lemma 3.6 ..."

Translation: Lemma 3.6 (l. 122) is about a direct system, whose proof factors a map from a
finite-dimensional module through some Fᵢ (l. 130) — a direct system is indexed by a directed
set. The index produced here is the spanning tree `T` of the Hasse graph of the (directed)
poset `P` of f-simples, with each edge oriented as in the Hasse quiver, i.e. upward
(`a → b` when `T.Adj a b ∧ a < b`); the index category is its path (reachability) preorder.
The claim is that this index is directed: any two vertices reach a common vertex along
upward `T`-edges.
Deviations from the paper: dimension is a strictly monotone `d : P → ℕ` (finite-dimensional
modules, l. 175); `T` ranges over all spanning trees of the Hasse graph, as the paper takes an
arbitrary one from Lemma 3.8; `P` is directed (Proposition 2.9, l. 173).
-/

namespace PaperAudit.C27

/-- Definition 2.8 (l. 53). -/
def IsDirectedPoset (P : Type) [PartialOrder P] : Prop :=
  Nonempty P ∧ ∀ s : Finset P, ∃ u : P, ∀ x ∈ s, x ≤ u

/-- An edge of the spanning tree oriented as in the Hasse quiver (upward). -/
def UpEdge {P : Type} [PartialOrder P] (T : SimpleGraph P) (a b : P) : Prop :=
  T.Adj a b ∧ a < b

def claim : Prop :=
  ∀ (P : Type) [PartialOrder P] (d : P → ℕ), StrictMono d → IsDirectedPoset P →
    ∀ T : SimpleGraph P, T ≤ SimpleGraph.hasse P → T.IsTree →
      ∀ x y : P, ∃ z : P,
        Relation.ReflTransGen (UpEdge T) x z ∧ Relation.ReflTransGen (UpEdge T) y z

end PaperAudit.C27
