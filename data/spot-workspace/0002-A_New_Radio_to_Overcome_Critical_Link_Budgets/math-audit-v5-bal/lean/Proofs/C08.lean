import Mathlib

/-!
Claim C08 — §III.A, paper lines 70–72.

Verbatim: "For data symbols x_{b,n} on the complex unit circle, i.e. any phase-shift keying, the signal at any antenna has constant envelope in discrete time."

Translation: F_b is the (unnormalised) DFT, entries exp(2πi·n·t/T); antenna n sends x_{b,n} f_{b,n,t} (eq. (5)). Constant envelope = every sample has modulus 1.
Deviations from the paper: none (the DFT normalisation is a choice; any normalisation gives a constant modulus)
-/

open scoped Matrix

namespace PaperAudit.C08

/-- Entry `(n, t)` of the unnormalised `T`-point DFT matrix. -/
noncomputable def dft (T n t : ℕ) : ℂ := Complex.exp (2 * Real.pi * Complex.I * ((n : ℂ) * (t : ℂ) / (T : ℂ)))

def claim : Prop :=
  ∀ (B N T : ℕ) (x : Fin B → Fin N → ℂ), (∀ b n, ‖x b n‖ = 1) →
    ∀ (b : Fin B) (n : Fin N) (t : Fin T), ‖x b n * dft T n t‖ = 1

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro B N T x hx b n t
  rw [norm_mul, hx]
  have : (2 * Real.pi * Complex.I * ((n : ℂ) * (t : ℂ) / (T : ℂ))) =
      ((2 * Real.pi * ((n:ℕ) * (t:ℕ) / (T:ℕ)) : ℝ) : ℂ) * Complex.I := by
    push_cast; ring
  unfold dft
  rw [this, Complex.norm_exp_ofReal_mul_I]; simp

end PaperAudit.C08
