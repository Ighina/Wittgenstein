import Mathlib

/-!
Claim C03 — Equation (3), "Model evaluation statistical terms", paper lines 59–63.

Verbatim (l. 59): "The variance inflation factor (VIF) indicates collinearity between
descriptors in multiple regression models, indicating statistical significance⁴⁸–⁵⁰ as
determined by Eq. (3)."

Equation (3), l. 62:  VIF = 1 / (1 - R²)

Translation: `vif R2 = 1 / (1 - R2)`, Eq. (3) literally, with `R2 : ℝ` the coefficient of
determination of the auxiliary regression of the descriptor on the remaining descriptors.
(The paper never says which regression's R² enters Eq. (3); that omission is recorded in
assumptions.md and reviewed informally, and it does not affect the arithmetic claim below.)

The asserted content, from the way the paper uses Eq. (3) at l. 118 ("the VIF values for
each descriptor were less than 10, indicating that the five descriptors were not
multicollinear"), is that VIF is a collinearity scale: bounded below by 1, attaining 1
exactly in the absence of collinearity (R² = 0), and strictly increasing in R². Those three
properties are the claim.

Deviations from the paper: `0 ≤ R2` and `R2 < 1` are implicit (a coefficient of
determination of an auxiliary regression with an intercept lies in [0,1), and Eq. (3)
divides by `1 - R²`); see assumptions.md. Without `R2 < 1` Lean's `1 / 0 = 0` convention
would make `vif 1 = 0`, which is not the paper's intent, so stating the bound is the
faithful reading.

Not claimed here: that VIF "indicat[es] statistical significance" (l. 59). That is a
category error about what VIF measures, not a formalisable assertion; it goes to the
informal channel.
-/

namespace PaperAudit.C03

/-- `VIF` of Eq. (3). -/
noncomputable def vif (R2 : ℝ) : ℝ := 1 / (1 - R2)

def claim : Prop :=
    (∀ R2 : ℝ, 0 ≤ R2 → R2 < 1 → 1 ≤ vif R2)
  ∧ (∀ R2 : ℝ, 0 ≤ R2 → R2 < 1 → (vif R2 = 1 ↔ R2 = 0))
  ∧ (∀ R2 S2 : ℝ, 0 ≤ R2 → R2 < S2 → S2 < 1 → vif R2 < vif S2)

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

theorem proved : claim := by
  refine ⟨?_, ?_, ?_⟩
  · intro R h0 h1
    unfold vif
    exact one_le_one_div (by linarith) (by linarith)
  · intro R h0 h1
    unfold vif
    have : (1 - R) ≠ 0 := by linarith
    rw [div_eq_one_iff_eq this]
    constructor <;> intro h <;> linarith
  · intro R S h0 h1 h2
    unfold vif
    exact one_div_lt_one_div_of_lt (by linarith) (by linarith)

end PaperAudit.C03
