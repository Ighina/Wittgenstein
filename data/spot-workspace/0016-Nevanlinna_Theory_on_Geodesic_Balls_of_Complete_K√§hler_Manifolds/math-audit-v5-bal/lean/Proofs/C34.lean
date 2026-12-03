import Mathlib

/-!
Claim C34 — §3 (lower bound of T(r,ℛ)), paper line 574.

Verbatim: "≥ −(C/‖S‖_{r,inf}) ∫_0^r t log(r/t) dt = −C r² / (4‖S‖_{r,inf})".

Translation: the equality asserts ∫_0^r t log(r/t) dt = r²/4 for r > 0 (the factor
−C/‖S‖_{r,inf} is common to both sides). The integrand is integrable on (0, r]; in Lean the
value at t = 0 is 0 · log(r/0) = 0, which does not affect the integral.
Deviations from the paper: the common factor is cancelled.
-/

namespace PaperAudit.C34

def claim : Prop :=
  ∀ r : ℝ, 0 < r → ∫ t in (0 : ℝ)..r, t * Real.log (r / t) = r ^ 2 / 4

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
theorem proved : claim := by
  intro r hr
  set F : ℝ → ℝ := fun t => t^2/2 * Real.log r - t * (t * Real.log t) / 2 + t^2/4 with hF
  have hcont : Continuous F := by
    have := Real.continuous_mul_log
    simp only [hF]
    fun_prop
  have hg : Continuous (fun t : ℝ => t * Real.log r - t * Real.log t) := by
    have := Real.continuous_mul_log
    fun_prop
  have heq : ∫ t in (0:ℝ)..r, t * Real.log (r / t) = ∫ t in (0:ℝ)..r, (t * Real.log r - t * Real.log t) := by
    apply intervalIntegral.integral_congr
    intro t ht
    rw [Set.uIcc_of_le hr.le] at ht
    simp only
    rcases ht.1.eq_or_lt with h | h
    · rw [← h]; simp
    · rw [Real.log_div hr.ne' h.ne']; ring
  rw [heq]
  have := intervalIntegral.integral_eq_sub_of_hasDerivAt_of_le (f := F)
    (f' := fun t : ℝ => t * Real.log r - t * Real.log t) hr.le hcont.continuousOn
    (by
      intro t ht
      have ht0 : t ≠ 0 := ht.1.ne'
      have h1 := Real.hasDerivAt_log ht0
      have h2 : HasDerivAt (fun t : ℝ => t^2/2 * Real.log r - t * (t * Real.log t) / 2 + t^2/4)
          (t * Real.log r - (1 * (t * Real.log t) + t * (1 * Real.log t + t * t⁻¹)) / 2 + t/2) t := by
        have a := ((hasDerivAt_pow 2 t).div_const 2).mul_const (Real.log r)
        have b := ((hasDerivAt_id t).mul ((hasDerivAt_id t).mul h1)).div_const 2
        have c := (hasDerivAt_pow 2 t).div_const 4
        convert (a.sub b).add c using 1
        · funext x; simp [Pi.mul_apply, id]
        · simp [id]; ring
      convert h2 using 1
      field_simp
      ring)
    (hg.intervalIntegrable _ _)
  rw [this]
  simp only [hF]
  simp
  ring

end PaperAudit.C34
