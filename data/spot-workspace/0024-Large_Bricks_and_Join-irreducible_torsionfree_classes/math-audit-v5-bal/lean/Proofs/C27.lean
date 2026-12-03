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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...

def R : Bool × Bool → Bool × Bool → Prop := fun a b =>
  (a = (false,false) ∧ b = (true,false)) ∨ (a = (true,false) ∧ b = (true,true)) ∨
  (a = (false,false) ∧ b = (false,true))

instance : DecidableRel R := fun a b => by unfold R; infer_instance

def TT : SimpleGraph (Bool × Bool) := SimpleGraph.fromRel R

instance : DecidableRel TT.Adj := fun a b => by
  unfold TT; rw [SimpleGraph.fromRel_adj]; infer_instance

instance instDLT : DecidableLT (Bool × Bool) := fun a b =>
  decidable_of_iff (a ≤ b ∧ ¬ b ≤ a) lt_iff_le_not_ge.symm

theorem R_covBy : ∀ a b : Bool × Bool, R a b → a ⋖ b := by
  unfold CovBy R
  decide

theorem TT_le : TT ≤ SimpleGraph.hasse (Bool × Bool) := by
  intro a b h
  rw [SimpleGraph.hasse_adj]
  have h' : R a b ∨ R b a := by
    unfold TT at h
    rw [SimpleGraph.fromRel_adj] at h
    exact h.2
  rcases h' with h' | h'
  · exact Or.inl (R_covBy _ _ h')
  · exact Or.inr (R_covBy _ _ h')

theorem TT_card : Nat.card TT.edgeSet = 3 := by
  rw [Nat.card_eq_fintype_card, ← Set.toFinset_card]
  change TT.edgeFinset.card = 3
  decide +kernel

theorem TT_tree : TT.IsTree := by
  rw [SimpleGraph.isTree_iff_connected_and_card, TT_card]
  constructor
  · decide +revert
  · simp

theorem only_self (x : Bool × Bool) (hx : x = (false,true) ∨ x = (true,true)) (z : Bool × Bool)
    (h : Relation.ReflTransGen (UpEdge TT) x z) : z = x := by
  rcases h.cases_head with h | ⟨b, hb, h2⟩
  · exact h.symm
  · exfalso
    clear h2 h
    obtain ⟨hb1, hb2⟩ := hb
    revert hb1 hb2 hx
    revert x b
    decide

theorem sm : StrictMono (fun p : Bool × Bool => p.1.toNat + p.2.toNat) := by
  intro a b
  revert a b
  decide

theorem refuted : ¬ claim := by
  intro h
  obtain ⟨z, h1, h2⟩ := h (Bool × Bool) (fun p => p.1.toNat + p.2.toNat) sm
    ⟨⟨(false,false)⟩, fun s => ⟨(true,true), fun x _ => le_top⟩⟩ TT TT_le TT_tree
    (false,true) (true,true)
  have a := only_self _ (Or.inl rfl) z h1
  have b := only_self _ (Or.inr rfl) z h2
  rw [b] at a
  simp at a

end PaperAudit.C27
