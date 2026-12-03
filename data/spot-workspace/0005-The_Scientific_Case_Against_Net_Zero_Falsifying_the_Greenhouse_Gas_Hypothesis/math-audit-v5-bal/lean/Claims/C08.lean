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
