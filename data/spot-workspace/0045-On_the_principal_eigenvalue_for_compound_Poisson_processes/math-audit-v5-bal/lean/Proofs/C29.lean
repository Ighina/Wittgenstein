import Mathlib

/-!
Claim C29 — proof of Proposition 4.7, radius condition, §4.3, paper line 476.

Verbatim: "The condition \( |A| \geq 2^d |D| \) is equivalent to \( \gamma \geq \alpha + \beta \) in Theorem 3.1"

Translation: α = β = ρ_D, γ = ρ_A, |D| = ω ρ_D^d, |A| = ω ρ_A^d, ω = ω_d > 0 (l. 118).
Deviations from the paper: `1 ≤ d` (implicit); radii positive.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∀ (d : ℕ) (ω ρD ρA : ℝ), 1 ≤ d → 0 < ω → 0 < ρD → 0 < ρA →
    (2 ^ d * (ω * ρD ^ d) ≤ ω * ρA ^ d ↔ ρD + ρD ≤ ρA)

end PaperAudit.C29

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C29.lean): DO NOT EDIT ====

namespace PaperAudit.C29

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro d ω ρD ρA hd hω hD hA
  have h1 : (2:ℝ) ^ d * (ω * ρD ^ d) = ω * (2 * ρD) ^ d := by rw [mul_pow]; ring
  rw [h1, mul_le_mul_iff_right₀ hω, pow_le_pow_iff_left₀ (by positivity) hA.le (by omega)]
  constructor <;> intro h <;> linarith

end PaperAudit.C29
