import Mathlib

/-!
Claim C10 — degenerate step of Theorem 3.4, BFS layer of the dummy vertex, §3.2, line 222.

Verbatim: "since t is a triangle and t1 the vertex of t on the lowest layer, we have
i2 − 1, i3 − 1 ≤ i1 ≤ i2, i3. As vy is now added to layer L_{i1+1}, we observe that edges
(t2, vy) and (t3, vy) respect the BFS-layering."

Translation: layers are natural numbers; adjacent vertices of a BFS layering lie in layers
differing by at most one (l. 121), which is the hypothesis for the three triangle edges.
"Respect the BFS-layering" = the layers of the endpoints differ by at most one. We also
assert the derived inequality i2 − 1, i3 − 1 ≤ i1 and that i1 + 1 is one more than the
minimum layer of the triangle (so i1 + 1 is the BFS distance of v_y).
Deviations from the paper: the edge (t1, vy) is included in the conclusion as well.
-/

namespace PaperAudit.C10

/-- Layers `a`, `b` differ by at most one. -/
def near (a b : ℕ) : Prop := a ≤ b + 1 ∧ b ≤ a + 1

def claim : Prop :=
  ∀ i1 i2 i3 : ℕ,
    near i1 i2 → near i1 i3 → near i2 i3 →
    i1 ≤ i2 → i1 ≤ i3 →
    (i2 ≤ i1 + 1 ∧ i3 ≤ i1 + 1) ∧
    near i1 (i1 + 1) ∧ near i2 (i1 + 1) ∧ near i3 (i1 + 1) ∧
    i1 + 1 = min i1 (min i2 i3) + 1

end PaperAudit.C10

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C10.lean): DO NOT EDIT ====

namespace PaperAudit.C10

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro i1 i2 i3 h12 h13 h23 a b
  unfold near at *
  omega

end PaperAudit.C10
