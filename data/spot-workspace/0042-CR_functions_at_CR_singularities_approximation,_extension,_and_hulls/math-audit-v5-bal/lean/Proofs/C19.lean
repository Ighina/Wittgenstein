import Mathlib

/-!
Claim C19 — Example 3.11, eq. (7), paper lines 151–157.

Verbatim: "w₁ = |z|², w₂ = |z|² + f(|z|²)(Re z), where f(t) is a smooth real-valued function
that is zero precisely when t = 1/n for n ∈ ℕ or t = 0. … the only nonconstant attached analytic
discs to M are those in the discrete sequence of discs φₙ(ζ) = ( 1/√n ζ, 1/n, 1/n )."

Translation: the content asserted by (7) is that φₙ is attached to M, i.e. for |ζ| = 1 the point
φₙ(ζ) satisfies both defining equations of M. (φₙ is affine in ζ, so it is trivially holomorphic.)
Only the property f(1/n) = 0 of f is used; it is a binder.
Deviations from the paper: n ≥ 1 made explicit (ℕ in the paper means positive integers, 1/n).
-/

namespace PaperAudit.C19

def claim : Prop :=
  ∀ (f : ℝ → ℝ) (n : ℕ), 1 ≤ n → f (1 / (n : ℝ)) = 0 →
    ∀ ζ : ℂ, ‖ζ‖ = 1 →
      (1 / (n : ℝ) = ‖ζ / (Real.sqrt n : ℂ)‖ ^ 2) ∧
      (1 / (n : ℝ) = ‖ζ / (Real.sqrt n : ℂ)‖ ^ 2
          + f (‖ζ / (Real.sqrt n : ℂ)‖ ^ 2) * (ζ / (Real.sqrt n : ℂ)).re)

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
theorem proved : claim := by
  intro f n hn hf ζ hζ
  have h : ‖ζ / (Real.sqrt n : ℂ)‖ ^ 2 = 1 / (n : ℝ) := by
    rw [norm_div, hζ, Complex.norm_real, Real.norm_eq_abs, abs_of_nonneg (Real.sqrt_nonneg _),
      div_pow, Real.sq_sqrt (Nat.cast_nonneg _)]
    simp
  rw [h, hf]
  simp

end PaperAudit.C19
