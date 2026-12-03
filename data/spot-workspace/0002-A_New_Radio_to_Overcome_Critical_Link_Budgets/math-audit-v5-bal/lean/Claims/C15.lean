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
