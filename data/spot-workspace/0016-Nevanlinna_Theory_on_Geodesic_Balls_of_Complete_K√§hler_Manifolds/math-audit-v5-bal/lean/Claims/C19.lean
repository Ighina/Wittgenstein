import Mathlib

/-!
Claim C19 — Notations, §3, paper lines 399–408.

Verbatim: "ℛ = Ric(α) = −dd^c log h, where α = (√-1/π) h dz ∧ dz̄ is the Kähler form of S …
K = −(1/2)Δ log h = −(1/h) ∂² log h/∂z∂z̄, then we obtain 2ℛ = Kα."

Translation: with `b = ∂² log h/∂z∂z̄` (real), dd^c = (√-1/2π)∂∂̄ (l. 320) gives
ℛ = −(i/2π) b dz∧dz̄; K = −(1/h) b; α = (i/π) h dz∧dz̄. The claim is the coefficient
identity `2·(−(i/2π) b) = K · ((i/π) h)` for all real `b` and `h > 0`. (The paper's two
expressions of K agree since Δ = (2/h)∂∂̄, l. 332; the second is used.)
Deviations from the paper: none.
-/

namespace PaperAudit.C19

open Complex

def claim : Prop :=
  ∀ (h b : ℝ), 0 < h →
    2 * (-(I / (2 * (Real.pi : ℂ))) * (b : ℂ)) =
      ((-(1 / h) * b : ℝ) : ℂ) * ((I / (Real.pi : ℂ)) * (h : ℂ))

end PaperAudit.C19
