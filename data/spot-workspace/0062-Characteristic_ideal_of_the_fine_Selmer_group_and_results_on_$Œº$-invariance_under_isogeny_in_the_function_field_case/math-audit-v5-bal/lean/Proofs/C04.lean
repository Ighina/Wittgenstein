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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma rev_sub (k : ℕ) (hk : 0 < k) : ((X ^ k - 1 : ℤ[X])).reverse = -(X ^ k - 1) := by
  have h : (X ^ k - 1 : ℤ[X]) = X ^ k + C (-1) := by simp [sub_eq_add_neg]
  have h1 : (X ^ k : ℤ[X]).reverse = 1 := by
    first
    | simp [reverse, natDegree_X_pow, reflect_monomial, revAt_le]
    | (rw [reverse, natDegree_X_pow, reflect_monomial, revAt_le le_rfl]; simp)
    | (rw [reverse, natDegree_X_pow, ← C_1, reflect_C_mul_X_pow]; simp)
  rw [h, reverse_add_C, h1]
  simp [natDegree_X_pow]
  try ring

theorem proved : claim := by
  intro p hp n hn
  haveI : Fact p.Prime := ⟨hp⟩
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  have h := cyclotomic_prime_pow_mul_X_pow_sub_one ℤ p m
  have hm : 0 < p ^ m := pow_pos hp.pos m
  have hm' : 0 < p ^ (m+1) := pow_pos hp.pos _
  have h2 := congrArg reverse h
  rw [reverse_mul_of_domain, rev_sub _ hm, rev_sub _ hm', ← h] at h2
  have hne : (X ^ p ^ m - 1 : ℤ[X]) ≠ 0 := by
    simpa using X_pow_sub_C_ne_zero hm (1:ℤ)
  have : (cyclotomic (p ^ (m + 1)) ℤ).reverse * (-(X ^ p ^ m - 1)) = cyclotomic (p ^ (m + 1)) ℤ * (-(X ^ p ^ m - 1)) := by
    rw [h2]; ring
  exact mul_right_cancel₀ (neg_ne_zero.mpr hne) this

end PaperAudit.C04
