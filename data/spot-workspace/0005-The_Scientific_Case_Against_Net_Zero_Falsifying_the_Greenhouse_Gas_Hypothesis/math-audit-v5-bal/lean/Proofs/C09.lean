import Mathlib

/-!
Claim C09 — "upper limit ~0.81°C", paper line 146 (justified by Eqs. (3)–(4), lines 114–144).

Verbatim: "show that there is an upper limit to the temperature change which can occur by adding
‘greenhouse gases’ to the atmosphere if the main source of incoming radiation (the Sun) does not
change over time. The upper limit is ~0.81°C."

Translation: the paper's own evaluation of Eqs. (3)–(4) (which reproduces its Figure 1 numbers)
uses the base-10 logarithm `Real.logb 10`; the larger sensitivity λ = 0.5 gives the 0.81 value
from the starting concentration C₀ = 400 ppmv. "~0.81" is given slack: bound 0.82.
The claim: adding CO₂ to any concentration C ≥ 400 ppmv changes temperature by at most 0.82°C.
Deviations from the paper: base-10 log (charitable reading matching the paper's numbers);
starting point 400 ppmv (the paper's Figure 1 baseline, l. 124); slack 0.81 → 0.82.
-/

namespace PaperAudit.C09

/-- Temperature change from 400 ppmv to `C` ppmv with λ = 0.5, base-10 log as evaluated in the paper. -/
noncomputable def dT (C : ℝ) : ℝ := 0.5 * (5.35 * Real.logb 10 (C / 400))

def claim : Prop :=
  ∀ C : ℝ, 400 ≤ C → dT C ≤ 0.82

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  -- witness C = 4000 ppmv (ten times the 400 ppmv baseline): ΔT = 0.5 · 5.35 · 1 = 2.675 > 0.82
  unfold claim dT
  intro h
  have := h 4000 (by norm_num)
  have e : (4000 : ℝ) / 400 = 10 := by norm_num
  rw [e, Real.logb_self_eq_one (by norm_num)] at this
  norm_num at this

end PaperAudit.C09
