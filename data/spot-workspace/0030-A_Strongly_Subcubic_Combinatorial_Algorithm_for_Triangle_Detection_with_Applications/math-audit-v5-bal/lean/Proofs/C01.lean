import Mathlib

/-!
Claim C01 — Itai–Rodeh characterisation, Introduction, paper line 11.

Verbatim: "An equivalent characterization is: G contains a triangle iff M^3 has a non-zero
entry on its main diagonal."

Translation: G is a finite simple graph (`SimpleGraph`, undirected, loopless), M is
`G.adjMatrix ℕ`; "G contains a triangle" is `¬ G.CliqueFree 3`.
Deviations from the paper: none (simplicity is the paper's standing convention, l. 50).
-/

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
    (¬ G.CliqueFree 3) ↔ ∃ i : V, ((G.adjMatrix ℕ) ^ 3) i i ≠ 0

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

theorem proved : claim := by
  intro V _ _ G _
  have key : ∀ i : V, ((G.adjMatrix ℕ) ^ 3) i i ≠ 0 ↔
      ∃ j k, G.Adj i j ∧ G.Adj j k ∧ G.Adj k i := by
    intro i
    have e : ((G.adjMatrix ℕ) ^ 3) i i = ∑ j, ∑ k,
        (G.adjMatrix ℕ i k * G.adjMatrix ℕ k j) * G.adjMatrix ℕ j i := by
      simp [pow_succ, Matrix.mul_apply, Finset.sum_mul]
    rw [e, Ne, Finset.sum_eq_zero_iff]
    simp only [Finset.mem_univ, true_implies, Finset.sum_eq_zero_iff]
    simp only [SimpleGraph.adjMatrix_apply]
    constructor
    · intro h
      by_contra hc
      apply h
      intro j k
      by_cases h1 : G.Adj i k <;> by_cases h2 : G.Adj k j <;> by_cases h3 : G.Adj j i <;>
        simp [h1, h2, h3]
      exact hc ⟨k, j, h1, h2, h3⟩
    · rintro ⟨k, j, h1, h2, h3⟩ h
      have := h j k
      simp [h1, h2, h3] at this
  simp only [key]
  unfold SimpleGraph.CliqueFree
  push Not
  simp only [SimpleGraph.is3Clique_iff]
  constructor
  · rintro ⟨s, a, b, c, hab, hac, hbc, -⟩
    exact ⟨a, b, c, hab, hbc, hac.symm⟩
  · rintro ⟨i, j, k, h1, h2, h3⟩
    exact ⟨_, i, j, k, h1, h3.symm, h2, rfl⟩

end PaperAudit.C01
