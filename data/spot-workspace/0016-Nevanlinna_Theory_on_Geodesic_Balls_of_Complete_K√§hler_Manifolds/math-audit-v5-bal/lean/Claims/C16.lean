import Mathlib

/-!
Claim C16 — equation (5), §3, paper lines 341–352.

Verbatim: "Notice (see Lemma 2.11) that g_r(o,x) = (1/π) log(r/|x̂|), then T_f^S(r) can be
written in terms of Green function as (5) T_f^S(r) = (1/4)∫_{D^S(r)} g_r(o,x) Δ log(...) dV(x)
− (1/4)∫_{D^S(r0)} g_{r0}(o,x) Δ log(...) dV(x)."

Translation: substituting dd^c u = (1/4π)Δu dV (l. 338) into the expression of l. 326,
(5) holds iff at every point with s = |x̂| > 0 and every value `X` of Δu,
`log(r/s) · ((1/4π) X) = (1/4) · (g X)` with `g = (1/π) log(r/s)` (the r0 term is the same
identity with r0 in place of r).
Deviations from the paper: pointwise integrand identity only.
-/

namespace PaperAudit.C16

def claim : Prop :=
  ∀ r s X : ℝ, 0 < r → 0 < s →
    Real.log (r / s) * ((1 / (4 * Real.pi)) * X) =
      (1 / 4) * (((1 / Real.pi) * Real.log (r / s)) * X)

end PaperAudit.C16
