import Mathlib

/-!
Claim C15 — §IV.A.2, paper line 134.

Verbatim: "For a QPSK constellation, this means that there are some subcarriers which use phase shifts from {0, −π/2, −π, −3π/2}, some from {+π/2, 0, −π/2, −π}, some from {+π, +π/2, 0, −π/2}, and some from {+3π/2, +π, +π/2, 0}."

Translation: The k-th set (k = 0..3) is {(k − j)·π/2 : j = 0..3}. Each set must realise all four QPSK transitions: its image under θ ↦ exp(iθ) is {1, i, −1, −i}.
Deviations from the paper: none
-/

open scoped Matrix

namespace PaperAudit.C15


def claim : Prop :=
  ∀ k : ℕ, k < 4 →
    (Finset.range 4).image (fun j : ℕ =>
        Complex.exp ((((((k : ℤ) - (j : ℤ) : ℤ) : ℝ) * (Real.pi / 2) : ℝ) : ℂ) * Complex.I)) =
      ({1, Complex.I, -1, -Complex.I} : Finset ℂ)

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...

theorem proved : claim := by
  have hI : Complex.exp (((Real.pi / 2 : ℝ) : ℂ) * Complex.I) = Complex.I := by
    rw [Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin, Real.cos_pi_div_two,
      Real.sin_pi_div_two]
    simp
  have e : ∀ m : ℤ, Complex.exp ((((m : ℝ) * (Real.pi / 2) : ℝ) : ℂ) * Complex.I)
      = Complex.I ^ m := by
    intro m
    have h := Complex.exp_int_mul (((Real.pi / 2 : ℝ) : ℂ) * Complex.I) m
    rw [hI] at h
    rw [← h]
    congr 1
    push_cast
    ring
  have hr : Finset.range 4 = {0, 1, 2, 3} := by decide
  intro k hk
  interval_cases k <;>
  · rw [hr]
    simp only [Finset.image_insert, Finset.image_singleton, e]
    ext z
    simp [zpow_neg, zpow_natCast, pow_succ]
    try tauto
end PaperAudit.C15
