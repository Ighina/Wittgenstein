import Mathlib

/-!
Claim C08 — Figure 1 values, paper lines 114–124.

Verbatim: "Forcing (F) = 5.35Log(Cₜ/C₀)" (3); "Delta(t) = Lambda x Delta(F)" (4);
"between 400ppmv and 800ppmv of CO₂ the cumulative expected temperature change is 0.64°C
(Lambda = 0.4) and 0.81°C (Lambda = 0.5)".

Translation: the paper attributes (3) to the IPCC; the IPCC formula (Myhre et al. 1998) uses the
natural logarithm, rendered `Real.log`. ΔF from C₀ = 400 to Cₜ = 800 is `5.35 * Real.log (800/400)`.
The paper's values are rounded to two decimals; tolerance 0.005 each.
Deviations from the paper: the base of "Log" is not stated in the paper; natural log is chosen
because the paper says the IPCC reports this formula.
-/

namespace PaperAudit.C08

/-- Temperature change for sensitivity `lam` from 400 to 800 ppmv under Eqs. (3)–(4). -/
noncomputable def dT (lam : ℝ) : ℝ := lam * (5.35 * Real.log (800 / 400))

def claim : Prop :=
  |dT 0.4 - 0.64| ≤ 0.005 ∧ |dT 0.5 - 0.81| ≤ 0.005

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  unfold claim dT
  intro ⟨h, _⟩
  have h2 : Real.log (800 / 400) = Real.log 2 := by norm_num
  rw [h2] at h
  have := Real.log_two_gt_d9
  rw [abs_le] at h
  norm_num at h
  nlinarith [h.1, h.2]

end PaperAudit.C08
