import Mathlib

/-!
Claim C06 — Def 2.6, l. 119-129.

Verbatim: "c = a \odot_{l,k} b = \frac{1}{l}[(la+k)(lb+k) - k] = lab + k(a+b) + \frac{k^2-k}{l}"

Translation: For l ≠ 0 dividing k(k−1) (Def 2.6 hypothesis): the rational (1/l)[(la+k)(lb+k)−k] equals the integer `odot l k a b`, and that integer solves (la+k)(lb+k) = lc+k. Deviations: none.
-/

namespace PaperAudit.C06

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

def claim : Prop :=
  ∀ (l k a b : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    (1 / (l : ℚ)) * (((l : ℚ) * a + k) * ((l : ℚ) * b + k) - k) = (odot l k a b : ℚ) ∧
      (l * a + k) * (l * b + k) = l * odot l k a b + k

end PaperAudit.C06
