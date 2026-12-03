import Mathlib

/-!
Claim C19 — Proposition 8, §V, paper line 148.

Verbatim: "Proposition 8. \(\xi(G) \leq \chi(G)\)."

Translation: ξ = `orthRank` (Definition 4: non-adjacent vertices get orthogonal vectors), cast to ℕ∞; χ = `chromaticNumber`.
Deviations from the paper: graphs taken finite (l. 142) and with at least one vertex (for V empty the ℕ∞ chromatic number is 0 while ξ ≥ 1 by the d ≥ 1 floor of Definition 4 — an encoding artefact).
-/

namespace PaperAudit.C19

/-- Orthogonal rank ξ (Definition 4, l. 138): least d ≥ 1 admitting unit vectors in ℂ^d with
NON-adjacent distinct vertices orthogonal (the paper's convention, footnote 3). -/
noncomputable def orthRank {V : Type} (G : SimpleGraph V) : ℕ :=
  sInf {d : ℕ | 1 ≤ d ∧ ∃ φ : V → EuclideanSpace ℂ (Fin d),
    (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ G.Adj u v → inner ℂ (φ u) (φ v) = 0}

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [Nonempty V] (G : SimpleGraph V), (orthRank G : ℕ∞) ≤ G.chromaticNumber

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...

lemma no_dim1 (φ : Fin 2 → EuclideanSpace ℂ (Fin 1)) (hφ : ∀ v, ‖φ v‖ = 1)
    (h : inner ℂ (φ 0) (φ 1) = 0) : False := by
  have a := hφ 0
  have b := hφ 1
  simp [EuclideanSpace.norm_eq, Fin.sum_univ_one] at a b
  simp [PiLp.inner_apply, Fin.sum_univ_one] at h
  rcases h with h | h
  · simp [h] at b
  · simp [h] at a

theorem refuted : ¬ claim := by
  intro h
  have h2 := h (Fin 2) ⊥
  rw [SimpleGraph.chromaticNumber_bot] at h2
  have hne : {d : ℕ | 1 ≤ d ∧ ∃ φ : Fin 2 → EuclideanSpace ℂ (Fin d),
      (∀ v, ‖φ v‖ = 1) ∧ ∀ u v, u ≠ v → ¬ (⊥ : SimpleGraph (Fin 2)).Adj u v →
        inner ℂ (φ u) (φ v) = 0}.Nonempty := by
    refine ⟨2, by norm_num, fun i => EuclideanSpace.single i 1, ?_, ?_⟩
    · intro v; simp
    · intro u v huv _
      simp [EuclideanSpace.inner_single_left, huv.symm]
  have hmem : orthRank (⊥ : SimpleGraph (Fin 2)) ∈ _ := Nat.sInf_mem hne
  generalize orthRank (⊥ : SimpleGraph (Fin 2)) = d at h2 hmem
  obtain ⟨h1, φ, hφ, horth⟩ := hmem
  have hd2 : 2 ≤ d := by
    rcases Nat.lt_or_ge d 2 with hl | hl
    · obtain rfl : d = 1 := by omega
      exact (no_dim1 φ hφ (horth 0 1 (by decide) (by simp))).elim
    · exact hl
  have : ((2:ℕ) : ℕ∞) ≤ 1 := le_trans (by exact_mod_cast hd2) h2
  norm_num at this

end PaperAudit.C19
