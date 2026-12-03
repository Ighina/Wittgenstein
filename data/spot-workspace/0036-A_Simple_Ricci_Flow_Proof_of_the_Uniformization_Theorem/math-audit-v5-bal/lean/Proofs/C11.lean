import Mathlib

/-!
Claim C11 — solution of the comparison ODE, §3 proof of Proposition 3.1, lines 67–71.

Verbatim: "We solve the ODE ∂/∂t ln f = B[1 − f] … and the initial value f(0) = 1/(1 + e^{−C}).
The solution is f(t) = 1/(1 + e^{−Bt−C})."

Translation: for all real B, C, the function f(t) = 1/(1 + e^{−Bt−C}) has f(0) = 1/(1+e^{−C}) and
(d/dt) log f(t) = B (1 − f(t)) at every t.
-/

namespace PaperAudit.C11

open Real

def claim : Prop :=
  ∀ (B C : ℝ),
    (1 / (1 + Real.exp (-B * 0 - C)) = 1 / (1 + Real.exp (-C))) ∧
    ∀ t : ℝ, HasDerivAt (fun s : ℝ => Real.log (1 / (1 + Real.exp (-B * s - C))))
      (B * (1 - 1 / (1 + Real.exp (-B * t - C)))) t

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

open Real in
theorem proved : claim := by
  intro B C
  refine ⟨by simp, fun t => ?_⟩
  have hfun : (fun s : ℝ => Real.log (1 / (1 + Real.exp (-B * s - C))))
      = fun s : ℝ => -Real.log (1 + Real.exp (-B * s - C)) := by
    funext s
    rw [one_div, Real.log_inv]
  rw [hfun]
  have h1 : HasDerivAt (fun s : ℝ => -B * s - C) (-B) t := by
    simpa using ((hasDerivAt_id t).const_mul (-B)).sub_const C
  have h2 : HasDerivAt (fun s : ℝ => 1 + Real.exp (-B * s - C))
      (Real.exp (-B * t - C) * (-B)) t := by
    simpa using (h1.exp).const_add 1
  have hpos : (1 + Real.exp (-B * t - C)) ≠ 0 := by positivity
  have h3 := (h2.log hpos).neg
  convert h3 using 1
  field_simp
  ring

end PaperAudit.C11
