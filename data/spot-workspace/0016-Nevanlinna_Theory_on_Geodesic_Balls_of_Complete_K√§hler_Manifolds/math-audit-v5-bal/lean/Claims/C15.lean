import Mathlib

/-!
Claim C15 — Notations, §3, paper lines 320, 329–339.

Verbatim: "dd^c = (√-1/2π) ∂∂̄ … Locally, we write dV = √-1 h dz ∧ dz̄,
Δ = (2/h) ∂²/∂z∂z̄ … We get dd^c log(|f0|² + |f1|²) = (1/4π) Δ log(|f0|² + |f1|²) dV."

Translation: all three objects are multiples of dz ∧ dz̄. With `b = ∂²u/∂z∂z̄` for the
function u in question, the coefficient of dd^c u is `(i/2π) b`, Δu = `(2/h) b`, and the
coefficient of dV is `i h`. The identity of 2-forms is the identity of coefficients, for
every `b` and every `h > 0`.
Deviations from the paper: none.
-/

namespace PaperAudit.C15

open Complex

def claim : Prop :=
  ∀ (h : ℝ) (b : ℂ), 0 < h →
    (I / (2 * (Real.pi : ℂ))) * b =
      (1 / (4 * (Real.pi : ℂ))) * ((2 / (h : ℂ)) * b) * (I * (h : ℂ))

end PaperAudit.C15
