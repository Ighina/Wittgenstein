import Mathlib

/-!
Claim C14 — x/n ≤ 1/2 for n ≥ 4, Analysis, paper line 100.

Verbatim: "Indeed, we have x/n ≤ 1/2 for n ≥ 4."

Translation: x = ⌊m^{1/3}⌋ (l. 88) with m = |E| of a finite simple graph on n = |V|
vertices: `⌊(m : ℝ) ^ (1/3 : ℝ)⌋₊`.
Deviations from the paper: none (simple graph is the standing convention).
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
    4 ≤ Fintype.card V →
    (⌊((G.edgeFinset.card : ℕ) : ℝ) ^ ((1 : ℝ) / 3)⌋₊ : ℝ) / (Fintype.card V : ℝ) ≤ 1 / 2

end PaperAudit.C14
