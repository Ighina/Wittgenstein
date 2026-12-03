import Mathlib

/-!
Claim C23 — balancing for TRIANGLE-DETECTION-1, Time analysis, paper line 144 (and l. 58).

Verbatim: "With the setting x ∼ m^{1/3}, the run-time is O(m^{2/3}n) for each phase, thus
O(m^{2/3}n) overall. In particular, this is O(n^{7/3})"

Translation: phase costs n·x² and m·n/x at x = m^{1/3}; for reals m > 0, n ≥ 0:
n·(m^{1/3})² + m·n/m^{1/3} = 2·m^{2/3}·n, and m^{2/3}·n ≤ n^{7/3} when m ≤ n².
Deviations from the paper: `m ≤ n ^ 2` is implicit (simple graph, m ≤ n(n−1)/2); x is
taken exactly m^{1/3} rather than ⌊m^{1/3}⌋ (asymptotic "∼").
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ m n : ℝ, 0 < m → 0 ≤ n → m ≤ n ^ 2 →
    n * (m ^ ((1 : ℝ) / 3)) ^ 2 + m * n / m ^ ((1 : ℝ) / 3) = 2 * m ^ ((2 : ℝ) / 3) * n ∧
    m ^ ((2 : ℝ) / 3) * n ≤ n ^ ((7 : ℝ) / 3)

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro m n hm hn hmn
  have hn0 : 0 < n := by
    rcases hn.eq_or_lt with h | h
    · subst h; nlinarith
    · exact h
  set t := m ^ ((1 : ℝ) / 3) with ht
  have htp : 0 < t := Real.rpow_pos_of_pos hm _
  have h3 : t ^ 3 = m := by
    rw [ht, ← Real.rpow_natCast, ← Real.rpow_mul hm.le]; norm_num
  have h2 : t ^ 2 = m ^ ((2 : ℝ) / 3) := by
    rw [ht, ← Real.rpow_natCast, ← Real.rpow_mul hm.le]; norm_num
  have hdiv : m * n / t = t ^ 2 * n := by
    rw [div_eq_iff htp.ne', ← h3]; ring
  refine ⟨?_, ?_⟩
  · rw [hdiv, h2]; ring
  · have hle : m ^ ((2 : ℝ) / 3) ≤ (n ^ 2) ^ ((2 : ℝ) / 3) :=
      Real.rpow_le_rpow hm.le hmn (by norm_num)
    have e : (n ^ 2) ^ ((2 : ℝ) / 3) = n ^ ((4 : ℝ) / 3) := by
      rw [← Real.rpow_natCast, ← Real.rpow_mul hn0.le]; norm_num
    have e2 : n ^ ((7 : ℝ) / 3) = n ^ ((4 : ℝ) / 3) * n := by
      conv_lhs => rw [show (7 : ℝ) / 3 = 4 / 3 + 1 by norm_num]
      rw [Real.rpow_add hn0, Real.rpow_one]
    rw [e2]
    rw [e] at hle
    exact mul_le_mul_of_nonneg_right hle hn0.le

end PaperAudit.C23
