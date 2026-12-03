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
