import Mathlib

/-!
Claim C34 — Lemma 4.3 proof, probability identity, §4.2, paper lines 240–243.

Verbatim: "Now, suppose that 1 ≤ i < k-1 ... hence,
P[u ∈ A^r_i] = n^{-(i+2)/k} + (1-n^{-(i+2)/k}) · (n^{1-(i+1)/k} - n^{1-(i+2)/k}) /
(n - n^{1-(i+2)/k}) = n^{-(i+1)/k}"

Translation: the displayed algebraic identity, for natural numbers n ≥ 2 and k, i with
1 ≤ i < k − 1 (the inductive step's range). Powers with real exponents are `Real.rpow`.
Deviations from the paper: n ≥ 2 implicit (n = |V|; needed so that the denominator is
non-zero).
-/

namespace PaperAudit.C34

def claim : Prop :=
  ∀ (n k i : ℕ), 2 ≤ n → 1 ≤ i → i + 1 < k →
    (n : ℝ) ^ (-((i : ℝ) + 2) / k) +
        (1 - (n : ℝ) ^ (-((i : ℝ) + 2) / k)) *
          (((n : ℝ) ^ (1 - ((i : ℝ) + 1) / k) - (n : ℝ) ^ (1 - ((i : ℝ) + 2) / k)) /
            ((n : ℝ) - (n : ℝ) ^ (1 - ((i : ℝ) + 2) / k))) =
      (n : ℝ) ^ (-((i : ℝ) + 1) / k)

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

theorem proved : claim := by
  intro n k i hn hi hk
  have hn1 : (1:ℝ) < n := by exact_mod_cast hn
  have hn0 : (0:ℝ) < n := by linarith
  have hk0 : (0:ℝ) < k := by exact_mod_cast (by omega : 0 < k)
  have hi0 : (0:ℝ) ≤ i := by positivity
  set a := (n:ℝ) ^ (-((i : ℝ) + 2) / k) with ha
  set b := (n:ℝ) ^ (-((i : ℝ) + 1) / k) with hb
  have e1 : (n:ℝ) ^ (1 - ((i : ℝ) + 2) / k) = n * a := by
    rw [ha, show (1 - ((i : ℝ) + 2) / k) = 1 + (-((i : ℝ) + 2) / k) by ring,
      Real.rpow_add hn0, Real.rpow_one]
  have e2 : (n:ℝ) ^ (1 - ((i : ℝ) + 1) / k) = n * b := by
    rw [hb, show (1 - ((i : ℝ) + 1) / k) = 1 + (-((i : ℝ) + 1) / k) by ring,
      Real.rpow_add hn0, Real.rpow_one]
  have halt : a < 1 := by
    apply Real.rpow_lt_one_of_one_lt_of_neg hn1
    exact div_neg_of_neg_of_pos (by linarith) hk0
  rw [e1, e2]
  have hd : (n:ℝ) - n * a ≠ 0 := by
    have : (n:ℝ) - n * a = n * (1 - a) := by ring
    rw [this]; exact mul_ne_zero hn0.ne' (by linarith)
  field_simp
  ring

end PaperAudit.C34
