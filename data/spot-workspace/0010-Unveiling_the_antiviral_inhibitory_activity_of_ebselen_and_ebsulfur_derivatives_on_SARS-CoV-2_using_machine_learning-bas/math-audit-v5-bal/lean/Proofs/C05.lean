import Mathlib

/-!
Claim C05 — Equation (4) as a bounded quality measure, paper lines 65–69.

Verbatim (l. 65): "with R-Squared (R²) being a measure of the fit model's quality, which
should be greater than 0.6"

Equation (4), l. 68:

  R² = ( Σ_{i=1}^n (y_pred. − ȳ)² ) / ( Σ_{i=1}^n (y_exp. − ȳ)² )

Translation: `R2paper` is Eq. (4) literally, exactly as in C04; `ȳ` is `mean yexp`.

The claim is that the quantity Eq. (4) computes is confined to the unit interval. That is
what the paper's use of it presupposes: a single threshold "greater than 0.6" is a quality
criterion only on a bounded scale, and the four values the paper reports for it (0.69, 0.82,
0.89 at ll. 114, 122 and 0.92 at l. 7) are all read as fractions of explained variation.
C04 asks whether Eq. (4) *is* R²; C05 asks the weaker and more basic question of whether it
at least behaves like one. They are separate claims because Eq. (4) could fail C04 and still
pass C05.

Deviations from the paper: `hn : 0 < n` and `hden : 0 < Σ (y_exp − ȳ)²` are implicit; see
assumptions.md. As in C04, the unstated OLS orthogonality identity is deliberately not
assumed, since the paper states Eq. (4) unconditionally and applies it to test-set
predictions (ll. 114, 122, 140).

The lower bound is trivially true (a ratio of a sum of squares by a positive number). The
upper bound is the substantive half, so a refutation of the conjunction is expected to come
from `R2paper > 1`, and the adjudication must check that it does.
-/

namespace PaperAudit.C05

/-- Sample mean over the `n` data points. -/
noncomputable def mean {n : ℕ} (y : Fin n → ℝ) : ℝ := (∑ i, y i) / (n : ℝ)

/-- The right-hand side of Eq. (4), as printed. -/
noncomputable def R2paper {n : ℕ} (yexp ypred : Fin n → ℝ) : ℝ :=
  (∑ i, (ypred i - mean yexp) ^ 2) / (∑ i, (yexp i - mean yexp) ^ 2)

def claim : Prop :=
  ∀ (n : ℕ), 0 < n → ∀ (yexp ypred : Fin n → ℝ),
    0 < (∑ i, (yexp i - mean yexp) ^ 2) →
    0 ≤ R2paper yexp ypred ∧ R2paper yexp ypred ≤ 1

end PaperAudit.C05

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have hm : mean (![0, 1] : Fin 2 → ℝ) = 1 / 2 := by
    simp [mean, Fin.sum_univ_two]
  have hd : (∑ i, ((![0, 1] : Fin 2 → ℝ) i - mean (![0, 1] : Fin 2 → ℝ)) ^ 2) = 1 / 2 := by
    rw [hm]; simp [Fin.sum_univ_two]; norm_num
  -- violates the UPPER bound (R2paper = 5 > 1)
  have := (h 2 (by norm_num) ![0, 1] ![0, 2] (by rw [hd]; norm_num)).2
  simp only [R2paper, hd, hm, Fin.sum_univ_two] at this
  norm_num at this

end PaperAudit.C05
