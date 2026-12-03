import Mathlib

/-!
Claim C90 — Proposition 5.3.10, proof of the converse, §5.3, paper lines 930–942.

Verbatim: "there is a class ξ ∈ H⁰(R²π_*ℚ) such that d₂ξ = φ̄. Let h₀ be a class on X with
λ_{h₀} = 1 ... ξ' := (1 + λ_ξ)h̄₀ − ξ. Then λ_{ξ'} = 1 and d₂^φ(ξ') = d₂(ξ') + φ̄ =
(1 + λ_ξ)d₂(h̄₀) − d₂(ξ) + φ̄ = −d₂(ξ) + φ̄ = 0."

Translation: as in C83; h̄₀ comes from H²(X) so d₂(h̄₀) = 0. Hφ = H²(X^φ,ℚ) with restriction
rφ : Hφ → V and ker d₂^φ ⊆ im rφ (l. 887). Claim: λ(ξ') = 1, d₂^φ(ξ') = 0, and ξ' lifts to a class
h ∈ H²(X^φ) restricting non-trivially to smooth fibres (λ(rφ h) ≠ 0), l. 942.
Deviations from the paper: d₂(h̄₀) = 0 is made explicit (h̄₀ is the image of a class on X, so it
lies in ker d₂); ker d₂^φ ⊆ im r^φ is a hypothesis (stated l. 887); λ ℚ-valued as in C83.
-/

namespace PaperAudit.C90

def claim : Prop :=
  ∀ (V W : Type) [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    (d2 d2φ : V →ₗ[ℚ] W) (lam : V →ₗ[ℚ] ℚ) (φbar : W),
    (∀ ξ, d2φ ξ = d2 ξ + lam ξ • φbar) →
    ∀ (Hφ : Type) [AddCommGroup Hφ] [Module ℚ Hφ] (rφ : Hφ →ₗ[ℚ] V),
    LinearMap.ker d2φ ≤ LinearMap.range rφ →
    ∀ ξ h0, d2 ξ = φbar → lam h0 = 1 → d2 h0 = 0 →
      lam ((1 + lam ξ) • h0 - ξ) = 1 ∧ d2φ ((1 + lam ξ) • h0 - ξ) = 0 ∧
      ∃ h : Hφ, rφ h = (1 + lam ξ) • h0 - ξ ∧ lam (rφ h) ≠ 0

end PaperAudit.C90

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C90.lean): DO NOT EDIT ====

namespace PaperAudit.C90

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V W _ _ _ _ d2 d2φ lam φbar h Hφ _ _ rφ hk ξ h0 hξ hl hd
  have hlam : lam ((1 + lam ξ) • h0 - ξ) = 1 := by
    simp [hl]
  have hd2 : d2φ ((1 + lam ξ) • h0 - ξ) = 0 := by
    rw [h, hlam]; simp [hd, hξ]
  refine ⟨hlam, hd2, ?_⟩
  obtain ⟨x, hx⟩ := hk (LinearMap.mem_ker.2 hd2)
  exact ⟨x, hx, by rw [hx, hlam]; exact one_ne_zero⟩

end PaperAudit.C90
