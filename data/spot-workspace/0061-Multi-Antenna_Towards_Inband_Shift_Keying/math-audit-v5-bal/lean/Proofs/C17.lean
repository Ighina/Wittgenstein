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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C17.lean): DO NOT EDIT ====

namespace PaperAudit.C17

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro M hM
  have hMr : (M:ℝ) ≠ 0 := by positivity
  refine ⟨?_, ?_, fun k => sub_self _⟩
  · intro k l
    set a : ℤ := (l:ℤ) - k with ha
    have hpos : (0:ℤ) < M := by exact_mod_cast hM
    have h0 : 0 ≤ a % (M:ℤ) := Int.emod_nonneg _ hpos.ne'
    have h1 : a % (M:ℤ) < M := Int.emod_lt_of_pos _ hpos
    refine ⟨⟨(a % (M:ℤ)).toNat, by omega⟩, a / (M:ℤ), ?_⟩
    have hj : (((a % (M:ℤ)).toNat : ℕ) : ℤ) = a % (M:ℤ) := Int.toNat_of_nonneg h0
    have hdiv : a = a % (M:ℤ) + (M:ℤ) * (a / (M:ℤ)) := (Int.emod_add_mul_ediv a M).symm
    have hR : (a:ℝ) = (a % (M:ℤ) : ℤ) + (M:ℝ) * ((a / (M:ℤ) : ℤ):ℝ) := by
      exact_mod_cast hdiv
    have hjR : (((a % (M:ℤ)).toNat : ℕ) : ℝ) = ((a % (M:ℤ) : ℤ) : ℝ) := by
      exact_mod_cast hj
    have haR : (a:ℝ) = (l:ℝ) - k := by simp [ha]
    simp only
    rw [hjR]
    field_simp
    rw [← haR] at *
    nlinarith [hR]
  · intro k j
    set a : ℤ := (k:ℤ) + j with ha
    have hpos : (0:ℤ) < M := by exact_mod_cast hM
    have h0 : 0 ≤ a % (M:ℤ) := Int.emod_nonneg _ hpos.ne'
    have h1 : a % (M:ℤ) < M := Int.emod_lt_of_pos _ hpos
    refine ⟨⟨(a % (M:ℤ)).toNat, by omega⟩, -(a / (M:ℤ)), ?_⟩
    have hj : (((a % (M:ℤ)).toNat : ℕ) : ℤ) = a % (M:ℤ) := Int.toNat_of_nonneg h0
    have hdiv : a = a % (M:ℤ) + (M:ℤ) * (a / (M:ℤ)) := (Int.emod_add_mul_ediv a M).symm
    have hR : (a:ℝ) = (a % (M:ℤ) : ℤ) + (M:ℝ) * ((a / (M:ℤ) : ℤ):ℝ) := by
      exact_mod_cast hdiv
    have hjR : (((a % (M:ℤ)).toNat : ℕ) : ℝ) = ((a % (M:ℤ) : ℤ) : ℝ) := by
      exact_mod_cast hj
    have haR : (a:ℝ) = (k:ℝ) + j := by simp [ha]
    simp only
    rw [hjR]
    push_cast
    field_simp
    nlinarith [hR, haR]

end PaperAudit.C17
