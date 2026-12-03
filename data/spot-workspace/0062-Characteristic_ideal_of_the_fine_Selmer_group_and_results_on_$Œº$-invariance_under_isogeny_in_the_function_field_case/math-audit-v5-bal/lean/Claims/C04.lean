import Mathlib

/-!
Claim C04 — implicit step of Corollary 1.2, §1.1, paper lines 35–39.

Verbatim: "Here ι is the involution on Λ sending a group-like element of Γ = Gal(K∞/K) to its
inverse."  Corollary 1.2 (Char R^∨ = Char R^{∨,ι}) needs ι(Φ_n) to be a unit multiple of Φ_n,
where Φ_n = Φ_{p^n}(1+T) and ι(1+T) = (1+T)^{-1}.

Translation: with x = 1+T, ι(Φ_{p^n}(x)) = Φ_{p^n}(x^{-1}) = x^{-φ(p^n)} · reverse(Φ_{p^n})(x);
so the step holds iff the p^n-th cyclotomic polynomial is self-reciprocal:
`(cyclotomic (p^n) ℤ).reverse = cyclotomic (p^n) ℤ`.
Deviations from the paper: restricted to n ≥ 1 (Φ_0 = T is handled separately:
ι(T) = -T(1+T)^{-1}, a unit multiple of T).
-/

open Polynomial

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (p : ℕ), p.Prime → ∀ n : ℕ, 1 ≤ n →
    (cyclotomic (p ^ n) ℤ).reverse = cyclotomic (p ^ n) ℤ

end PaperAudit.C04
