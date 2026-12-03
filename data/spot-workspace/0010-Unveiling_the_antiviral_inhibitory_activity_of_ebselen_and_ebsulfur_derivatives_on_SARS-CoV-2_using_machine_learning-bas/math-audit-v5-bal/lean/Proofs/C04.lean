import Mathlib

/-!
Claim C04 — Equation (4), "Model evaluation statistical terms", paper lines 65–69.

Verbatim (l. 65): "The quality model was validated using statistical parameters, with
R-Squared (R²) being a measure of the fit model's quality, which should be greater than 0.6.
When the predicted y values (yₚₑd) and the mean values (ȳ)"

Equation (4), l. 68:

  R² = ( Σ_{i=1}^n (y_pred. − ȳ)² ) / ( Σ_{i=1}^n (y_exp. − ȳ)² )

Translation: `R2paper yexp ypred` is Eq. (4) literally; `R2std yexp ypred` is the
coefficient of determination, `1 − Σ(y_exp − y_pred)² / Σ(y_exp − ȳ)²`, which is the
statistic the name "R-Squared" denotes and the statistic whose value the paper reports and
tests against 0.6. `ȳ` is `mean yexp`, the mean of the experimental values (notation.md
records that the paper writes only "the mean values"; this is the reading most favourable
to the paper, since reading `ȳ` as the mean of the predictions moves Eq. (4) further still
from R²).

The claim is that Eq. (4) computes the coefficient of determination — that the paper's
formula and the statistic it names agree, for the prediction vectors to which the paper
applies it. The paper applies it to test-set predictions as well as training-set
predictions (ll. 114, 122, 140), so the quantification is over arbitrary `ypred`.

Deviations from the paper: `hn : 0 < n` and `hden : 0 < Σ (y_exp − ȳ)²` are implicit (Eq. (4)
divides by `n` through `mean` and by the total sum of squares); see assumptions.md. The
hypothesis the paper's proof *would* need and never states — that `ypred` satisfies the
in-sample OLS orthogonality identity `Σ(y_pred − ȳ)² + Σ(y_exp − y_pred)² = Σ(y_exp − ȳ)²` —
is deliberately NOT assumed here, because the paper states Eq. (4) unconditionally and
applies it out of sample. If Lean refutes the claim only on instances violating that
identity, the finding is an assumption gap rather than an outright error, and the
adjudication records it as such.
-/

namespace PaperAudit.C04

/-- Sample mean over the `n` data points. -/
noncomputable def mean {n : ℕ} (y : Fin n → ℝ) : ℝ := (∑ i, y i) / (n : ℝ)

/-- The right-hand side of Eq. (4), as printed. -/
noncomputable def R2paper {n : ℕ} (yexp ypred : Fin n → ℝ) : ℝ :=
  (∑ i, (ypred i - mean yexp) ^ 2) / (∑ i, (yexp i - mean yexp) ^ 2)

/-- The coefficient of determination, `1 − SS_res / SS_tot`. -/
noncomputable def R2std {n : ℕ} (yexp ypred : Fin n → ℝ) : ℝ :=
  1 - (∑ i, (yexp i - ypred i) ^ 2) / (∑ i, (yexp i - mean yexp) ^ 2)

def claim : Prop :=
  ∀ (n : ℕ), 0 < n → ∀ (yexp ypred : Fin n → ℝ),
    0 < (∑ i, (yexp i - mean yexp) ^ 2) →
    R2paper yexp ypred = R2std yexp ypred

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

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
  have := h 2 (by norm_num) ![0, 1] ![0, 0] (by rw [hd]; norm_num)
  simp only [R2paper, R2std, hd, hm, Fin.sum_univ_two] at this
  norm_num at this

end PaperAudit.C04
