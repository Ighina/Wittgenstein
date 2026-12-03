import Mathlib

/-!
Claim C34 — l. 236.

Verbatim: "n ⊙_{l,k} A = (kn + \frac{k^2 - k}{l}) + (ln+k) · A"

Translation: Pointwise identity behind the set identity; hypotheses l ≠ 0, l ∣ k(k−1) from Def 2.6 (the paper has l ∣ (k−1), which implies it). Deviations: none.
-/

namespace PaperAudit.C34

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

def claim : Prop :=
  ∀ (l k n x : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    odot l k n x = (k * n + (k ^ 2 - k) / l) + (l * n + k) * x

end PaperAudit.C34
