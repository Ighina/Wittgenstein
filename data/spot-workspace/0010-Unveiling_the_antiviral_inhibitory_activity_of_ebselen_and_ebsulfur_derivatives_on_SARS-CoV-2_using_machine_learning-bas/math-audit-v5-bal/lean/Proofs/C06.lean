import Mathlib

/-!
Claim C06 — Equation (5), "Model evaluation statistical terms", paper lines 71–75.

Verbatim (l. 71): "Root mean square error (RMSE) is a measure of prediction accuracy
calculated as the square root of the average squared errors. A lower RMSE indicates better
prediction quality, ideally closer to zero, as shown in Eq. (5)."

Equation (5), l. 74:

  RMSE = sqrt( ( Σ_{i=1}^n (y_exp. − y_pred.)² ) / n )

Translation: `rmse yexp ypred` is Eq. (5) literally, with `Real.sqrt` and a `Finset` sum
over `Fin n`.

The asserted content is that Eq. (5) is an accuracy measure with zero as its ideal: it is
never negative, and it is zero exactly when the predictions are exact. Those two properties
are the claim.

Deviations from the paper: `hn : 0 < n` is implicit (Eq. (5) divides by `n`); see
assumptions.md. It is needed only for the second conjunct — with `n = 0` the sum is empty,
`0 / 0 = 0` in Lean, and `rmse = 0` would hold while `∀ i, yexp i = ypred i` holds
vacuously too, so in fact that edge case is harmless; the hypothesis is stated anyway
because the paper plainly intends a non-empty set. The first conjunct is stated without it,
since `Real.sqrt` is non-negative unconditionally.

Not claimed here: "A lower RMSE indicates better prediction quality" as a cross-model
comparison. RMSE is scale-dependent, and the paper's response scale is itself in question
(claim C01), so that comparison is reviewed informally, not formalised.
-/

namespace PaperAudit.C06

/-- `RMSE` of Eq. (5). -/
noncomputable def rmse {n : ℕ} (yexp ypred : Fin n → ℝ) : ℝ :=
  Real.sqrt ((∑ i, (yexp i - ypred i) ^ 2) / (n : ℝ))

def claim : Prop :=
    (∀ (n : ℕ) (yexp ypred : Fin n → ℝ), 0 ≤ rmse yexp ypred)
  ∧ (∀ (n : ℕ), 0 < n → ∀ (yexp ypred : Fin n → ℝ),
      (rmse yexp ypred = 0 ↔ ∀ i, yexp i = ypred i))

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

theorem proved : claim := by
  refine ⟨fun n a b => Real.sqrt_nonneg _, ?_⟩
  intro n hn a b
  have hn' : (n:ℝ) ≠ 0 := by exact_mod_cast hn.ne'
  have hnn : 0 ≤ (∑ i, (a i - b i) ^ 2) / (n:ℝ) :=
    div_nonneg (Finset.sum_nonneg fun i _ => sq_nonneg _) (Nat.cast_nonneg n)
  unfold rmse
  rw [Real.sqrt_eq_zero hnn, div_eq_zero_iff, Finset.sum_eq_zero_iff_of_nonneg
    (fun i _ => sq_nonneg _)]
  simp [hn', sub_eq_zero]

end PaperAudit.C06
