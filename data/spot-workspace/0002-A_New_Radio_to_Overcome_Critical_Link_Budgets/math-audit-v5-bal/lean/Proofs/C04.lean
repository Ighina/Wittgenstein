import Mathlib

/-!
Claim C04 — §III.A, paper line 52.

Verbatim: "The well-known theory of matched filters implies that φ = h† (complex conjugate transpose of h) is an optimal choice."

Translation: Optimality = maximal received amplitude |hφ| among φ with the same transmit power ‖φ‖² = ‖h‖²; φ = h† is φ_n = conj(h_n) = `star (h n)`.
Deviations from the paper: The power constraint ‖φ‖² = ‖h‖² is implicit in the paper (no constraint is stated).
-/

open scoped Matrix

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (N : ℕ) (h φ : Fin N → ℂ), (∑ n, ‖φ n‖ ^ 2) = (∑ n, ‖h n‖ ^ 2) →
    ‖∑ n, h n * φ n‖ ≤ ∑ n, ‖h n‖ ^ 2 ∧ ‖∑ n, h n * star (h n)‖ = ∑ n, ‖h n‖ ^ 2

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro N h φ H
  constructor
  · have hs : 0 ≤ ∑ n, ‖h n‖ ^ 2 := Finset.sum_nonneg (fun _ _ => by positivity)
    have h1 : ‖∑ n, h n * φ n‖ ≤ ∑ n, ‖h n‖ * ‖φ n‖ := by
      refine (norm_sum_le _ _).trans ?_
      simp [norm_mul]
    have h2 := Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun n => ‖h n‖) (fun n => ‖φ n‖)
    rw [H] at h2
    have h3 : 0 ≤ ∑ n, ‖h n‖ * ‖φ n‖ :=
      Finset.sum_nonneg (fun n _ => mul_nonneg (norm_nonneg _) (norm_nonneg _))
    have h4 : ∑ n, ‖h n‖ * ‖φ n‖ ≤ ∑ n, ‖h n‖ ^ 2 := by
      by_contra hc
      push Not at hc
      nlinarith
    exact h1.trans h4
  · have : ∀ n, h n * star (h n) = ((‖h n‖ ^ 2 : ℝ) : ℂ) := fun n => by
      rw [Complex.star_def, Complex.mul_conj, Complex.normSq_eq_norm_sq]
    simp_rw [this]
    rw [← Complex.ofReal_sum, Complex.norm_real,
      Real.norm_of_nonneg (Finset.sum_nonneg (fun _ _ => by positivity))]

end PaperAudit.C04
