import Mathlib

/-!
Claim C12 — Lemma 3.1 proof, logarithm simplification, §3, paper lines 126–128.

Verbatim: "|d̃^{(t)}(u, v) − d_{G̃}^{(t)}(u, v)| ≤ O(√t · log(n²/γ)/ε) = O(√t · log(n/γ)/ε)
by Proposition E.2."

Translation: the common factor √t/ε > 0 cancels; the O-equality used is: there is a constant
C with log(n²/γ) ≤ C · log(n/γ) for all numbers of vertices n ≥ 2 and γ ∈ (0, 1/2] (the range
of Lemma 3.1, l. 117). `log` is `Real.log`.
Deviations from the paper: n ≥ 2 is implicit (needed for log n > 0; Prop. E.2 uses α ≥ 2).
-/

namespace PaperAudit.C12

def claim : Prop :=
  ∃ C : ℝ, ∀ (n : ℕ) (γ : ℝ), 2 ≤ n → 0 < γ → γ ≤ 1 / 2 →
    Real.log ((n : ℝ) ^ 2 / γ) ≤ C * Real.log ((n : ℝ) / γ)

end PaperAudit.C12

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
theorem proved : claim := by
  refine ⟨2, fun n γ hn hγ hγ2 => ?_⟩
  have hn0 : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  have h1 : Real.log ((n:ℝ) ^ 2 / γ) = 2 * Real.log n - Real.log γ := by
    rw [Real.log_div (by positivity) hγ.ne']; simp
  have h2 : Real.log ((n:ℝ) / γ) = Real.log n - Real.log γ := by
    rw [Real.log_div hn0.ne' hγ.ne']
  have hg : Real.log γ ≤ 0 := Real.log_nonpos hγ.le (by linarith)
  have hn1 : 0 ≤ Real.log n := Real.log_nonneg (by exact_mod_cast (by omega : 1 ≤ n))
  rw [h1, h2]
  linarith

end PaperAudit.C12
