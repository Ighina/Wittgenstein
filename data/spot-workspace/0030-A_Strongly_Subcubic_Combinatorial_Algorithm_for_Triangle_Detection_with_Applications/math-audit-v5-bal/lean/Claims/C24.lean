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
