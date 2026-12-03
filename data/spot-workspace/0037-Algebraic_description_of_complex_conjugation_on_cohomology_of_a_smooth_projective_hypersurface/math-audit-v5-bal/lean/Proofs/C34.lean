import Mathlib

/-!
Claim C34 — Example 2.4, §2.2, paper lines 260–261.

Verbatim: "\mu := \frac{\int_{\gamma_1} \omega \cdot \int_{\gamma_2} \omega - \int_{\gamma_2} \omega
\cdot \int_{\gamma_1} \omega}{24\pi\sqrt{-1}} \in \mathbb{C}, \quad \omega = \varphi_{\mathbb{C}}([1])."
(the overlines on the second factors are lost in OCR; restored from Definition 2.2, l. 222.)

Translation: Example 2.4 specialises (2.10) to n = 2, e = 3, i = 0 (U_1 = [1], f = 1), g = D,
r_{1·D} = r_D = 1 (l. 242), so the coefficient of D in f̃ is
b_{0,1} U_{1,γ} / (r (2π√−1)^{n−1} e (e−1)^n). Numerator: with periods P i = ∫_{γ_i} ω (0-based)
and Q = !![0,1;−1,0] (l. 183 with g = 1), U_{1,γ} = Σ_{i,j} P i Q i j conj(P j) (Definition 2.2)
equals P 0 conj(P 1) − P 1 conj(P 0), the numerator of l. 261, and b_{0,1} = 1. Denominator:
r (2π√−1)^{n−1} e (e−1)^n = 24π√−1. Claim: the conjunction of these three facts, i.e. the
coefficient is exactly the paper's μ.
Version 2: revised after the statement audit (v1 checked only the denominator).
Deviations from the paper: none.
-/

namespace PaperAudit.C34

/-- The paper's sign `b_{i,j} = (-1)^{i(i+1)/2 + j(j+1)/2 + j^2}` (2.11). `i*(i+1)` is even, so
the natural-number division is exact. -/
def bsign (i j : ℕ) : ℤ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + j ^ 2)

def claim : Prop :=
  bsign 0 1 = 1 ∧
    (∀ P : Fin 2 → ℂ,
      ∑ i, ∑ j, P i * (!![0, 1; -1, 0] : Matrix (Fin 2) (Fin 2) ℂ) i j * star (P j) =
        P 0 * star (P 1) - P 1 * star (P 0)) ∧
    ((1 : ℂ) * (2 * Real.pi * Complex.I) ^ (2 - 1) * (3 : ℂ) * ((3 : ℂ) - 1) ^ 2 =
      24 * Real.pi * Complex.I)

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

theorem proved : claim := by
  refine ⟨by decide, ?_, ?_⟩
  · intro P
    simp [Fin.sum_univ_two, Matrix.of_apply]
    ring
  · ring_nf

end PaperAudit.C34
