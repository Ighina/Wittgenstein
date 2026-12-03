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
