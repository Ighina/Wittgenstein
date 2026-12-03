import Mathlib

/-!
Claim C43 — K4 exponent balance, paper lines 208–212.

Verbatim: "O(m x^2 + (m/x)^{10/3}) = O(m^{15/8}), when setting x = ⌊m^{7/16}⌋."

Translation: for real m > 0 and x = m^{7/16}: m·x² = m^{15/8} and (m/x)^{10/3} = m^{15/8}.
Deviations from the paper: x taken exactly m^{7/16} instead of its floor (asymptotic).
-/

namespace PaperAudit.C43

def claim : Prop :=
  ∀ m : ℝ, 0 < m →
    m * (m ^ ((7 : ℝ) / 16)) ^ 2 = m ^ ((15 : ℝ) / 8) ∧
    (m / m ^ ((7 : ℝ) / 16)) ^ ((10 : ℝ) / 3) = m ^ ((15 : ℝ) / 8)

end PaperAudit.C43

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C43.lean): DO NOT EDIT ====

namespace PaperAudit.C43

-- Helper lemmas may go here. Finish with EXACTLY ONE of:

theorem proved : claim := by
  intro m hm
  constructor
  · have h : (m ^ ((7 : ℝ) / 16)) ^ 2 = m ^ ((7 : ℝ) / 8) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hm.le]; norm_num
    rw [h, show m * m ^ ((7 : ℝ) / 8) = m ^ (1 : ℝ) * m ^ ((7 : ℝ) / 8) by rw [Real.rpow_one],
      ← Real.rpow_add hm]
    norm_num
  · have h : m / m ^ ((7 : ℝ) / 16) = m ^ ((9 : ℝ) / 16) := by
      rw [show m / m ^ ((7 : ℝ) / 16) = m ^ (1 : ℝ) / m ^ ((7 : ℝ) / 16) by rw [Real.rpow_one],
        ← Real.rpow_sub hm]
      norm_num
    rw [h, ← Real.rpow_mul hm.le]; norm_num

end PaperAudit.C43
