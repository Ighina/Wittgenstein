import Mathlib

/-!
Claim C20 — equation (8), §3, paper lines 409–410.

Verbatim: "By this with the above, we see that the characteristic of ℛ can be expressed in
terms of Gauss curvature that (8) T^S(r,ℛ) = (1/2)∫_{D(r)} g_r(o,x)K(x)dV(x)
− (1/2)∫_{D(r0)} g_{r0}(o,x)K(x)dV(x)."

Translation: T(r,ℛ) = ∫_{r0}^r dt/t ∫_{D(t)} ℛ (l. 404) = ∫_{D(r)} log(r/|x̂|) ℛ − (r0 term),
by the Fubini step of C14. With ℛ = (K/2) α (C19), α = (i/π) h dz∧dz̄ (l. 402) and
dV = i h dz∧dz̄ (l. 332), (8) holds iff pointwise, for s = |x̂| > 0, the dz∧dz̄
coefficients agree: `log(r/s)·((K/2)·(i/π)h) = (1/2)·((1/π)log(r/s))·K·(i h)`.
Deviations from the paper: pointwise integrand identity only.
-/

namespace PaperAudit.C20

open Complex

def claim : Prop :=
  ∀ (h K r s : ℝ), 0 < h → 0 < r → 0 < s →
    (Real.log (r / s) : ℂ) * (((K : ℂ) / 2) * ((I / (Real.pi : ℂ)) * (h : ℂ))) =
      (1 / 2) * (((1 / Real.pi) * Real.log (r / s) : ℝ) : ℂ) * (K : ℂ) * (I * (h : ℂ))

end PaperAudit.C20
