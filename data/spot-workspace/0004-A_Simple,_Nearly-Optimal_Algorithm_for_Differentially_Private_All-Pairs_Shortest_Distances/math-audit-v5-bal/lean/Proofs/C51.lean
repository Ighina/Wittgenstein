import Mathlib

/-!
Claim C51 — Theorem 4.3 proof, display (3), §4.2, paper lines 338–342 (t defined l. 216).

Verbatim: "For each T ∈ T and u, v ∈ V, we run the ε/(t·k)-DP algorithm given by Corollary 4.1
... with probability 1−γ by a union bound over all t·k trees,
max_{u,v∈V} |d_T(u, v) − d̃_T(u, v)| ≤ O(k · n^{1/k} · log^{1.5}(n) · log(n · t · k/γ)/ε)"
with "t := ⌈100 · n^{1/k} log(n)⌉" (l. 216), Corollary 4.1 (l. 183): at privacy ε' and failure
probability γ' the error is O(log^{1.5}(n) · log(n/γ')/ε').

Translation: with ε' = ε/(t·k) and γ' = γ/(t·k), Corollary 4.1's error is
log^{1.5}(n) · log(n·t·k/γ) · (t·k)/ε. Display (3) asserts this is
O(k · n^{1/k} · log^{1.5}(n) · log(n·t·k/γ)/ε). Cancelling the common positive factor
log^{1.5}(n) · log(n·t·k/γ)/ε (positive for n ≥ 2, γ ≤ 1/2), the O-claim is: there is a
constant C with t·k ≤ C · k · n^{1/k} for every n and k in the theorem's range
2 ≤ k ≤ ⌊log n / log 2⌋ (l. 336). `log` is `Real.log` (base 2 only makes t larger);
real powers `Real.rpow`; ⌈·⌉ `Nat.ceil`, ⌊·⌋ `Nat.floor`.
Deviations from the paper: n ≥ 2 implicit; the common factor is cancelled (an equivalent form).
-/

namespace PaperAudit.C51

/-- `t := ⌈100 · n^{1/k} · log n⌉` (l. 216). -/
noncomputable def iterT (n k : ℕ) : ℕ := ⌈100 * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n⌉₊

def claim : Prop :=
  ∃ C : ℝ, ∀ (n k : ℕ), 2 ≤ n → 2 ≤ k → k ≤ ⌊Real.log n / Real.log 2⌋₊ →
    (iterT n k : ℝ) * k ≤ C * k * (n : ℝ) ^ ((1 : ℝ) / k)

end PaperAudit.C51

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C51.lean): DO NOT EDIT ====

namespace PaperAudit.C51

theorem refuted : ¬ claim := by
  rintro ⟨C, hC⟩
  obtain ⟨N, hN⟩ := exists_nat_gt (C / (100 * Real.log 2))
  have hl2 : 0 < Real.log 2 := Real.log_pos (by norm_num)
  have hn : 2 ≤ 2 ^ (N + 2) := by
    calc 2 = 2 ^ 1 := by norm_num
      _ ≤ 2 ^ (N + 2) := Nat.pow_le_pow_right (by norm_num) (by omega)
  have hlog : Real.log (((2 ^ (N + 2) : ℕ)) : ℝ) = (N + 2 : ℕ) * Real.log 2 := by
    rw [Nat.cast_pow, Real.log_pow]; norm_num
  have hfl : ⌊Real.log (((2 ^ (N + 2) : ℕ)) : ℝ) / Real.log 2⌋₊ = N + 2 := by
    rw [hlog, mul_div_cancel_right₀ _ hl2.ne']
    exact Nat.floor_natCast _
  have h := hC (2 ^ (N + 2)) 2 hn le_rfl (by rw [hfl]; omega)
  unfold iterT at h
  set n : ℝ := (((2 ^ (N + 2) : ℕ)) : ℝ) with hndef
  have hnpos : 0 < n := by rw [hndef]; positivity
  set r : ℝ := n ^ ((1 : ℝ) / ((2 : ℕ) : ℝ)) with hr
  have hrpos : 0 < r := Real.rpow_pos_of_pos hnpos _
  have hc := Nat.le_ceil (100 * n ^ ((1 : ℝ) / ((2 : ℕ) : ℝ)) * Real.log n)
  rw [← hr, hlog] at hc
  rw [hlog] at h
  have h2 : (100 * r * (((N + 2 : ℕ) : ℝ) * Real.log 2)) * ((2 : ℕ) : ℝ) ≤ C * ((2 : ℕ) : ℝ) * r :=
    le_trans (mul_le_mul_of_nonneg_right hc (by positivity)) h
  have h3 : 100 * (((N + 2 : ℕ) : ℝ) * Real.log 2) ≤ C := by
    have : (100 * (((N + 2 : ℕ) : ℝ) * Real.log 2)) * (2 * r) ≤ C * (2 * r) := by
      push_cast at h2 ⊢; nlinarith
    exact le_of_mul_le_mul_right this (by positivity)
  have h4 : C < 100 * Real.log 2 * N := by
    have := (div_lt_iff₀ (by positivity : (0:ℝ) < 100 * Real.log 2)).1 hN
    linarith
  push_cast at h3
  nlinarith

end PaperAudit.C51
