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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro p _ c n hnc
  obtain ⟨k, rfl⟩ : ∃ k, c = k + 1 := ⟨c - 1, by omega⟩
  have hnk : n ≤ k := by omega
  set f : ℤ_[p][X] := (cyclotomic (p ^ (k + 1)) ℤ_[p]).comp (X + 1) with hfdef
  set g : ℤ_[p][X] := (X + 1 : ℤ_[p][X]) ^ (p ^ n) - 1 with hgdef
  set I : Ideal ℤ_[p][X] := Ideal.span {f, g} with hI
  have hf0 : Ideal.Quotient.mk I f = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.2 (Ideal.subset_span (by simp))
  have hg0 : Ideal.Quotient.mk I g = 0 :=
    Ideal.Quotient.eq_zero_iff_mem.2 (Ideal.subset_span (by simp))
  have hg1 : (Ideal.Quotient.mk I (X + 1)) ^ (p ^ n) = 1 := by
    have := hg0
    rw [hgdef, map_sub, map_pow, map_one, sub_eq_zero] at this
    exact this
  have hk1 : (Ideal.Quotient.mk I (X + 1)) ^ (p ^ k) = 1 := by
    have : p ^ k = p ^ n * p ^ (k - n) := by rw [← pow_add]; congr 1; omega
    rw [this, pow_mul, hg1, one_pow]
  have hpQ : ((p : ℕ) : ℤ_[p][X] ⧸ I) = 0 := by
    have hfs : f = ∑ i ∈ Finset.range p, ((X + 1 : ℤ_[p][X]) ^ (p ^ k)) ^ i := by
      rw [hfdef, cyclotomic_prime_pow_eq_geom_sum (Fact.out : p.Prime)]
      have key := map_sum (compRingHom (X + 1 : ℤ_[p][X])) (fun i => ((X : ℤ_[p][X]) ^ p ^ k) ^ i)
        (Finset.range p)
      simpa [coe_compRingHom_apply, pow_comp] using key
    have := hf0
    rw [hfs, map_sum] at this
    simp only [map_pow, hk1, one_pow, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
      mul_one] at this
    exact this
  have hp0 : algebraMap ℤ_[p] (ℤ_[p][X] ⧸ I) (p : ℤ_[p]) = 0 := by
    rw [map_natCast]; exact hpQ
  have hfin : Finite (ℤ_[p] ⧸ Ideal.span {(p : ℤ_[p])}) := by
    rw [← PadicInt.maximalIdeal_eq_span_p]
    exact Finite.of_equiv (ZMod p) PadicInt.residueField.toEquiv.symm
  have hmon : f.Monic := by
    have h1 : (X + 1 : ℤ_[p][X]) = X + C 1 := by simp
    have hm : (X + 1 : ℤ_[p][X]).Monic := by rw [h1]; exact monic_X_add_C 1
    refine (cyclotomic.monic _ _).comp hm ?_
    rw [h1, natDegree_X_add_C]; exact one_ne_zero
  have hle : Ideal.span {f} ≤ I := by
    rw [Ideal.span_le]; intro x hx; rw [Set.mem_singleton_iff] at hx; subst hx
    exact Ideal.subset_span (by simp)
  haveI : Module.Finite ℤ_[p] (ℤ_[p][X] ⧸ Ideal.span {f}) := hmon.finite_quotient
  have hsurj : Function.Surjective (Ideal.Quotient.factorₐ ℤ_[p] hle) := by
    intro x
    obtain ⟨y, rfl⟩ := Ideal.Quotient.mk_surjective x
    exact ⟨Ideal.Quotient.mk _ y, rfl⟩
  haveI : Module.Finite ℤ_[p] (ℤ_[p][X] ⧸ I) :=
    Module.Finite.of_surjective (Ideal.Quotient.factorₐ ℤ_[p] hle).toLinearMap hsurj
  have hT : Module.IsTorsionBySet ℤ_[p] (ℤ_[p][X] ⧸ I) (Ideal.span {(p : ℤ_[p])} : Ideal ℤ_[p]) := by
    intro x a
    obtain ⟨b, hb⟩ := Ideal.mem_span_singleton'.1 a.2
    rw [← hb]
    refine (Algebra.smul_def (A := ℤ_[p][X] ⧸ I) (b * (p : ℤ_[p])) x).trans ?_
    rw [map_mul, hp0]
    simp
  letI := hT.module
  haveI : Module.Finite (ℤ_[p] ⧸ Ideal.span {(p : ℤ_[p])}) (ℤ_[p][X] ⧸ I) :=
    Module.Finite.of_restrictScalars_finite ℤ_[p] _ _
  exact Module.finite_of_finite (ℤ_[p] ⧸ Ideal.span {(p : ℤ_[p])})

end PaperAudit.C27
