import Mathlib

/-!
Claim C07 — Theorem 1.5, §1, paper lines 152–159; instance κ = ℚ, a_j ∈ ℤ, x ∈ ℤ.

Verbatim: "Theorem 1.5. Let a_1, a_2 be distinct elements in κ̄. All but finitely many simple
numbers x ∈ κ satisfy the inequality h(x) ≤ N(x, ∞) + N(x, a_1) + N(x, a_2) + O(1). (12)"
"a number x ∈ κ is called simple if negative powers of ideals occurred in x are all −1."

Translation (instance; the theorem is stated for every κ, finite S ⊇ M_κ^∞, distinct a_j ∈ κ̄):
* κ = ℚ, S = {∞} ∪ S₀ (S₀ a finite set of primes), a_1, a_2 ∈ ℤ.
* x ranges over ℤ: an integer has no negative ideal powers, so it is simple; a statement about
  all but finitely many simple x implies the same about all but finitely many integers x.
* N(x, ∞) = 0 for x ∈ ℤ: by eq. (6) it sums over v ∉ S with ord_v(1/x) > 0, and there are none
  (equivalently, by l. 41, χ_p(x,∞) = 1/max(1,|x|_p) = 1). The term is therefore omitted.
* h and N(x, a) as in C06 (eq. (5), l. 64–71).
Deviations from the paper: specialisation to κ = ℚ, integral a_j, integral x (refuting the
instance refutes the theorem); N(x,∞) = 0 substituted as computed above.
-/

namespace PaperAudit.C07

/-- N(x,a) for integers over ℚ, eq. (5). -/
noncomputable def N (S : Finset ℕ) (x a : ℤ) : ℝ :=
  ∑ p ∈ (x - a).natAbs.primeFactors.filter (fun p => p ∉ S),
    ((x - a).natAbs.factorization p : ℝ) * Real.log p

/-- Absolute logarithmic height of an integer: log √(1 + x²). -/
noncomputable def h (x : ℤ) : ℝ := Real.log (Real.sqrt (1 + (x : ℝ) ^ 2))

def claim : Prop :=
  ∀ (S : Finset ℕ), (∀ p ∈ S, p.Prime) →
    ∀ (a₁ a₂ : ℤ), a₁ ≠ a₂ →
      ∃ C : ℝ, ∀ᶠ x in (Filter.cofinite : Filter ℤ),
        h x ≤ N S x a₁ + N S x a₂ + C

end PaperAudit.C07
