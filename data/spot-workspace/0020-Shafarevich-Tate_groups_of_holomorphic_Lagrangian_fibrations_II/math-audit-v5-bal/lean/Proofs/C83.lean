import Mathlib

/-!
Claim C83 — Corollary 5.3.7, §5.3, paper lines 874–876.

Verbatim: "Then for any φ ∈ Ш' we have d₂^φ = d₂. Proof. For any φ ∈ Ш', we have φ̄ = 0.
Proposition 5.3.6 implies that d₂^φ = d₂."

Translation: V = H⁰(R²π_*ℚ), W = H²(R¹π_*ℚ); d2, d2φ linear; λ : V → ℚ linear (ξ ↦ λ_ξ);
Proposition 5.3.6 as hypothesis: d2φ ξ = d2 ξ + λ_ξ • φ̄. Claim: φ̄ = 0 ⇒ d2φ = d2.
Deviations from the paper: λ_ξ is taken ℚ-valued (it is rational for rational ξ since f_ξ and
f_0 both map Γ_ℚ to R¹π_*ℚ); the geometric input (Prop 5.3.6) is a hypothesis.
-/

namespace PaperAudit.C83

def claim : Prop :=
  ∀ (V W : Type) [AddCommGroup V] [Module ℚ V] [AddCommGroup W] [Module ℚ W]
    (d2 d2φ : V →ₗ[ℚ] W) (lam : V →ₗ[ℚ] ℚ) (φbar : W),
    (∀ ξ, d2φ ξ = d2 ξ + lam ξ • φbar) → φbar = 0 → d2φ = d2

end PaperAudit.C83

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C83.lean): DO NOT EDIT ====

namespace PaperAudit.C83

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V W _ _ _ _ d2 d2φ lam φbar h h0
  ext ξ
  simp [h, h0]

end PaperAudit.C83
