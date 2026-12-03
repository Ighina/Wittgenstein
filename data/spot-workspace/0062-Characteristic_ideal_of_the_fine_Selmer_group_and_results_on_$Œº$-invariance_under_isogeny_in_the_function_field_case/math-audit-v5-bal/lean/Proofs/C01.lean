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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro p hp n hn
  haveI : Fact p.Prime := ⟨hp⟩
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have h := cyclotomic_prime_pow_mul_X_pow_sub_one ℤ p m
  have h2 := congrArg (fun q => q.comp (X + 1 : ℤ[X])) h
  simpa [mul_comp, sub_comp, pow_comp] using h2.symm

end PaperAudit.C01
