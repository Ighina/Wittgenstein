import Mathlib

/-!
Claim C29 — Theorem 4.1 proof, logarithm simplification, §4.1, paper lines 200–206.

Verbatim: "max_{u,v ∈ V} |d_T(u, v) − d̃_T(u, v)| ≤ O(k · n^{1/k} · log^{1.5}(n) ·
log(n/(γ/k n^{1/k}))/ε) = O(k · n^{1/k} · log^{2.5}(n) · log(k) · log(1/γ)/ε)
where the equality follows from Proposition E.2."  Theorem 4.1 (l. 197) ranges over
γ ∈ (0, 0.5], k ∈ ℤ⁺, ε ∈ (0, 1].

Translation: cancelling the common positive factor k · n^{1/k} · log^{1.5}(n)/ε, the O-equality
asserts a constant C with
  log(n / (γ / (k · n^{1/k}))) ≤ C · log n · log k · log(1/γ)
for all n ≥ 2, k ≥ 1 (k ∈ ℤ⁺ as in Theorem 4.1) and γ ∈ (0, 1/2]. `log` is `Real.log`;
n^{1/k} is `Real.rpow`. The direction "≤" is the one the proof needs (an upper bound).
Deviations from the paper: n ≥ 2 is implicit.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∃ C : ℝ, ∀ (n k : ℕ) (γ : ℝ), 2 ≤ n → 1 ≤ k → 0 < γ → γ ≤ 1 / 2 →
    Real.log ((n : ℝ) / (γ / ((k : ℝ) * (n : ℝ) ^ ((1 : ℝ) / k)))) ≤
      C * Real.log n * Real.log k * Real.log (1 / γ)

end PaperAudit.C29
