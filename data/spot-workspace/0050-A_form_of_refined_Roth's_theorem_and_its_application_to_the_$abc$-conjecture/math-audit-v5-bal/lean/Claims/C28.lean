import Mathlib

/-!
Claim C28 — the Dirichlet-unit-theorem bound, §2 (proof of Thm 1.4), paper line 478;
instance κ = ℚ(√2).

Verbatim: "By using Dirichlet's unit theorem (see Theorem 2.36 and Lemma 4.3 in [3]), there
exists a constant c(κ) such that |y|_v ≤ c(κ)|y|_w for any Archimedean v, w."

Translation: y is the algebraic integer y = 1/(x′Q(x)) of l. 473, which ranges over algebraic
integers of κ as x varies; the paper uses no property of y other than integrality, and c(κ)
depends on κ only. So the bound is asserted for every nonzero algebraic integer y of κ.
Instance κ = ℚ(√2): O_κ = ℤ[√2], y = a + b√2 (a, b ∈ ℤ, not both 0); the two archimedean
places are the real embeddings y ↦ a + b√2 and y ↦ a − b√2, with |y|_v = |σ(y)| (l. 13).
Deviations from the paper: specialisation to κ = ℚ(√2) (refuting the instance refutes the claim).
-/

namespace PaperAudit.C28

def claim : Prop :=
  ∃ c : ℝ, ∀ a b : ℤ, (a ≠ 0 ∨ b ≠ 0) →
    |(a : ℝ) + b * Real.sqrt 2| ≤ c * |(a : ℝ) - b * Real.sqrt 2| ∧
    |(a : ℝ) - b * Real.sqrt 2| ≤ c * |(a : ℝ) + b * Real.sqrt 2|

end PaperAudit.C28
