import Mathlib

/-!
Claim C09 — characteristic function of X_t, §3, paper lines 73–77.

Verbatim: "\sum_{n=0}^{\infty} e^{-rt} \frac{(rt)^n}{n!} \phi(\xi)^n = \exp \left(-rt \int_{\mathbb{R}^d} (1 - e^{i\xi \cdot y}) \mu(dy)\right)"

Translation: the complex number φ(ξ) = E e^{iξ·J₁} is rendered as an arbitrary `z : ℂ` with
`‖z‖ ≤ 1` (any characteristic-function value). Since μ is a probability measure (l. 71),
`∫ (1 - e^{iξ·y}) μ(dy) = 1 - φ(ξ)`, so the right side is `exp(-rt(1 - z))`. Equality of the
series with its value is rendered as `HasSum` (convergence plus value).
Deviations from the paper: none (r > 0, l. 71; t ≥ 0 is the time parameter).
-/

namespace PaperAudit.C09

def claim : Prop :=
  ∀ (r t : ℝ) (z : ℂ), 0 < r → 0 ≤ t → ‖z‖ ≤ 1 →
    HasSum (fun n : ℕ => ((Real.exp (-(r * t)) : ℝ) : ℂ) * (((r * t : ℝ) : ℂ) ^ n) /
        ((n.factorial : ℕ) : ℂ) * z ^ n)
      (Complex.exp (-((r * t : ℝ) : ℂ) * (1 - z)))

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

theorem proved : claim := by
  intro r t z hr ht hz
  have h := (NormedSpace.expSeries_div_hasSum_exp (((r * t : ℝ) : ℂ) * z)).mul_left
    ((Real.exp (-(r * t)) : ℝ) : ℂ)
  rw [← Complex.exp_eq_exp_ℂ] at h
  convert h using 1
  · funext n
    rw [mul_pow]
    ring
  · rw [Complex.ofReal_exp, ← Complex.exp_add]
    congr 1
    push_cast
    ring

end PaperAudit.C09
