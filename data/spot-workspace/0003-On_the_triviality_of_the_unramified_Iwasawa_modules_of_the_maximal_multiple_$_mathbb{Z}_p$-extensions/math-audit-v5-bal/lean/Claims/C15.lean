import Mathlib

/-!
Claim C15 — Corollary 2.2.3 (arithmetic step), §2.2, paper lines 121–127.

Verbatim: "dim_{F_p} A(F)/p ≤ (1 + √(1 + 8(r_1(F) + r_2(F) + ν − 1)))/2"

Translation: the corollary's proof (l. 118) gives a surjection from E(F) ⊗ Z_p, whose F_p-dimension
modulo p is r := r_1 + r_2 + ν − 1, onto A(F) ∧ A(F), whose dimension modulo p is d(d−1)/2 with
d = dim A(F)/p. This file states the arithmetic consequence: d(d−1)/2 ≤ r ⇒ d ≤ (1+√(1+8r))/2.
d and r are natural numbers; the comparison is done in ℝ to avoid truncated subtraction.
Deviations from the paper: only the arithmetic step is formalised.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ d r : ℕ, ((d : ℝ) * ((d : ℝ) - 1)) / 2 ≤ (r : ℝ) →
    (d : ℝ) ≤ (1 + Real.sqrt (1 + 8 * (r : ℝ))) / 2

end PaperAudit.C15
