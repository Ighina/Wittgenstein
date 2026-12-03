import Mathlib

/-!
Claim C15 — choice of e^{−C} at t = 0, §3 proof of Theorem 3.2, lines 87–89.

Verbatim: "take e^{−C} := (κ(0) − 1)A² / (4πA − κ(0)A²), then at t = 0:
I_A² ≥ (4πA − κ(0)A²)/(4πA − A²) = 1/(1 + e^{−C})"

Translation: the asserted content is (a) the prescribed value E of e^{−C} is a legitimate value of
an exponential (E > 0) and (b) the identity (4πA − κ0A²)/(4πA − A²) = 1/(1 + E).
The inequality I_A² ≥ … is (2.4), claim C05.
Deviations from the paper: κ0 = κ(0) > 1 is implicit (non-standard metric, l. 45);
A ∈ (0, 4π/κ0) from l. 87 (the min with 4π/κ(T) is irrelevant here).
-/

namespace PaperAudit.C15

open Real

def claim : Prop :=
  ∀ (κ0 A : ℝ), 1 < κ0 → 0 < A → A < 4 * π / κ0 →
    0 < (κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2) ∧
    (4 * π * A - κ0 * A ^ 2) / (4 * π * A - A ^ 2)
      = 1 / (1 + (κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2))

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro κ0 A hκ hA hA4
  have hk : 0 < κ0 := by linarith
  have h1 : κ0 * A < 4 * Real.pi := by
    rw [lt_div_iff₀ hk] at hA4; linarith
  have hD1 : 0 < 4 * Real.pi * A - κ0 * A ^ 2 := by nlinarith
  have hD : 0 < 4 * Real.pi * A - A ^ 2 := by nlinarith
  refine ⟨by positivity, ?_⟩
  have e : 1 + (κ0 - 1) * A ^ 2 / (4 * Real.pi * A - κ0 * A ^ 2)
      = (4 * Real.pi * A - A ^ 2) / (4 * Real.pi * A - κ0 * A ^ 2) := by
    rw [eq_div_iff hD1.ne', add_mul, div_mul_cancel₀ _ hD1.ne']
    ring
  rw [e, one_div_div]

end PaperAudit.C15
