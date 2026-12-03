import Mathlib

/-!
Claim C24 — two-paths through low-degree vertices, TRIANGLE-DETECTION-2, paper line 146.

Verbatim: "In Phase I the algorithm generates all paths of length two in G whose intermediate
vertex is of low degree ... There are at most 2mx such paths"

Translation: the number of ordered paths u–v–w (u ≠ w) through v is deg(v)·(deg(v)−1);
summed over v with deg(v) ≤ x it is at most 2·m·x, m = |E|. (The ordered count is the larger
one, so this also covers the unordered reading.)
Deviations from the paper: none.
-/

namespace PaperAudit.C24

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj] (x : ℕ),
    ∑ v ∈ Finset.univ.filter (fun v => G.degree v ≤ x), G.degree v * (G.degree v - 1)
      ≤ 2 * G.edgeFinset.card * x

end PaperAudit.C24

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C24.lean): DO NOT EDIT ====

namespace PaperAudit.C24

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ G _ x
  have h1 : ∑ v ∈ Finset.univ.filter (fun v => G.degree v ≤ x), G.degree v * (G.degree v - 1)
      ≤ ∑ v ∈ Finset.univ.filter (fun v => G.degree v ≤ x), G.degree v * x := by
    apply Finset.sum_le_sum
    intro v hv
    have := (Finset.mem_filter.1 hv).2
    exact Nat.mul_le_mul_left _ (by omega)
  have h2 : ∑ v ∈ Finset.univ.filter (fun v => G.degree v ≤ x), G.degree v * x
      ≤ ∑ v : V, G.degree v * x :=
    Finset.sum_le_sum_of_subset (Finset.filter_subset _ _)
  have h3 : ∑ v : V, G.degree v * x = 2 * G.edgeFinset.card * x := by
    rw [← Finset.sum_mul, SimpleGraph.sum_degrees_eq_twice_card_edges]
  omega

end PaperAudit.C24
