import Mathlib

/-!
Claim C01 — Example (1), §II, paper lines 32-38.

Verbatim: "X and Y take values in {0,...,4} ... p_{XY}(x,y) = 1/10 if y = x or y = (x+1) mod 5, 0 otherwise. Suppose that Bob wishes to determine whether X = Y or X ≠ Y. ... It can be observed that this f-confusion graph is a pentagon (see Fig. 1)."

Translation: X = Y = Fin 5 (addition mod 5); f x y = decide (x = y); the pentagon is Mathlib's `cycleGraph 5` (i ~ j iff they differ by ±1 mod 5).
Deviations from the paper: none
-/

namespace PaperAudit.C01

/-- f-confusion graph (Definition 1, l. 28). -/
def confusion {X Y Z : Type} (p : X → Y → ℝ) (f : X → Y → Z) : SimpleGraph X :=
  SimpleGraph.fromRel fun x x' => ∃ y, 0 < p x y * p x' y ∧ f x y ≠ f x' y

def claim : Prop :=
  confusion (fun (x y : Fin 5) => if y = x ∨ y = x + 1 then (1 / 10 : ℝ) else 0)
      (fun (x y : Fin 5) => decide (x = y)) = SimpleGraph.cycleGraph 5

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...

theorem proved : claim := by
  have key : ∀ x x' : Fin 5,
      (∃ y : Fin 5, 0 < (if y = x ∨ y = x + 1 then (1 / 10 : ℝ) else 0) *
          (if y = x' ∨ y = x' + 1 then (1 / 10 : ℝ) else 0) ∧ decide (x = y) ≠ decide (x' = y)) ↔
      ∃ y : Fin 5, ((y = x ∨ y = x + 1) ∧ (y = x' ∨ y = x' + 1)) ∧ decide (x = y) ≠ decide (x' = y) := by
    intro x x'
    refine exists_congr fun y => and_congr_left fun _ => ?_
    by_cases h1 : (y = x ∨ y = x + 1) <;> by_cases h2 : (y = x' ∨ y = x' + 1) <;> simp [h1, h2]
  unfold claim confusion
  ext x x'
  simp only [SimpleGraph.fromRel_adj, SimpleGraph.cycleGraph_adj, key]
  revert x x'
  decide

end PaperAudit.C01
