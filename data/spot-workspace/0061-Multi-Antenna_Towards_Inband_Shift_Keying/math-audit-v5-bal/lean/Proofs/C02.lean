import Mathlib

/-!
Claim C02 — Eq. (2), §II, paper lines 31–34.

Verbatim: "If the link budget is critical, SNR is low, that means SNR ≪ 1. In that case, the
logarithm in (1) is well approximated by a linear function. We have R ≈ SNR / ln 2"

Translation: R = log₂(1 + SNR) (eq. 1) is rendered `Real.logb 2 (1 + snr)`. "≈ for SNR ≪ 1"
is read as asymptotic equivalence as SNR → 0⁺: the ratio log₂(1+SNR) / (SNR / ln 2) tends to 1
along `𝓝[>] 0`.
Deviations from the paper: "≈" made precise as a limit of the ratio (assumptions.md I2).
-/

namespace PaperAudit.C02

def claim : Prop :=
  Filter.Tendsto (fun snr : ℝ => Real.logb 2 (1 + snr) / (snr / Real.log 2))
    (nhdsWithin 0 (Set.Ioi 0)) (nhds 1)

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  have hd : HasDerivAt (fun x : ℝ => Real.log (1 + x)) 1 0 := by
    have := ((hasDerivAt_id (0:ℝ)).const_add 1).log (by norm_num)
    simpa using this
  have hs := hd.tendsto_slope_zero
  have h2 : Filter.Tendsto (fun t : ℝ => t⁻¹ • (Real.log (1 + (0 + t)) - Real.log (1 + 0))) (nhdsWithin 0 (Set.Ioi 0)) (nhds 1) :=
    hs.mono_left (nhdsWithin_mono _ (fun x (hx : 0 < x) => ne_of_gt hx))
  refine h2.congr' ?_
  filter_upwards [self_mem_nhdsWithin] with x hx
  have hl : Real.log 2 ≠ 0 := (Real.log_pos (by norm_num)).ne'
  have hx' : x ≠ 0 := ne_of_gt hx
  simp only [Real.logb, smul_eq_mul, zero_add, add_zero, Real.log_one, sub_zero]
  field_simp

end PaperAudit.C02
