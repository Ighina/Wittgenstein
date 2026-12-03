import Mathlib

/-!
Claim C25 — Corollary 2.2.8, proof step, §2.2.5, paper line 292.

Verbatim: "The subgroup of torsion elements of this group is p(H²(X,ℚ))/p(H²(X,ℤ))."
("this group" = H^{0,2}(X)/p(H²(X,ℤ)), H^{0,2}(X) ≅ ℂ.)

Translation: Λ = p(H²(X,ℤ)) is an additive subgroup of ℂ ≅ H^{0,2}(X); p(H²(X,ℚ)) is the
ℚ-span of Λ (p is linear). The class of x is torsion in ℂ/Λ iff m·x ∈ Λ for some m > 0.
Claim: x + Λ is torsion ⇔ x ∈ span_ℚ Λ.
Deviations from the paper: none.
-/

namespace PaperAudit.C25

def claim : Prop :=
  ∀ (Λ : AddSubgroup ℂ) (x : ℂ),
    (∃ m : ℕ, 0 < m ∧ (m : ℂ) * x ∈ Λ) ↔ x ∈ Submodule.span ℚ (Λ : Set ℂ)

end PaperAudit.C25
