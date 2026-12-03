import Mathlib

/-!
Claim C41 — Corollary II set-up, §1, paper line 118.

Verbatim: "Take γ = (1−r)^{-1}, it concludes another classical consequence for 𝔻"
(Theorem I requires "γ an integrable function on (0, R^𝒮) with ∫_0^{R^𝒮} γ(r) dr = ∞",
and here R^𝒮 = 1, Example 2.10).

Translation: with the reading of "integrable on (0,R)" used throughout (C24): γ is integrable
on (0, ρ] for every ρ < 1, and ∫_0^1 γ = ∞ (as a lower Lebesgue integral of γ⁺ = γ).
Deviations from the paper: none beyond that reading.
-/

namespace PaperAudit.C41

open MeasureTheory

def claim : Prop :=
  (∀ ρ : ℝ, ρ < 1 → IntegrableOn (fun r : ℝ => (1 - r)⁻¹) (Set.Ioc 0 ρ)) ∧
  (∫⁻ r in Set.Ioo (0 : ℝ) 1, ENNReal.ofReal ((1 - r)⁻¹)) = ⊤

end PaperAudit.C41
