import Mathlib

/-!
Claim C08 — Theorem 1.6, §1, paper lines 161–168.

Verbatim: "Theorem 1.6. For any nonzero relatively prime integers a, b, c such that a + b = c and
that one of a, b, c only has prime factors of power 1, we have max{|a|, |b|, |c|} ≤ C r(abc),
(13) where C is an absolute constant."

Translation: r(n) = ∏_{p | n} p (l. 141), as `∏ p ∈ n.primeFactors, p` applied to |abc|.
"only has prime factors of power 1" = `Squarefree`. "relatively prime": rendered pairwise
(`IsCoprime`); under a + b = c this is equivalent to gcd(a,b,c) = 1. "absolute constant":
one C for all a, b, c.
Deviations from the paper: none.
-/

namespace PaperAudit.C08

/-- Radical r(n) = product of the distinct primes dividing n (l. 141). -/
def rad (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

def claim : Prop :=
  ∃ C : ℝ, ∀ a b c : ℤ, a ≠ 0 → b ≠ 0 → c ≠ 0 →
    IsCoprime a b → IsCoprime b c → IsCoprime a c → a + b = c →
    (Squarefree a ∨ Squarefree b ∨ Squarefree c) →
      ((max (max |a| |b|) |c| : ℤ) : ℝ) ≤ C * (rad (a * b * c).natAbs : ℝ)

end PaperAudit.C08
