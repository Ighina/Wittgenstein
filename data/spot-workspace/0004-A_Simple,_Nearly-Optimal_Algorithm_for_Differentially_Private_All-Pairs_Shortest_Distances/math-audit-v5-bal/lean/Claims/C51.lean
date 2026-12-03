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
