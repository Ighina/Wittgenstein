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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

theorem proved : claim := by
  intro X _ _ _ hX a k hk h
  by_contra hne
  have hc : a ^ 2 + 1 ≠ 0 := fun h0 => hne (by linarith)
  have heq : ((a ^ 2 + 1) • (id : X → X)) = fun x => -((2 * a) • k x + k (k x)) := by
    funext x
    have := congrArg (fun T : X →L[ℝ] X => T x) h
    simp only [ContinuousLinearMap.comp_apply, ContinuousLinearMap.add_apply,
      ContinuousLinearMap.smul_apply, ContinuousLinearMap.id_apply, map_add, map_smul,
      ContinuousLinearMap.neg_apply, smul_add, smul_smul] at this
    show (a ^ 2 + 1) • x = -((2 * a) • k x + k (k x))
    have h3 : (a ^ 2 + 1) • x + ((2 * a) • k x + k (k x))
        = (a * a) • x + a • k x + (a • k x + k (k x)) + x := by
      simp only [add_smul, mul_smul, two_mul, one_smul, pow_two]; abel
    rw [eq_neg_iff_add_eq_zero, h3, this]; simp
  have hcomp : IsCompactOperator (fun x => -((2 * a) • k x + k (k x))) := by
    have h1 : IsCompactOperator (fun x => (2 * a) • k x) := hk.smul _
    have h2 : IsCompactOperator (fun x => k (k x)) := hk.clm_comp k
    exact (h1.add h2).neg
  rw [← heq] at hcomp
  have hid : IsCompactOperator (id : X → X) := by
    have := hcomp.smul (a ^ 2 + 1)⁻¹
    convert this using 1
    funext x
    simp [smul_smul, hc]
  exact hX (isCompactOperator_id_iff_finiteDimensional.1 hid)

end PaperAudit.C08
