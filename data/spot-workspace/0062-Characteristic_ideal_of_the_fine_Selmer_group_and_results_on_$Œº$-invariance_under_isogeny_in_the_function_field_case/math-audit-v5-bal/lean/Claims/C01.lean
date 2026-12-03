import Mathlib

/-!
Claim C01 — §1.1, paper line 19.

Verbatim: "For each n ≥ 1, let Φ_n = ((1+T)^{p^n}-1)/((1+T)^{p^{n-1}}-1) ∈ Λ be the p^n-th
cyclotomic polynomial in 1+T."

Translation: the quotient ω_n/ω_{n-1} equals Φ_{p^n}(1+T) iff
(1+T)^{p^n} - 1 = Φ_{p^n}(1+T) · ((1+T)^{p^{n-1}} - 1) (ω_{n-1} is a non-zero-divisor).
Stated in ℤ[X]; the identity then holds in ℤ_p[T] ⊂ Λ by base change.
Deviations from the paper: none (p prime is the standing assumption, l. 83; oddness not needed).
-/

open Polynomial

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (p : ℕ), p.Prime → ∀ n : ℕ, 1 ≤ n →
    ((X + 1 : ℤ[X]) ^ (p ^ n) - 1) =
      (cyclotomic (p ^ n) ℤ).comp (X + 1) * ((X + 1 : ℤ[X]) ^ (p ^ (n - 1)) - 1)

end PaperAudit.C01
