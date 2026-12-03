import Mathlib

/-!
Claim C24 — §IV numerical example, paper line 171 (with l. 11 and l. 147).

Verbatim: "The temporal combining gain is 18.1 dB. Note that the temporal combining gain can
slightly exceed 18 dB as T = 70 > N = 64."

Context: l. 11 "Let all data be repeated T times. … Coherent superposition within the receiver
improves the SNR by a factor of T."; l. 147 "we set T = 70".

Translation: the temporal combining gain is the SNR factor T of l. 11, expressed in decibels,
10·log₁₀ T, with T = 70 (l. 147). "is 18.1 dB" is read as: 18.1 is that value rounded to one
decimal, i.e. |10·log₁₀ 70 − 18.1| ≤ 0.05.
Deviations from the paper: "18.1 dB" interpreted with rounding tolerance ±0.05 dB (the most
lenient reading of a one-decimal figure).
-/

namespace PaperAudit.C24

/-- Number of repetitions of the §IV example (l. 147). -/
def T : ℕ := 70

/-- Temporal combining gain in dB: SNR factor T (l. 11), in decibels. -/
noncomputable def gainDB : ℝ := 10 * Real.logb 10 (T : ℝ)

def claim : Prop :=
  |gainDB - 18.1| ≤ 0.05

end PaperAudit.C24

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C24.lean): DO NOT EDIT ====

namespace PaperAudit.C24

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  unfold claim gainDB T at h
  have h2 := (abs_le.mp h).2
  have hl : (363 : ℝ) * Real.log 10 < 200 * Real.log 70 := by
    have : Real.log ((10:ℝ)^363) < Real.log ((70:ℝ)^200) :=
      Real.log_lt_log (by positivity) (by exact_mod_cast (by decide +kernel : (10:ℕ)^363 < 70^200))
    rw [Real.log_pow, Real.log_pow] at this
    push_cast at this
    exact this
  have h10 : 0 < Real.log 10 := Real.log_pos (by norm_num)
  have : Real.logb 10 ((70:ℕ):ℝ) = Real.log 70 / Real.log 10 := by
    rw [Real.logb]; norm_num
  rw [this] at h2
  have h3 : 0.05 < 10 * (Real.log 70 / Real.log 10) - 18.1 := by
    rw [← sub_pos]
    have : 10 * (Real.log 70 / Real.log 10) - 18.1 - 0.05 = (10 * Real.log 70 - 18.15 * Real.log 10) / Real.log 10 := by
      field_simp; norm_num; ring
    rw [this]
    apply div_pos _ h10
    linarith
  linarith

end PaperAudit.C24
