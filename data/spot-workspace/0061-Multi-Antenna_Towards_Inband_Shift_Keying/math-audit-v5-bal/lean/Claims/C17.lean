import Mathlib

/-!
Claim C17 — §III, paper lines 103–109.

Verbatim: "Differential precoding converts any constellation of phases into a constellation of
phase shifts. Any regular PSK constellation with M points is mapped onto the set of phase shifts
𝒫 = {0, 2π/M, …, 2π(M − 1)/M}. While a symbol is repeated, no phase shift occurs and the
instantaneous frequency keeps constant."

Translation: the regular M-PSK phases are 2πk/M, k : Fin M. Differential precoding transmits the
phase difference between consecutive constellation phases, taken modulo 2π. The claim has three
parts: (into) every difference 2πl/M − 2πk/M is congruent mod 2π to some 2πj/M with j : Fin M;
(onto) every element 2πj/M of 𝒫 arises as such a difference, from any starting phase k;
(repeat) a repeated symbol gives phase shift 0.
Deviations from the paper: "mapped onto" made precise as congruence modulo 2π (assumptions.md I5);
M ≥ 1 implicit.
-/

namespace PaperAudit.C17

def claim : Prop :=
  ∀ (M : ℕ), 0 < M →
    (∀ k l : Fin M, ∃ j : Fin M, ∃ n : ℤ,
        2 * Real.pi * (l : ℝ) / M - 2 * Real.pi * (k : ℝ) / M
          = 2 * Real.pi * (j : ℝ) / M + 2 * Real.pi * n) ∧
    (∀ k j : Fin M, ∃ l : Fin M, ∃ n : ℤ,
        2 * Real.pi * (l : ℝ) / M - 2 * Real.pi * (k : ℝ) / M
          = 2 * Real.pi * (j : ℝ) / M + 2 * Real.pi * n) ∧
    (∀ k : Fin M, 2 * Real.pi * (k : ℝ) / M - 2 * Real.pi * (k : ℝ) / M = 0)

end PaperAudit.C17
