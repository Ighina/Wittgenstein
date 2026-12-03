import Mathlib

/-!
Claim C08 — Proposition E.2 (2), Appendix E, paper lines 470–473.

Verbatim: "Proposition E.2. Let α ≥ 2, γ ∈ (0, 0.5], and λ > 0, then ...
2. log(α/γ) = O(log(α) log(1/γ))."

Translation: `O(·)`: there is a constant `C` such that for all α ≥ 2 and γ ∈ (0, 1/2],
log(α/γ) ≤ C · log α · log(1/γ). `log` is `Real.log`. λ does not occur in item 2.
Deviations from the paper: none.
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∃ C : ℝ, ∀ α γ : ℝ, 2 ≤ α → 0 < γ → γ ≤ 1 / 2 →
    Real.log (α / γ) ≤ C * Real.log α * Real.log (1 / γ)

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
theorem proved : claim := by
  have hc := Real.log_pos (by norm_num : (1:ℝ) < 2)
  refine ⟨2 / Real.log 2, fun α γ hα hγ hγ2 => ?_⟩
  have hα0 : 0 < α := by linarith
  have h2 : Real.log (α / γ) = Real.log α + Real.log (1 / γ) := by
    rw [one_div, Real.log_inv, Real.log_div hα0.ne' hγ.ne']; ring
  have ha : Real.log 2 ≤ Real.log α := Real.log_le_log (by norm_num) hα
  have hb : Real.log 2 ≤ Real.log (1 / γ) :=
    Real.log_le_log (by norm_num) (by rw [le_div_iff₀ hγ]; linarith)
  rw [h2, div_mul_eq_mul_div, div_mul_eq_mul_div, le_div_iff₀ hc]
  nlinarith

end PaperAudit.C08
