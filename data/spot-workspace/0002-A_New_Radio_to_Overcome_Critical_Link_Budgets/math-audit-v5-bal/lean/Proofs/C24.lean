import Mathlib

/-!
Claim C24 — Eq. (10), §VI, paper lines 218–220.

Verbatim: "If the link budget is critical, SNR is low, that means SNR ≪ 1. In that case, the logarithm in (9) is well approximated by a linear function. We have R ≈ SNR / ln 2."

Translation: 'Well approximated for SNR ≪ 1' made precise as a second-order error bound: 0 ≤ x/ln2 − log₂(1+x) ≤ x²/(2 ln 2) for x ≥ 0.
Deviations from the paper: The quantitative error bound is our rendering of '≈'.
-/

open scoped Matrix

namespace PaperAudit.C24


def claim : Prop :=
  ∀ x : ℝ, 0 ≤ x →
    0 ≤ x / Real.log 2 - Real.logb 2 (1 + x) ∧
    x / Real.log 2 - Real.logb 2 (1 + x) ≤ x ^ 2 / (2 * Real.log 2)

end PaperAudit.C24

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C24.lean): DO NOT EDIT ====

namespace PaperAudit.C24

lemma lower (x : ℝ) (hx : 0 ≤ x) : x - x ^ 2 / 2 ≤ Real.log (1 + x) := by
  have hmono : MonotoneOn (fun t : ℝ => Real.log (1 + t) - t + t ^ 2 / 2) (Set.Ici 0) := by
    apply monotoneOn_of_deriv_nonneg (convex_Ici 0)
    · apply ContinuousOn.add
      · apply ContinuousOn.sub
        · apply ContinuousOn.log (by fun_prop)
          intro t ht; simp at ht; linarith
        · fun_prop
      · fun_prop
    · intro t ht
      simp at ht
      have : (1 + t) ≠ 0 := by linarith
      apply DifferentiableAt.differentiableWithinAt
      apply DifferentiableAt.add
      · apply DifferentiableAt.sub
        · exact (Real.differentiableAt_log this).comp t (by fun_prop)
        · fun_prop
      · fun_prop
    · intro t ht
      simp at ht
      have h1 : (1 + t) ≠ 0 := by linarith
      have : deriv (fun t : ℝ => Real.log (1 + t) - t + t ^ 2 / 2) t = 1 / (1 + t) - 1 + t := by
        have h : HasDerivAt (fun t : ℝ => Real.log (1 + t) - t + t ^ 2 / 2) (1 / (1 + t) - 1 + t) t := by
          have a := ((hasDerivAt_id t).const_add 1).log h1
          have b := (a.sub (hasDerivAt_id t)).add ((hasDerivAt_pow 2 t).div_const 2)
          refine HasDerivAt.congr_deriv b ?_
          simp <;> ring
        exact h.deriv
      rw [this]
      have h2 : 0 < 1 + t := by linarith
      have : 1 / (1 + t) - 1 + t = t ^ 2 / (1 + t) := by field_simp; ring
      rw [this]; positivity
  have := hmono (Set.mem_Ici.2 le_rfl) (Set.mem_Ici.2 hx) hx
  simp at this
  linarith

theorem proved : claim := by
  intro x hx
  have hl : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have up : Real.log (1 + x) ≤ x := by
    have := Real.log_le_sub_one_of_pos (show 0 < 1 + x by linarith); linarith
  have lo := lower x hx
  unfold Real.logb
  constructor
  · rw [← sub_div]; apply div_nonneg (by linarith) hl.le
  · have e : x ^ 2 / (2 * Real.log 2) = (x ^ 2 / 2) / Real.log 2 := by rw [div_div]
    rw [e, ← sub_div]
    exact div_le_div_of_nonneg_right (by linarith) hl.le

end PaperAudit.C24
