import Mathlib

/-!
Claim C06 — Theorem 1.4, §1, paper lines 145–150; instance κ = ℚ, a_j ∈ ℤ.

Verbatim: "Theorem 1.4. Let a_1, …, a_q be distinct elements in κ̄. All but finitely many
algebraic integers x ∈ κ satisfy the inequality (q−1) h(x) ≤ ∑_{j=1}^q N(x, a_j) + O(1). (11)"

Translation (instance of the theorem, which is stated for every number field κ, every finite
S ⊇ M_κ^∞ (l. 13, 84) and all distinct a_j ∈ κ̄):
* κ = ℚ, [κ:ℚ] = 1; algebraic integers of ℚ are the elements of ℤ; a_j ∈ ℤ ⊂ ℚ̄.
* S = {∞} ∪ S₀ with S₀ a finite set of primes (`S : Finset ℕ`, all prime).
* h(x) = log H_ℚ(x) (l. 64–71); for x ∈ ℤ every |x|_p ≤ 1, so H_ℚ(x) = √(1+x²).
* N(x, a) by eq. (5): (1/[κ:ℚ]) ∑_{v ∈ S^c(x−a)} ord_v(x−a) log 𝒩(𝔭_v), i.e. the sum over primes
  p ∉ S dividing x − a of ord_p(x−a)·log p (this is also exactly the l. 41 definition for
  integers x, a, since then χ_p(x,a) = |x−a|_p).
* "O(1)": a constant C independent of x; "all but finitely many x": `∀ᶠ x in cofinite`.
Deviations from the paper: specialisation to κ = ℚ and integral a_j (refuting the instance
refutes the theorem; proving it would not prove the theorem). For x = a_j Lean gives N = 0
(factorization of 0); such x are finitely many and excluded by the cofinite filter.
-/

namespace PaperAudit.C06

/-- N(x,a) for integers over ℚ, eq. (5): ∑_{p ∉ S, p ∣ x−a} ord_p(x−a) · log p. -/
noncomputable def N (S : Finset ℕ) (x a : ℤ) : ℝ :=
  ∑ p ∈ (x - a).natAbs.primeFactors.filter (fun p => p ∉ S),
    ((x - a).natAbs.factorization p : ℝ) * Real.log p

/-- Absolute logarithmic height of an integer, l. 64–71: log √(1 + x²). -/
noncomputable def h (x : ℤ) : ℝ := Real.log (Real.sqrt (1 + (x : ℝ) ^ 2))

def claim : Prop :=
  ∀ (S : Finset ℕ), (∀ p ∈ S, p.Prime) →
    ∀ (q : ℕ) (a : Fin q → ℤ), Function.Injective a →
      ∃ C : ℝ, ∀ᶠ x in (Filter.cofinite : Filter ℤ),
        ((q : ℝ) - 1) * h x ≤ ∑ j, N S x (a j) + C

end PaperAudit.C06
