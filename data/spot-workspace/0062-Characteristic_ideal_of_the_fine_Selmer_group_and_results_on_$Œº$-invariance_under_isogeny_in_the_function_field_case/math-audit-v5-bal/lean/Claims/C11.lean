import Mathlib

/-!
Claim C11 — §2.4, property (1) of the functor 𝔊, paper lines 194–200.

Verbatim: "(1) 𝔊(Λ) = 0."  with 𝔊(X) = lim_n (X/ω_n X)[p^∞], ω_n = (1+T)^{p^n} - 1.

Translation: 𝔊(Λ) = 0 holds as soon as every Λ/ω_nΛ has no non-zero p-power torsion; we state
exactly that. Λ/ω_nΛ is identified with ℤ_p[X]/(ω_n) (ω_n is a distinguished polynomial;
Weierstrass preparation), see notation.md.
Deviations from the paper: Λ = ℤ_p[[T]] replaced by ℤ_p[X] in the quotient (isomorphic
quotients); the consequence "hence 𝔊(X) is Λ-torsion" is not formalised.
-/

open Polynomial

namespace PaperAudit.C11

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (n : ℕ)
    (x : ℤ_[p][X] ⧸ Ideal.span {((X + 1 : ℤ_[p][X]) ^ (p ^ n) - 1)}) (k : ℕ),
    (p ^ k : ℕ) • x = 0 → x = 0

end PaperAudit.C11
