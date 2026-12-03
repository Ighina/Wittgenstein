import Mathlib

/-!
Claim C27 — proof of Corollary 4.3, paper line 502.

Verbatim: "First, note that (Λ/Φ_{c_i})_{Γ_n} has finite cardinality for all c_i > n."

Translation: (Λ/Φ_c)_{Γ_n} = Λ/(Φ_c, ω_n) with ω_n = (1+T)^{p^n} − 1; since Φ_c and ω_n are
distinguished polynomials, Λ/(Φ_c, ω_n) ≅ ℤ_p[X]/(Φ_c, ω_n). Φ_c = Φ_{p^c}(1+X) (C01; for
c = 0, Φ_1(1+X) = X = T, matching Φ_0 = T at l. 190/198).
Deviations from the paper: Λ = ℤ_p[[T]] replaced by ℤ_p[X] (isomorphic quotient, Weierstrass).
-/

open Polynomial

namespace PaperAudit.C27

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (c n : ℕ), n < c →
    Finite (ℤ_[p][X] ⧸ Ideal.span
      {(cyclotomic (p ^ c) ℤ_[p]).comp (X + 1), ((X + 1 : ℤ_[p][X]) ^ (p ^ n) - 1)})

end PaperAudit.C27
