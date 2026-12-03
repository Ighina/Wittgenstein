import Mathlib

/-!
Claim C22 — proof of Theorem 2.3, §2.3, paper line 472 (with (2.10), l. 304–306).

Verbatim: "Now it is clear that \(h_{j_i} = \tilde{f}_{j_i}\) as defined in (2.10) satisfies the
desired condition."  The condition is R(y^i f, y^{n−1−i} h) = U_{k,γ} with
R([y^i f],[y^j g]) = b_{i,j}(2π√−1)^{n−1} e(e−1)^n r_{f g} for i + j = n − 1 (l. 279–283).

Translation: j = n − 1 − i; K = (2π√−1)^{n−1} e (e−1)^n; r = r_{f,g} ≠ 0 (l. 335);
f̃ = (b U/(r K)) · g (2.10), so by linearity of h ↦ r_h, r_{f f̃} = (b U/(r K)) · r.
Claim: b · K · r_{f f̃} = U.
Deviations from the paper: `1 < e` (l. 178), `1 ≤ n`, `i ≤ n − 1`; linearity of h ↦ r_h
(immediate from (2.9)) is used to write r_{f f̃} as a product.
-/

namespace PaperAudit.C22

/-- The paper's sign `b_{i,j} = (-1)^{i(i+1)/2 + j(j+1)/2 + j^2}` (2.11). `i*(i+1)` is even, so
the natural-number division is exact. -/
def bsign (i j : ℕ) : ℤ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + j ^ 2)

def claim : Prop :=
  ∀ (n i e : ℕ), 1 ≤ n → i ≤ n - 1 → 1 < e → ∀ (U r : ℂ), r ≠ 0 →
    let K : ℂ := (2 * Real.pi * Complex.I) ^ (n - 1) * e * ((e : ℂ) - 1) ^ n
    let b : ℂ := (bsign i (n - 1 - i) : ℂ)
    b * K * ((b * U / (r * K)) * r) = U

end PaperAudit.C22

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C22.lean): DO NOT EDIT ====

namespace PaperAudit.C22

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro n i e hn hi he U r hr
  intro K b
  have hb : b * b = 1 := by
    simp only [b, bsign]
    rcases neg_one_pow_eq_or ℤ (i * (i + 1) / 2 + (n - 1 - i) * (n - 1 - i + 1) / 2 + (n - 1 - i) ^ 2) with h | h <;>
      rw [h] <;> norm_num
  have hK : K ≠ 0 := by
    have h1 : (e : ℂ) ≠ 0 := by exact_mod_cast (by omega : e ≠ 0)
    have h2 : (e : ℂ) - 1 ≠ 0 := by
      intro h; apply (by omega : e ≠ 1); exact_mod_cast sub_eq_zero.mp h
    simp only [K]
    refine mul_ne_zero (mul_ne_zero (pow_ne_zero _ (mul_ne_zero (mul_ne_zero two_ne_zero (by exact_mod_cast Real.pi_ne_zero)) Complex.I_ne_zero)) h1) (pow_ne_zero _ h2)
  clear_value K b
  have : b * K * (b * U / (r * K) * r) = (b * b) * U * (K * r / (r * K)) := by ring
  have hrK : r * K ≠ 0 := mul_ne_zero hr hK
  rw [this, hb, mul_comm K r, div_self hrK]
  ring

end PaperAudit.C22
