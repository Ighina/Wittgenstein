import Mathlib

/-!
Claim C02 — Equation (2), "Model evaluation statistical terms", paper lines 53–57.

Verbatim (l. 53): "To investigate the degree of linear correlation between two descriptors
by calculating the correlation coefficient (r). A correlation coefficient of 1.0 or –1.0
indicates that two variables are highly correlated, while a coefficient of 0.0 shows no
correlation, as shown in Eq. (2). When C₍ₓ,ᵧ₎ is covariance, which is the joint variance of
two variables, x and y, the variance of a variable X (Vₓ) and the variance of a variable Y
(Vᵧ)."

Equation (2), l. 56:  r = C_{(x,y)} / sqrt(V_x × V_y)

Translation: the paired samples are `x y : Fin n → ℝ`; `C₍ₓ,ᵧ₎` is `cov x y`, the
population covariance (divisor `n`, matching "the joint variance"); `Vₓ` is `var x = cov x x`
and `Vᵧ` is `var y`; `r` is `corr x y`, Eq. (2) literally. The population convention
(divisor `n`) is the one that makes Eq. (2) agree with Eq. (5)'s `/n`; the claim below is
insensitive to it, since the divisors cancel in the ratio.

The asserted content is that ±1 and 0 are the extremes of `r` — i.e. that `r` always lies
in [-1, 1], which is what makes "1.0 or –1.0 indicates ... highly correlated" and
"0.0 shows no correlation" the endpoints of a scale. That bound is the claim.

Deviations from the paper: `hvx : 0 < var x` and `hvy : 0 < var y` are implicit in the paper
(Eq. (2) divides by `sqrt (V_x × V_y)`, so the paper presupposes it is non-zero; see
assumptions.md, "Implicit"). Without them Lean's `x / 0 = 0` convention would make `corr`
equal 0 and the bound would hold vacuously, so stating them is the faithful reading and
also the non-vacuous one. `hn : 0 < n` is implicit in there being a sample at all.

Not claimed here: the paper's gloss that `r = 0` shows "no correlation" (it shows no
*linear* correlation). That defect is prose, and is left to the informal channel.
-/

namespace PaperAudit.C02

/-- Sample mean of `x` over the `n` data points. -/
noncomputable def mean {n : ℕ} (x : Fin n → ℝ) : ℝ := (∑ i, x i) / (n : ℝ)

/-- `C₍ₓ,ᵧ₎` of Eq. (2): the covariance ("joint variance") of the paired samples. -/
noncomputable def cov {n : ℕ} (x y : Fin n → ℝ) : ℝ :=
  (∑ i, (x i - mean x) * (y i - mean y)) / (n : ℝ)

/-- `Vₓ` of Eq. (2): the variance of a single sample. -/
noncomputable def var {n : ℕ} (x : Fin n → ℝ) : ℝ := cov x x

/-- `r` of Eq. (2): `C₍ₓ,ᵧ₎ / sqrt (Vₓ × Vᵧ)`. -/
noncomputable def corr {n : ℕ} (x y : Fin n → ℝ) : ℝ :=
  cov x y / Real.sqrt (var x * var y)

def claim : Prop :=
  ∀ (n : ℕ), 0 < n → ∀ (x y : Fin n → ℝ),
    0 < var x → 0 < var y → |corr x y| ≤ 1

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

theorem proved : claim := by
  intro n hn x y hvx hvy
  have hn' : (0:ℝ) < n := by exact_mod_cast hn
  have hcs : (∑ i, (x i - mean x) * (y i - mean y)) ^ 2 ≤
      (∑ i, (x i - mean x) ^ 2) * (∑ i, (y i - mean y) ^ 2) :=
    Finset.sum_mul_sq_le_sq_mul_sq _ _ _
  have hc2 : (cov x y) ^ 2 ≤ var x * var y := by
    have e1 : var x = (∑ i, (x i - mean x) ^ 2) / n := by
      simp [var, cov, sq]
    have e2 : var y = (∑ i, (y i - mean y) ^ 2) / n := by
      simp [var, cov, sq]
    rw [e1, e2, cov, div_pow, div_mul_div_comm, ← sq]
    exact div_le_div_of_nonneg_right hcs (by positivity)
  have hpos : 0 < Real.sqrt (var x * var y) := Real.sqrt_pos.mpr (mul_pos hvx hvy)
  unfold corr
  rw [abs_div, abs_of_pos hpos, div_le_one hpos]
  exact Real.abs_le_sqrt hc2

end PaperAudit.C02
