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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C41.lean): DO NOT EDIT ====

namespace PaperAudit.C41

open MeasureTheory

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  refine ⟨?_, ?_⟩
  · intro ρ hρ
    have hc : ContinuousOn (fun r : ℝ => (1 - r)⁻¹) (Set.Icc 0 ρ) := by
      apply ContinuousOn.inv₀ (by fun_prop)
      intro x hx
      have := hx.2
      linarith
    exact (hc.integrableOn_Icc).mono_set Set.Ioc_subset_Icc_self
  · by_contra hne
    have hlt : (∫⁻ r in Set.Ioo (0 : ℝ) 1, ENNReal.ofReal ((1 - r)⁻¹)) < ⊤ := lt_top_iff_ne_top.2 hne
    have hmeas : Measurable (fun r : ℝ => (1 - r)⁻¹) := by fun_prop
    have hnn : 0 ≤ᵐ[volume.restrict (Set.Ioo (0:ℝ) 1)] (fun r : ℝ => (1 - r)⁻¹) := by
      filter_upwards [ae_restrict_mem measurableSet_Ioo] with x hx
      have : 0 < 1 - x := by linarith [hx.2]
      exact (inv_pos.2 this).le
    have hint : IntegrableOn (fun r : ℝ => (1 - r)⁻¹) (Set.Ioo (0:ℝ) 1) :=
      ⟨hmeas.aestronglyMeasurable, (hasFiniteIntegral_iff_ofReal hnn).2 hlt⟩
    have h1 : IntervalIntegrable (fun r : ℝ => (1 - r)⁻¹) volume 0 1 :=
      (intervalIntegrable_iff_integrableOn_Ioo_of_le zero_le_one).2 hint
    have h2 := h1.comp_sub_left 1
    simp only [sub_sub_cancel, sub_self, sub_zero] at h2
    have h3 := (intervalIntegrable_inv_iff).1 h2.symm
    rcases h3 with h | h
    · exact absurd h zero_ne_one
    · apply h
      simp

end PaperAudit.C41
