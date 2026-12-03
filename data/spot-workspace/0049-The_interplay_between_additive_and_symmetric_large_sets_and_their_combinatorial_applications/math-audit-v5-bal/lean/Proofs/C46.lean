import Mathlib

/-!
Claim C46 — Cor 4.12, l. 306-307.

Verbatim: "x + P(y − x) = z ⊙_{l,k} w ... In particular for l = 1; k = −1, x + P(y − x) = z + w + zw"

Translation: The specialisation asserts z ⊙_{1,−1} w = z + w + zw. Deviations: none.
-/

namespace PaperAudit.C46

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

def claim : Prop :=
  ∀ z w : ℤ, odot 1 (-1) z w = z + w + z * w

end PaperAudit.C46

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C46.lean): DO NOT EDIT ====

namespace PaperAudit.C46

theorem refuted : ¬ claim := by
  intro h
  have := h 0 0
  norm_num [odot] at this

end PaperAudit.C46
