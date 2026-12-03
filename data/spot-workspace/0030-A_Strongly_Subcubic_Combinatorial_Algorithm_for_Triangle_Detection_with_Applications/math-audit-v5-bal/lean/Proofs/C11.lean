import Mathlib

/-!
Claim C11 — sampling bound, Analysis, paper line 82.

Verbatim: "Prob(E) = ∏_{i=1}^{⎡70n/x⎤} Prob(E_v) ≤ (1 - x/n)^{70n/x} ≤ exp(−70) ≤ 10^{-30},"

Translation: the analytic part: for reals 0 < x ≤ n,
(1 − x/n)^{⌈70n/x⌉} ≤ (1 − x/n)^{70n/x} (real power) ≤ e^{−70}. The last step
"≤ 10^{-30}" is claim C12.
Deviations from the paper: x, n real with 0 < x ≤ n (the paper's context has 1 ≤ x ≤ n/2,
l. 100; the statement here covers a larger range, so no hypothesis is added).
-/

namespace PaperAudit.C11

def claim : Prop :=
  ∀ x n : ℝ, 0 < x → x ≤ n →
    (1 - x / n) ^ (⌈70 * n / x⌉₊) ≤ (1 - x / n) ^ (70 * n / x) ∧
    (1 - x / n) ^ (70 * n / x) ≤ Real.exp (-70)

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro x n hx hxn
  have hn : 0 < n := lt_of_lt_of_le hx hxn
  have hb1 : 1 - x / n < 1 := by
    have : 0 < x / n := div_pos hx hn
    linarith
  have hb0 : 0 ≤ 1 - x / n := by
    have : x / n ≤ 1 := (div_le_one hn).2 hxn
    linarith
  have hs : 70 * n / x ≤ (⌈70 * n / x⌉₊ : ℝ) := Nat.le_ceil _
  have hspos : 0 < 70 * n / x := by positivity
  constructor
  · rcases hb0.eq_or_lt with h | h
    · have hc : ⌈70 * n / x⌉₊ ≠ 0 := by
        have := Nat.ceil_pos.2 hspos; omega
      rw [← h, zero_pow hc]
      exact Real.rpow_nonneg le_rfl _
    · rw [← Real.rpow_natCast]
      exact Real.rpow_le_rpow_of_exponent_ge h hb1.le hs
  · have h1 : 1 - x / n ≤ Real.exp (-(x / n)) := by
      have := Real.add_one_le_exp (-(x / n)); linarith
    calc (1 - x / n) ^ (70 * n / x) ≤ (Real.exp (-(x / n))) ^ (70 * n / x) :=
          Real.rpow_le_rpow hb0 h1 hspos.le
      _ = Real.exp (-70) := by
          rw [← Real.exp_mul]; congr 1; field_simp

end PaperAudit.C11
