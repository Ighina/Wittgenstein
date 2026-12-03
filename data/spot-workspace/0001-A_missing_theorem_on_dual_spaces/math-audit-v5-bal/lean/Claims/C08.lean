import Mathlib

/-!
Claim C08 — Example 1 (Ferenczi), §1, paper line 39.

Verbatim: "(For J² = (aI + k)² = −I, for k compact and a real, gives the contradiction a² = −1.)"

Translation: X a real Banach space, `k : X →L[ℝ] X` with `IsCompactOperator k`, `a : ℝ`;
from `(aI + k)² = −I` conclude `a ^ 2 = -1` (which is the contradiction).
Deviations from the paper: `¬ FiniteDimensional ℝ X` is added. The paper does not state it on
l. 39; it is implicit in the class "real Banach spaces X on which every operator is a scalar
multiple of the identity plus a compact" (l. 39), which is only of interest, and the
Argyros–Haydon space (l. 41) only lies in it, in infinite dimensions. Without it the inference is
false (in finite dimensions every operator is compact).
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∀ (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] [CompleteSpace X],
    ¬ FiniteDimensional ℝ X →
    ∀ (a : ℝ) (k : X →L[ℝ] X), IsCompactOperator k →
      (a • ContinuousLinearMap.id ℝ X + k).comp (a • ContinuousLinearMap.id ℝ X + k)
          = -ContinuousLinearMap.id ℝ X →
      a ^ 2 = -1

end PaperAudit.C08
