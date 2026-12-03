import Mathlib

/-!
Claim C56 — Proposition 4.7.1, proof step, §4.7, paper line 567.

Verbatim: "a real subspace of a complex vector space which is Lagrangian with respect to a
holomorphic symplectic form is complex."

Translation: V a finite-dimensional ℂ-vector space; ω : V × V → ℂ ℂ-bilinear, alternating
(ω v v = 0) and non-degenerate (a symplectic form). L a real subspace (ℝ-submodule via
restriction of scalars) that is Lagrangian: ω vanishes on L × L and dim_ℝ L = dim_ℂ V (half of
dim_ℝ V). Claim: L is closed under multiplication by i, i.e. is a complex subspace.
Deviations from the paper: none.
-/

namespace PaperAudit.C56

def claim : Prop :=
  ∀ (V : Type) [AddCommGroup V] [Module ℂ V] [FiniteDimensional ℂ V]
    (ω : V →ₗ[ℂ] V →ₗ[ℂ] ℂ),
    (∀ v, ω v v = 0) → (∀ v, (∀ w, ω v w = 0) → v = 0) →
    ∀ (L : Submodule ℝ V), (∀ u ∈ L, ∀ v ∈ L, ω u v = 0) →
      Module.finrank ℝ L = Module.finrank ℂ V →
      ∀ v ∈ L, (Complex.I • v) ∈ L

end PaperAudit.C56

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C56.lean): DO NOT EDIT ====

namespace PaperAudit.C56

theorem proved : claim := by
  intro V _ _ _ ω halt hnd L hL hdim v hv
  have hsc : ∀ (c : ℝ) (u : V), c • u = (c : ℂ) • u := fun c u => (Complex.coe_smul c u).symm
  let B : LinearMap.BilinForm ℝ V :=
    LinearMap.mk₂ ℝ (fun u w => (ω u w).re)
      (by intros; simp) (by
        intro c m n
        simp only [hsc, map_smul, LinearMap.smul_apply, smul_eq_mul, Complex.mul_re,
          Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero])
      (by intros; simp) (by
        intro c m n
        simp only [hsc, map_smul, smul_eq_mul, Complex.mul_re,
          Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero])
  have hB : ∀ x y, B x y = (ω x y).re := fun x y => rfl
  have hanti : ∀ u w, ω u w = - ω w u := by
    intro u w
    have h := halt (u + w)
    simp only [map_add, LinearMap.add_apply, halt] at h
    linear_combination h
  have hI : ∀ x w, (ω x (Complex.I • w)).re = - (ω x w).im := by
    intro x w; simp
  have hrefl : B.IsRefl := by
    intro x y h
    rw [hB] at h ⊢; rw [hanti y x]; simpa using h
  have hndB : B.Nondegenerate := by
    constructor
    · intro x hx
      apply hnd
      intro w
      apply Complex.ext
      · simpa [hB] using hx w
      · have := hx (Complex.I • w)
        rw [hB, hI] at this
        simpa using this
    · intro y hy
      apply hnd
      intro w
      apply Complex.ext
      · have := hy w
        rw [hB, hanti w y] at this
        simpa using this
      · have := hy (Complex.I • w)
        rw [hB, hanti _ y] at this
        simp at this
        simpa using this
  have hfin : FiniteDimensional ℝ V := Module.Finite.trans ℂ V
  have hrank : Module.finrank ℝ V = 2 * Module.finrank ℂ V := by
    rw [← Module.finrank_mul_finrank ℝ ℂ V, Complex.finrank_real_complex]
  have horth := LinearMap.BilinForm.finrank_orthogonal hndB L
  have hle : L ≤ B.orthogonal L := by
    intro u hu x hx
    show B x u = 0
    rw [hB]; have := hL x hx u hu; rw [this]; simp
  have heq : L = B.orthogonal L :=
    Submodule.eq_of_le_of_finrank_eq hle (by rw [horth]; omega)
  have hmem : Complex.I • v ∈ B.orthogonal L := by
    intro x hx
    show B x (Complex.I • v) = 0
    rw [hB]
    have := hL x hx v hv
    simp [this]
  rwa [← heq] at hmem

end PaperAudit.C56
