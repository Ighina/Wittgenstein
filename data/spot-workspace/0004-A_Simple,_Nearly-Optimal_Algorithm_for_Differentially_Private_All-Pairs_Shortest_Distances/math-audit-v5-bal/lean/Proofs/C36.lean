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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C36.lean): DO NOT EDIT ====

namespace PaperAudit.C36

theorem proved : claim := by
  intro x t hx0 hx1
  have h1 : 1 + (t:ℝ) * x ≤ (1 + x) ^ t := one_add_mul_le_pow (by linarith) t
  have h2 : (1 - x) ^ t * (1 + x) ^ t ≤ 1 := by
    rw [← mul_pow]
    apply pow_le_one₀
    · nlinarith
    · nlinarith
  have hp : 0 ≤ (1 - x) ^ t := pow_nonneg (by linarith) t
  have hpos : 0 < 1 + x * t := by positivity
  rw [le_div_iff₀ hpos]
  calc (1 - x) ^ t * (1 + x * t) ≤ (1 - x) ^ t * (1 + x) ^ t := by
        apply mul_le_mul_of_nonneg_left _ hp
        linarith
    _ ≤ 1 := h2

end PaperAudit.C36
