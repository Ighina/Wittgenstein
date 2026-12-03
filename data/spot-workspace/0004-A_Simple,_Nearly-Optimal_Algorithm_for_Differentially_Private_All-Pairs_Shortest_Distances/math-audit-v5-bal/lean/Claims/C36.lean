import Mathlib

/-!
Claim C36 — Lemma 4.4 proof, first inequality, §4.2, paper lines 249–254.

Verbatim: "E[X_i] = n · (1 - (1 - |A^r_i|/n)^t) ≥ n · (1 - 1/(1 + |A^r_i|t/n))"
"where the first inequality follows from Bernoulli's inequality" (l. 292/300).

Translation: with x = |A^r_i|/n ∈ [0, 1] and t a natural number, the step is the inequality
(1 − x)^t ≤ 1/(1 + x t) (multiplying by −n and adding n gives the displayed line).
Deviations from the paper: none (x ∈ [0,1] because A^r_i ⊆ V).
-/

namespace PaperAudit.C36

def claim : Prop :=
  ∀ (x : ℝ) (t : ℕ), 0 ≤ x → x ≤ 1 → (1 - x) ^ t ≤ 1 / (1 + x * t)

end PaperAudit.C36
