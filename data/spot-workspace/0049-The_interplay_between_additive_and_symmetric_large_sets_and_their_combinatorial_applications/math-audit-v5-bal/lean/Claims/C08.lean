import Mathlib

/-!
Claim C08 — l. 133.

Verbatim: "It is easy to verify that (ℤ, ⊙_{l,k}) is an abelian group when l ∣ k(k-1)."

Translation: Abelian group: commutative, associative, an identity e and an inverse for every element. Deviations: l ≠ 0 (Def 2.6).
-/

namespace PaperAudit.C08

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

def claim : Prop :=
  ∀ (l k : ℤ), l ≠ 0 → l ∣ k * (k - 1) →
    (∀ a b, odot l k a b = odot l k b a) ∧
    (∀ a b c, odot l k (odot l k a b) c = odot l k a (odot l k b c)) ∧
    ∃ e : ℤ, (∀ a, odot l k a e = a ∧ odot l k e a = a) ∧ ∀ a, ∃ b, odot l k a b = e

end PaperAudit.C08
