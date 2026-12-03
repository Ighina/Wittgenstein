import Mathlib

/-!
Claim C18 — Proposition 7 (second inequality), §V, paper line 146; proof App. C-B l. 438-445.

Verbatim: "Proposition 7. \(\xi(G \lor H)\leq \xi(G \boxtimes H) \leq \xi(G)\xi(H)\)."

Translation: ξ = `orthRank`.
Deviations from the paper: graphs taken finite.
-/

namespace PaperAudit.C18

/-- Strong product (Definition 3, l. 68-74): distinct pairs, each coordinate equal or adjacent. -/
def strongProd {V W : Type} (G : SimpleGraph V) (H : SimpleGraph W) : SimpleGraph (V × W) :=
  SimpleGraph.fromRel fun a b => (a.1 = b.1 ∨ G.Adj a.1 b.1) ∧ (a.2 = b.2 ∨ H.Adj a.2 b.2)

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V W : Type) [Fintype V] [Fintype W] (G : SimpleGraph V) (H : SimpleGraph W),
    orthRank (strongProd G H) ≤ orthRank G * orthRank H

end PaperAudit.C18

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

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


noncomputable def T {a b : ℕ} (x : EuclideanSpace ℂ (Fin a)) (y : EuclideanSpace ℂ (Fin b)) :
    EuclideanSpace ℂ (Fin (a * b)) :=
  WithLp.toLp 2 (fun k => x (finProdFinEquiv.symm k).1 * y (finProdFinEquiv.symm k).2)

lemma inner_T {a b : ℕ} (x x' : EuclideanSpace ℂ (Fin a)) (y y' : EuclideanSpace ℂ (Fin b)) :
    inner ℂ (T x y) (T x' y') = inner ℂ x x' * inner ℂ y y' := by
  simp only [PiLp.inner_apply, T]
  rw [← Equiv.sum_comp finProdFinEquiv]
  simp [Fintype.sum_prod_type, Finset.sum_mul_sum]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  ring

theorem proved : claim := by
  intro V W _ _ G H
  unfold orthRank
  obtain ⟨ha, φ, hφ1, hφ2⟩ := Nat.sInf_mem (nonempty G)
  obtain ⟨hb, ψ, hψ1, hψ2⟩ := Nat.sInf_mem (nonempty H)
  apply Nat.sInf_le
  refine ⟨Nat.mul_pos ha hb, fun p => T (φ p.1) (ψ p.2), ?_, ?_⟩
  · intro p
    have h1 : inner ℂ (T (φ p.1) (ψ p.2)) (T (φ p.1) (ψ p.2)) = 1 := by
      rw [inner_T, inner_self_eq_norm_sq_to_K, inner_self_eq_norm_sq_to_K, hφ1, hψ1]; simp
    rw [inner_self_eq_norm_sq_to_K] at h1
    have : ‖T (φ p.1) (ψ p.2)‖ ^ 2 = 1 := by
      first
        | exact Complex.ofReal_injective (by simpa using h1)
        | simpa using congrArg Complex.re h1
        | (norm_cast at h1)
    nlinarith [norm_nonneg (T (φ p.1) (ψ p.2))]
  · rintro ⟨u1, u2⟩ ⟨v1, v2⟩ hne hn
    rw [inner_T]
    by_cases h1 : u1 = v1 ∨ G.Adj u1 v1
    · by_cases h2 : u2 = v2 ∨ H.Adj u2 v2
      · exfalso
        apply hn
        rw [strongProd, SimpleGraph.fromRel_adj]
        exact ⟨hne, Or.inl ⟨h1, h2⟩⟩
      · push_neg at h2
        have := hψ2 _ _ h2.1 h2.2
        simp [this]
    · push_neg at h1
      have := hφ2 _ _ h1.1 h1.2
      simp [this]

end PaperAudit.C18
