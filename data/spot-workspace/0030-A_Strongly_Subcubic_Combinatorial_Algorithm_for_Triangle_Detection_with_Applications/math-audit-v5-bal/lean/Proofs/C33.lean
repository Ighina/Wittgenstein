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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C33.lean): DO NOT EDIT ====

namespace PaperAudit.C33

theorem sub_nclique {V : Type} {G : SimpleGraph V} {n m : ℕ} {S T : Finset V}
    (h : G.IsNClique n S) (hT : T ⊆ S) (hc : T.card = m) : G.IsNClique m T :=
  ⟨h.isClique.subset (by exact_mod_cast hT), hc⟩

theorem adj_of {V : Type} [DecidableEq V] {G : SimpleGraph V} {ℓ : ℕ} (hl : 1 ≤ ℓ)
    {S P Q : Finset V} (hS : G.IsNClique (3 * ℓ) S) (hP : P ⊆ S) (hQ : Q ⊆ S)
    (cP : P.card = ℓ) (cQ : Q.card = ℓ) (d : Disjoint P Q) :
    (aux G ℓ).Adj ⟨P, sub_nclique hS hP cP⟩ ⟨Q, sub_nclique hS hQ cQ⟩ := by
  rw [aux, SimpleGraph.fromRel_adj]
  refine ⟨?_, Or.inl ?_⟩
  · intro h
    have : P = Q := congrArg Subtype.val h
    subst this
    rw [disjoint_self, Finset.bot_eq_empty] at d
    subst d
    simp at cP; omega
  · refine sub_nclique hS (Finset.union_subset hP hQ) ?_
    rw [Finset.card_union_of_disjoint d]; omega

theorem adj_back {V : Type} [DecidableEq V] {G : SimpleGraph V} {ℓ : ℕ}
    {x y : {C : Finset V // G.IsNClique ℓ C}} (h : (aux G ℓ).Adj x y) :
    G.IsNClique (2 * ℓ) (x.1 ∪ y.1) := by
  rw [aux, SimpleGraph.fromRel_adj] at h
  rcases h with ⟨_, h | h⟩
  · exact h
  · rwa [Finset.union_comm] at h

theorem disj_of {V : Type} [DecidableEq V] {G : SimpleGraph V} {ℓ : ℕ}
    {x y : {C : Finset V // G.IsNClique ℓ C}} (h : (aux G ℓ).Adj x y) :
    Disjoint x.1 y.1 := by
  have h1 := (adj_back h).card_eq
  have := Finset.card_union_eq_card_add_card.mp (by rw [h1, x.2.card_eq, y.2.card_eq]; ring)
  exact this

theorem proved : claim := by
  intro V _ G ℓ hl
  constructor
  · rintro ⟨S, hS⟩
    have hc := hS.card_eq
    obtain ⟨A, hAS, hA⟩ := Finset.exists_subset_card_eq (s := S) (n := ℓ) (by omega)
    obtain ⟨B, hBS, hB⟩ := Finset.exists_subset_card_eq (s := S \ A) (n := ℓ)
      (by rw [Finset.card_sdiff_of_subset hAS]; omega)
    have hD : ((S \ A) \ B).card = ℓ := by
      rw [Finset.card_sdiff_of_subset hBS, Finset.card_sdiff_of_subset hAS]; omega
    have hB' : B ⊆ S := hBS.trans Finset.sdiff_subset
    have hD' : (S \ A) \ B ⊆ S := Finset.sdiff_subset.trans Finset.sdiff_subset
    have dAB : Disjoint A B := (Finset.disjoint_sdiff).mono_right hBS
    have dAD : Disjoint A ((S \ A) \ B) :=
      (Finset.disjoint_sdiff).mono_right Finset.sdiff_subset
    have dBD : Disjoint B ((S \ A) \ B) := Finset.disjoint_sdiff
    unfold SimpleGraph.CliqueFree
    push Not
    refine ⟨{⟨A, sub_nclique hS hAS hA⟩, ⟨B, sub_nclique hS hB' hB⟩,
      ⟨(S \ A) \ B, sub_nclique hS hD' hD⟩}, ?_⟩
    rw [SimpleGraph.is3Clique_triple_iff]
    exact ⟨adj_of hl hS hAS hB' hA hB dAB, adj_of hl hS hAS hD' hA hD dAD,
      adj_of hl hS hB' hD' hB hD dBD⟩
  · intro h
    unfold SimpleGraph.CliqueFree at h
    push Not at h
    obtain ⟨s, hs⟩ := h
    rw [SimpleGraph.is3Clique_iff] at hs
    obtain ⟨a, b, c, hab, hac, hbc, -⟩ := hs
    have kab := adj_back hab
    have kac := adj_back hac
    have kbc := adj_back hbc
    have dab := disj_of hab
    have dac := disj_of hac
    have dbc := disj_of hbc
    refine ⟨a.1 ∪ b.1 ∪ c.1, ?_, ?_⟩
    · intro x hx y hy hxy
      simp only [Finset.coe_union, Set.mem_union, Finset.mem_coe] at hx hy
      have hcl : ∀ P : Finset V, G.IsClique (P : Set V) → x ∈ P → y ∈ P → G.Adj x y :=
        fun P hP hxP hyP => hP hxP hyP hxy
      rcases hx with (hx | hx) | hx <;> rcases hy with (hy | hy) | hy
      · exact hcl _ a.2.isClique hx hy
      · exact hcl _ kab.isClique (Finset.mem_union_left _ hx) (Finset.mem_union_right _ hy)
      · exact hcl _ kac.isClique (Finset.mem_union_left _ hx) (Finset.mem_union_right _ hy)
      · exact hcl _ kab.isClique (Finset.mem_union_right _ hx) (Finset.mem_union_left _ hy)
      · exact hcl _ b.2.isClique hx hy
      · exact hcl _ kbc.isClique (Finset.mem_union_left _ hx) (Finset.mem_union_right _ hy)
      · exact hcl _ kac.isClique (Finset.mem_union_right _ hx) (Finset.mem_union_left _ hy)
      · exact hcl _ kbc.isClique (Finset.mem_union_right _ hx) (Finset.mem_union_left _ hy)
      · exact hcl _ c.2.isClique hx hy
    · rw [Finset.card_union_of_disjoint, Finset.card_union_of_disjoint dab, a.2.card_eq,
        b.2.card_eq, c.2.card_eq]
      · ring
      · exact Finset.disjoint_union_left.mpr ⟨dac, dbc⟩


end PaperAudit.C33
