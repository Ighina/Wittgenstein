import Mathlib

/-!
Claim C17 — Proposition 7 (first inequality), §V, paper line 146; proof App. C-B l. 436.

Verbatim: "Proposition 7. \(\xi(G \lor H)\leq \xi(G \boxtimes H) \leq \xi(G)\xi(H)\)."

Translation: ξ = `orthRank`.
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C17

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

/-- OR product (l. 78-84): distinct pairs adjacent in some coordinate. -/
def orProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => G.Adj a.1 b.1 ∨ H.Adj a.2 b.2

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    orthRank (orProd G H) ≤ orthRank (strongProd G H)

end PaperAudit.C17

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C17.lean): DO NOT EDIT ====

namespace PaperAudit.C17

lemma sub {V : Type} (G H : SimpleGraph V) (h : G ≤ H) :
    {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0} ⊆
    {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ H.Adj u v → inner ℂ (φ u) (φ v) = 0} := by
  rintro d ⟨hd, φ, h1, h2⟩
  exact ⟨hd, φ, h1, fun u v huv hn => h2 u v huv fun hg => hn (h hg)⟩

lemma nonempty {V : Type} [Fintype V] (G : SimpleGraph V) :
    {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}.Nonempty := by
  let e : V ≃ Fin (Fintype.card V) := Fintype.equivFin V
  refine ⟨Fintype.card V + 1, by omega, fun v => EuclideanSpace.single (Fin.castSucc (e v)) 1,
    ?_, ?_⟩
  · intro v; simp
  · intro u v huv _
    have : Fin.castSucc (e u) ≠ Fin.castSucc (e v) := by
      intro h
      exact huv (e.injective (Fin.castSucc_injective _ h))
    rw [EuclideanSpace.inner_single_left]
    first
      | simp [Pi.single_apply, this]
      | simp [Pi.single_apply, this.symm]
      | simp [EuclideanSpace.single_eq_zero_iff, this]


lemma strong_le {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) :
    strongProd G H ≤ orProd G H := by
  intro a b hab
  simp only [strongProd, orProd, SimpleGraph.fromRel_adj] at hab ⊢
  refine ⟨hab.1, ?_⟩
  rcases hab.2 with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · by_contra hc
    push_neg at hc
    apply hab.1
    have e1 : a.1 = b.1 := h1.resolve_right hc.1.1
    have e2 : a.2 = b.2 := h2.resolve_right hc.1.2
    exact Prod.ext e1 e2
  · by_contra hc
    push_neg at hc
    apply hab.1
    have e1 : b.1 = a.1 := h1.resolve_right hc.2.1
    have e2 : b.2 = a.2 := h2.resolve_right hc.2.2
    exact (Prod.ext e1 e2).symm

theorem proved : claim := by
  intro V W _ _ G H
  unfold orthRank
  exact Nat.sInf_le (sub _ _ (strong_le G H) (Nat.sInf_mem (nonempty (strongProd G H))))

end PaperAudit.C17
