import Mathlib

/-!
Claim C13 — §2.2, paper line 178.

Verbatim: "Henceforth, we assume \(e > 1\) and accordingly \(\mu > 0\)."

Translation: μ is the explicit expression of l. 175,
μ = ((e−1)/e)((e−1)^n + (−1)^{n+1}), computed in ℚ (e > 1 so e ≠ 0, no division convention
issue). The claim: for every n ≥ 1 and e > 1 this is positive.
Deviations from the paper: `1 ≤ n` (X ⊂ P^n is a hypersurface of dimension n − 1 ≥ 0); the
paper places no other restriction on n in this sentence.
-/

namespace PaperAudit.C13

/-- μ from l. 175. -/
def mu (n e : ℕ) : ℚ := ((e : ℚ) - 1) / e * (((e : ℚ) - 1) ^ n + (-1) ^ (n + 1))

def claim : Prop :=
  ∀ (n e : ℕ), 1 ≤ n → 1 < e → 0 < mu n e

end PaperAudit.C13

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C13.lean): DO NOT EDIT ====

namespace PaperAudit.C13

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have := h 2 2 (by norm_num) (by norm_num)
  norm_num [mu] at this

end PaperAudit.C13
