import Mathlib

/-!
Claim C14 — Notations, §3, paper lines 323–327.

Verbatim: "By integration by part, it yields that
T_f(r) = ∫_{D(r)} log(r/|x̂|) dd^c log(|f0|²+|f1|²) − ∫_{D(r0)} log(r0/|x̂|) dd^c log(...)",
starting from T_f(r) = ∫_{r0}^r dt/t ∫_{D(t)} f^*ω_FS (l. 314).

Translation: by Fubini–Tonelli the two sides agree for every (positive) measure iff the
kernels agree pointwise. A point x with s = |x̂| > 0 lies in D(t) iff s < t, so its weight
on the left is `∫_{r0}^r (1/t)·1[s<t] dt`, and on the right
`log(r/s)·1[s<r] − log(r0/s)·1[s<r0]`. The point o (s = 0) is one point, carrying no
mass of the smooth form f^*ω_FS, and is excluded.
Deviations from the paper: only the pointwise kernel identity is stated.
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ r0 r s : ℝ, 0 < r0 → r0 < r → 0 < s →
    (∫ t in r0..r, (if s < t then 1 / t else 0)) =
      (if s < r then Real.log (r / s) else 0) - (if s < r0 then Real.log (r0 / s) else 0)

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

lemma int_pos (a b s : ℝ) (hab : a ≤ b) (has : s ≤ a) (ha : 0 < a) (hs : 0 < s) :
    (∫ t in a..b, (if s < t then 1 / t else 0)) = Real.log (b / a) := by
  rw [← integral_one_div_of_pos ha (ha.trans_le hab)]
  rw [intervalIntegral.integral_of_le hab, intervalIntegral.integral_of_le hab]
  refine MeasureTheory.setIntegral_congr_fun measurableSet_Ioc ?_
  intro t ht
  simp [show s < t from lt_of_le_of_lt has ht.1]

lemma int_zero (a b s : ℝ) (hab : a ≤ b) (hbs : b ≤ s) :
    (∫ t in a..b, (if s < t then 1 / t else 0)) = 0 := by
  rw [intervalIntegral.integral_of_le hab]
  have : ∀ t ∈ Set.Ioc a b, (if s < t then 1 / t else 0) = (0:ℝ) := by
    intro t ht
    simp [not_lt.mpr (ht.2.trans hbs)]
  rw [MeasureTheory.setIntegral_congr_fun measurableSet_Ioc this]
  simp

theorem proved : claim := by
  intro r0 r s h0 h01 hs
  have hr : 0 < r := h0.trans h01
  rcases lt_or_ge s r0 with h1 | h1
  · rw [int_pos r0 r s h01.le h1.le h0 hs, if_pos (h1.trans h01), if_pos h1,
      Real.log_div hr.ne' hs.ne', Real.log_div h0.ne' hs.ne', Real.log_div hr.ne' h0.ne']
    ring
  · rcases lt_or_ge s r with h2 | h2
    · rw [← intervalIntegral.integral_add_adjacent_intervals (b := s)
        ?i1 ?i2,
        int_zero r0 s s h1 le_rfl, int_pos s r s h2.le le_rfl hs hs, if_pos h2, if_neg (not_lt.mpr h1)]
      · simp
      · rw [intervalIntegrable_iff_integrableOn_Ioc_of_le h1]
        have : MeasureTheory.IntegrableOn (fun _ : ℝ => (0:ℝ)) (Set.Ioc r0 s) := MeasureTheory.integrableOn_zero
        refine this.congr_fun ?_ measurableSet_Ioc
        intro t ht
        simp [not_lt.mpr ht.2]
      · rw [intervalIntegrable_iff_integrableOn_Ioc_of_le h2.le]
        have hi : IntervalIntegrable (fun t : ℝ => 1 / t) MeasureTheory.volume s r := by
          apply intervalIntegral.intervalIntegrable_one_div
          · intro x hx
            rw [Set.uIcc_of_le h2.le] at hx
            exact (hs.trans_le hx.1).ne'
          · exact continuousOn_id
        rw [intervalIntegrable_iff_integrableOn_Ioc_of_le h2.le] at hi
        refine hi.congr_fun ?_ measurableSet_Ioc
        intro t ht
        simp [ht.1]
    · rw [int_zero r0 r s h01.le h2, if_neg (not_lt.mpr h2), if_neg (not_lt.mpr h1)]
      simp

end PaperAudit.C14
