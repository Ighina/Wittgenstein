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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro p _ n x k hx
  obtain ⟨q, rfl⟩ := Ideal.Quotient.mk_surjective x
  have hm : 0 < p ^ n := pow_pos (Fact.out : p.Prime).pos n
  have hX : (X + 1 : ℤ_[p][X]).Monic := by
    simpa using monic_X_add_C (1 : ℤ_[p])
  have hpow := hX.pow (p ^ n)
  have hmon : ((X + 1 : ℤ_[p][X]) ^ (p ^ n) - 1).Monic := by
    apply Monic.sub_of_left hpow
    have h1 : (X + 1 : ℤ_[p][X]).natDegree = 1 := by
      simp
    rw [degree_one, degree_eq_natDegree hpow.ne_zero, natDegree_pow, h1, mul_one]
    exact_mod_cast hm
  rw [← map_nsmul, Ideal.Quotient.eq_zero_iff_mem, Ideal.mem_span_singleton] at hx
  rw [Ideal.Quotient.eq_zero_iff_mem, Ideal.mem_span_singleton]
  rw [← Nat.cast_smul_eq_nsmul ℤ_[p]] at hx
  have h1 := (modByMonic_eq_zero_iff_dvd hmon).2 hx
  rw [Polynomial.smul_modByMonic] at h1
  have hne : ((p ^ k : ℕ) : ℤ_[p]) ≠ 0 := by
    have : (p : ℤ_[p]) ≠ 0 := by
      exact_mod_cast (Fact.out : p.Prime).ne_zero
    simpa using pow_ne_zero k this
  have h3 := (smul_eq_zero.mp h1).resolve_left hne
  exact (modByMonic_eq_zero_iff_dvd hmon).1 h3

end PaperAudit.C11
