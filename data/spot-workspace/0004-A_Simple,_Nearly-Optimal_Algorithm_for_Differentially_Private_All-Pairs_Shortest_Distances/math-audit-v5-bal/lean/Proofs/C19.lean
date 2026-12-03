import Mathlib

/-!
Claim C19 — Theorem 3.1 proof, hitting-set probability, §3, paper line 150 (t defined l. 140).

Verbatim: "the probability that none of the vertices p_j for j ∈ [l] are included in S is
(1-s/n)^l ≤ (1-s/n)^t ≤ 1/n^4 by Proposition E.1."  with  "t := ⌈10 · (n/s) log(n)⌉" (l. 140)
and l ≥ t because (u, v) is not in Case B (the shortest path has more than t edges, l. 150).

Translation: n = |V| a natural number ≥ 2; s a real hitting-set size with 0 < s < n (s is chosen
as n^{1/3}/log^{2/3} n, l. 162, not an integer); `log` is `Real.log`; t is the natural-number
ceiling `⌈·⌉₊`; l is a natural number with t ≤ l.
Deviations from the paper: n ≥ 2 and 0 < s < n are implicit (needed for s/n to be a
probability and log n > 0).
-/

namespace PaperAudit.C19

/-- The hop threshold `t := ⌈10 · (n/s) · log n⌉` of l. 140. -/
noncomputable def hopT (n : ℕ) (s : ℝ) : ℕ := ⌈10 * ((n : ℝ) / s) * Real.log n⌉₊

def claim : Prop :=
  ∀ (n : ℕ) (s : ℝ) (l : ℕ), 2 ≤ n → 0 < s → s < n → hopT n s ≤ l →
    (1 - s / n) ^ l ≤ (1 - s / n) ^ (hopT n s) ∧
    (1 - s / n) ^ (hopT n s) ≤ 1 / (n : ℝ) ^ 4

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

theorem proved : claim := by
  intro n s l hn hs hsn hl
  have hn0 : (0 : ℝ) < n := by positivity
  have hnr : (2 : ℝ) ≤ n := by exact_mod_cast hn
  have hx0 : 0 ≤ 1 - s / n := by
    rw [sub_nonneg, div_le_one hn0]; exact hsn.le
  have hx1 : 1 - s / n ≤ 1 := by
    have : 0 ≤ s / n := by positivity
    linarith
  refine ⟨pow_le_pow_of_le_one hx0 hx1 hl, ?_⟩
  have hlogpos : 0 < Real.log n := Real.log_pos (by linarith)
  have h1 : (1 - s / n) ^ (hopT n s) ≤ Real.exp (-(s / n)) ^ (hopT n s) :=
    pow_le_pow_left₀ hx0 (by have := Real.add_one_le_exp (-(s / n)); linarith) _
  have h2 : Real.exp (-(s / n)) ^ (hopT n s) = Real.exp (-(s / n) * hopT n s) := by
    rw [← Real.exp_nat_mul]; ring_nf
  have ht : 10 * ((n : ℝ) / s) * Real.log n ≤ hopT n s := Nat.le_ceil _
  have h3 : -(s / n) * (hopT n s : ℝ) ≤ -(10 * Real.log n) := by
    have e : (s / n) * (10 * ((n : ℝ) / s) * Real.log n) = 10 * Real.log n := by
      field_simp
    have : (s / n) * (10 * ((n : ℝ) / s) * Real.log n) ≤ (s / n) * hopT n s :=
      mul_le_mul_of_nonneg_left ht (by positivity)
    nlinarith
  have h4 : Real.exp (-(s / n) * hopT n s) ≤ Real.exp (-(10 * Real.log n)) := Real.exp_le_exp.2 h3
  have h5 : Real.exp (-(10 * Real.log n)) ≤ 1 / (n : ℝ) ^ 4 := by
    rw [Real.exp_neg, ← one_div]
    apply one_div_le_one_div_of_le (by positivity)
    have : Real.exp (10 * Real.log n) = (n : ℝ) ^ 10 := by
      rw [show (10 * Real.log n) = ((10 : ℕ) : ℝ) * Real.log n by norm_num, Real.exp_nat_mul,
        Real.exp_log hn0]
    rw [this]
    exact pow_le_pow_right₀ (by linarith) (by norm_num)
  exact h1.trans (h2 ▸ h4.trans h5)

end PaperAudit.C19
