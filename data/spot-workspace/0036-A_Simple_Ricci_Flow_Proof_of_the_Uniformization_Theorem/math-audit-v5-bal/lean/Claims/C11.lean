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
