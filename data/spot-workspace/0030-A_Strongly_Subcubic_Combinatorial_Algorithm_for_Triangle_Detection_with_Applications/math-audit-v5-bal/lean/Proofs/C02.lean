import Mathlib

/-!
Claim C02 — Itai–Rodeh characterisation via M², Introduction, paper line 11.

Verbatim: "The existence of entries ij where i < j, M_ij = 1, and M^2_ij ≥ 1 indicates the
presence of triangle(s) with edge ij."

Translation: M = `G.adjMatrix ℕ`. "Triangle with edge ij" = i ~ j and some k adjacent to
both i and j. The order condition i < j only avoids listing each pair twice; the statement
is given for all i, j (the condition is symmetric). Stated as an equivalence ("indicates").
Deviations from the paper: i < j dropped (symmetric; harmless).
-/

namespace PaperAudit.C02

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] (i j : V),
    (G.adjMatrix ℕ i j = 1 ∧ 1 ≤ ((G.adjMatrix ℕ) ^ 2) i j) ↔
      ∃ k : V, G.Adj i j ∧ G.Adj i k ∧ G.Adj j k

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

theorem proved : claim := by
  intro V _ _ G _ i j
  rw [pow_two, Matrix.mul_apply]
  simp only [SimpleGraph.adjMatrix_apply]
  constructor
  · rintro ⟨h1, h2⟩
    have hadj : G.Adj i j := by
      by_contra h; simp [h] at h1
    by_contra hne
    push Not at hne
    have : ∑ k, ((if G.Adj i k then 1 else 0) * (if G.Adj k j then 1 else 0) : ℕ) = 0 := by
      apply Finset.sum_eq_zero
      intro k _
      by_cases h : G.Adj i k
      · have := hne k hadj h
        simp [h, G.adj_comm k j, this]
      · simp [h]
    omega
  · rintro ⟨k, h1, h2, h3⟩
    refine ⟨by simp [h1], ?_⟩
    calc 1 = ((if G.Adj i k then 1 else 0) * (if G.Adj k j then 1 else 0) : ℕ) := by
          simp [h2, h3.symm]
      _ ≤ _ := Finset.single_le_sum (f := fun k => ((if G.Adj i k then 1 else 0) * (if G.Adj k j then 1 else 0) : ℕ)) (fun _ _ => Nat.zero_le _) (Finset.mem_univ k)


end PaperAudit.C02
