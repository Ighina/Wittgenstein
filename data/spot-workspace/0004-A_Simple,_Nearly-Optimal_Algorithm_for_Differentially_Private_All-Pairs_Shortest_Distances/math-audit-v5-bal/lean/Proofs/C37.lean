import Mathlib

/-!
Claim C37 — Lemma 4.4 proof, size condition, §4.2, paper line 300 (also l. 292).

Verbatim: "where the first inequality follows from Bernoulli's inequality, and the last
inequality follows from |A^r_i| · t ≤ n."  with |A^r_i| = n^{1-(i+1)/k} (l. 247, 270),
t := ⌈100 · n^{1/k} log(n)⌉ (l. 216), i ∈ [k-1] (Lemma 4.4, l. 256) and the standing
assumption 2 ≤ k ≤ ⌊log(n)/log(2)⌋ (l. 222).

Translation: the asserted inequality n^{1−(i+1)/k} · t ≤ n for all n ≥ 2 and k, i in those
ranges. `log` is `Real.log`; real powers `Real.rpow`; ceilings/floors `Nat.ceil`/`Nat.floor`.
Deviations from the paper: n ≥ 2 implicit.
-/

namespace PaperAudit.C37

/-- `t := ⌈100 · n^{1/k} · log n⌉` (l. 216). -/
noncomputable def iterT (n k : ℕ) : ℕ := ⌈100 * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n⌉₊

def claim : Prop :=
  ∀ (n k i : ℕ), 2 ≤ n → 2 ≤ k → k ≤ ⌊Real.log n / Real.log 2⌋₊ → 1 ≤ i → i ≤ k - 1 →
    (n : ℝ) ^ (1 - ((i : ℝ) + 1) / k) * (iterT n k : ℝ) ≤ n

end PaperAudit.C37

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C37.lean): DO NOT EDIT ====

namespace PaperAudit.C37

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
theorem refuted : ¬ claim := by
  intro h
  have h2 := h 4 2 1 (by norm_num) le_rfl (by
    have : Real.log (4:ℕ) / Real.log 2 = 2 := by
      have : ((4:ℕ):ℝ) = 2^2 := by norm_num
      rw [this, Real.log_pow]; have := Real.log_pos (by norm_num : (1:ℝ) < 2)
      field_simp; norm_num
    rw [this]; norm_num) le_rfl (by norm_num)
  unfold iterT at h2
  have e : ((4:ℕ):ℝ) = 2^2 := by norm_num
  have hl := Real.log_two_gt_d9
  have hc : (100 * ((4:ℕ):ℝ) ^ ((1:ℝ) / ((2:ℕ):ℝ)) * Real.log ((4:ℕ):ℝ)) ≤
      (⌈100 * ((4:ℕ):ℝ) ^ ((1:ℝ) / ((2:ℕ):ℝ)) * Real.log ((4:ℕ):ℝ)⌉₊ : ℝ) := Nat.le_ceil _
  have e3 : ((4:ℕ):ℝ) ^ ((1:ℝ) / ((2:ℕ):ℝ)) = 2 := by
    rw [e]; norm_num
  have e4 : Real.log ((4:ℕ):ℝ) = 2 * Real.log 2 := by
    rw [e, Real.log_pow]; norm_num
  rw [e3, e4] at hc
  have e5 : ((4:ℕ):ℝ) ^ (1 - (((1:ℕ):ℝ) + 1) / ((2:ℕ):ℝ)) = 1 := by norm_num
  rw [e3, e5] at h2
  norm_num at h2 hc
  have e6 : Real.log 4 = 2 * Real.log 2 := by simpa using e4
  rw [e6] at h2
  linarith

end PaperAudit.C37
