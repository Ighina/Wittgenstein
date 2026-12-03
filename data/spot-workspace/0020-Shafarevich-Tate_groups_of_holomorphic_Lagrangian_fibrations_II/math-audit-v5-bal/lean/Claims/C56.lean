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
