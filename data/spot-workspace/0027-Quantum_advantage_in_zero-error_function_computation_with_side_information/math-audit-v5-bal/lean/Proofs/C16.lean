import Mathlib

/-!
Claim C16 — Proposition 6, §V, paper line 144; proof App. C-A l. 430-432.

Verbatim: "Proposition 6. If \(G \subseteq H\), then \(\xi(H) \leq \xi(G)\)."

Translation: ξ = `orthRank` (paper convention: non-adjacent ⇒ orthogonal); ⊆ is `≤`.
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C16

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V : Type) [Fintype V] (G H : SimpleGraph V), G ≤ H → orthRank H ≤ orthRank G

end PaperAudit.C16

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16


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

theorem proved : claim := by
  intro V _ G H h
  unfold orthRank
  exact Nat.sInf_le (sub G H h (Nat.sInf_mem (nonempty G)))

end PaperAudit.C16
