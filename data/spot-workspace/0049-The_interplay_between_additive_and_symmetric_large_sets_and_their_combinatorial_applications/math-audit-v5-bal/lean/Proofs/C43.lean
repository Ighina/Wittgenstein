import Mathlib

/-!
Claim C43 — Thm 4.10, l. 294.

Verbatim: "the equation (a + b)/2 = c ⊙_{l,k} d is P.R. In particular, for l = 1; k = −1, a + b = 2(cd + c + d) is P.R."

Translation: The 'in particular' asserts that the equation (a+b)/2 = c ⊙_{1,−1} d is the equation a + b = 2(cd+c+d); rendered as equivalence for all integers (division in ℚ). Deviations: none.
-/

namespace PaperAudit.C43

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

def claim : Prop :=
  ∀ a b c d : ℤ, (((a + b : ℚ) / 2 = (odot 1 (-1) c d : ℚ)) ↔ a + b = 2 * (c * d + c + d))

end PaperAudit.C43

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C43.lean): DO NOT EDIT ====

namespace PaperAudit.C43

theorem refuted : ¬ claim := by
  intro h
  have := h 0 0 0 0
  norm_num [odot] at this

end PaperAudit.C43
