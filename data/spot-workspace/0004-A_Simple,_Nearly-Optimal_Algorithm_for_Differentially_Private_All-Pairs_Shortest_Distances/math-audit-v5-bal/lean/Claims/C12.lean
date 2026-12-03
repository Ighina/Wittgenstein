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
