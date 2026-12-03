import Mathlib

/-!
Claim C01 — phase-gate perturbation bound, Method, paper line 23.

Verbatim: "Observe that ||P(α) − P(α + Δα)|| = [ (1 − cos Δα)^2 + sin^2 Δα ]^{1/2} ≤ |Δα|."

Translation: P(α) = diag(1, e^{iα}) (Eq. (2)), so P(α) − P(α+Δα) = diag(0, e^{iα} − e^{i(α+Δα)}).
The operator norm of a diagonal matrix diag(0, z) is |z|; the claim is rendered on that entry:
‖e^{iα} − e^{i(α+Δα)}‖ = sqrt((1 − cos Δα)^2 + sin^2 Δα) and that quantity is ≤ |Δα|.
Deviations from the paper: the operator norm is replaced by the modulus of the only nonzero
diagonal entry (standard fact, not restated in Lean).
-/

namespace PaperAudit.C01

open Complex

def claim : Prop :=
  ∀ α Δ : ℝ,
    ‖Complex.exp ((α : ℂ) * I) - Complex.exp (((α + Δ : ℝ) : ℂ) * I)‖
        = Real.sqrt ((1 - Real.cos Δ) ^ 2 + Real.sin Δ ^ 2) ∧
      Real.sqrt ((1 - Real.cos Δ) ^ 2 + Real.sin Δ ^ 2) ≤ |Δ|

end PaperAudit.C01
