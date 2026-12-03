import Mathlib

/-!
Claim C29 — Theorem 8, proof, paper lines 245–249.

Verbatim: "\left| \int_G h_n(g) d\lambda_G(g) - D_G(\Omega) \right| \leq \sum_{k=n}^{\infty}
c_k^n \left| \int_G f_k(g) d\lambda_G(g) - D_G(\Omega) \right| < \sum_{k=n}^{\infty} c_k^n
\varepsilon = \varepsilon."

Translation: the finitely many nonzero weights are indexed by a Finset s; a k = ∫ f_k,
D = D_G(Ω); c_k ≥ 0, Σ c_k = 1, |a_k − D| < ε for all k ∈ s (all k ≥ n > N in the paper).
∫ h_n = Σ c_k a_k by linearity.
Deviations from the paper: none.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∀ (ι : Type) (s : Finset ι) (c a : ι → ℝ) (D ε : ℝ),
    (∀ k ∈ s, 0 ≤ c k) → ∑ k ∈ s, c k = 1 → (∀ k ∈ s, |a k - D| < ε) →
      |∑ k ∈ s, c k * a k - D| ≤ ∑ k ∈ s, c k * |a k - D| ∧
      ∑ k ∈ s, c k * |a k - D| < ε

end PaperAudit.C29

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C29.lean): DO NOT EDIT ====

namespace PaperAudit.C29

open MeasureTheory Filter Topology in
theorem proved : claim := by
  intro ι s c a D ε hc h1 hb
  have e : ∑ k ∈ s, c k * a k - D = ∑ k ∈ s, c k * (a k - D) := by
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, h1, one_mul]
  constructor
  · rw [e]
    refine (Finset.abs_sum_le_sum_abs _ _).trans (le_of_eq ?_)
    apply Finset.sum_congr rfl
    intro k hk
    rw [abs_mul, abs_of_nonneg (hc k hk)]
  · have : ∃ k ∈ s, 0 < c k := by
      by_contra h
      push_neg at h
      have : ∑ k ∈ s, c k = 0 :=
        Finset.sum_eq_zero fun k hk => le_antisymm (h k hk) (hc k hk)
      linarith
    obtain ⟨k0, hk0, hpos⟩ := this
    calc ∑ k ∈ s, c k * |a k - D| < ∑ k ∈ s, c k * ε :=
          Finset.sum_lt_sum (fun k hk => mul_le_mul_of_nonneg_left (hb k hk).le (hc k hk))
            ⟨k0, hk0, mul_lt_mul_of_pos_left (hb k0 hk0) hpos⟩
      _ = ε := by rw [← Finset.sum_mul, h1, one_mul]

end PaperAudit.C29
