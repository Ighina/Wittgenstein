import Mathlib

/-!
Claim C14 — §IV.A.2, paper lines 128–134.

Verbatim: "When implementing a phase shift of +π/2 at the rightmost subcarrier, it is better not to raise the instantaneous frequency, but to lower it three times as much as for −π/2. This results in a phase shift of −3π/2 which does not change the transmitted data symbol as phases are indifferent with respect to shifts of 2π."

Translation: Phase shift = 2π·(frequency deviation)·(duration) (l. 128–130, constant-rate model). Lowering by Δ for τ gives −π/2; lowering by 3Δ for τ gives the shift 2π(−3Δ)τ.
Deviations from the paper: The deviation is modelled as constant over the transition (the paper's integral, l. 130, reduces to this for any common pulse shape by linearity).
-/

open scoped Matrix

namespace PaperAudit.C14


def claim : Prop :=
  ∀ (Δ τ : ℝ), 2 * Real.pi * (-Δ) * τ = -(Real.pi / 2) →
    2 * Real.pi * (-(3 * Δ)) * τ = -(3 * Real.pi / 2) ∧
    Complex.exp (((2 * Real.pi * (-(3 * Δ)) * τ : ℝ) : ℂ) * Complex.I) =
      Complex.exp (((Real.pi / 2 : ℝ) : ℂ) * Complex.I)

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro Δ τ h
  have h1 : 2 * Real.pi * (-(3 * Δ)) * τ = -(3 * Real.pi / 2) := by linarith
  refine ⟨h1, ?_⟩
  rw [h1, Complex.exp_eq_exp_iff_exists_int]
  refine ⟨-1, ?_⟩
  push_cast
  ring

end PaperAudit.C14
