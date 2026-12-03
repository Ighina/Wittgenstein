import Mathlib

/-!
Claim C06 — Lemma 1 (positive definiteness of the trivial extension, via
[13, Theorem 32.43(a)]), paper lines 84–86.

Verbatim: "It is positive definite by [13, Theorem 32.43(a)]."

Translation: positive definite as at l. 58–62 (complex coefficients, ℂ's partial order);
φ : H → ℝ is real-valued as in the class 𝒢 (l. 17), viewed in ℂ. H is an additive subgroup
of the additive commutative group G (the paper's H is open; positive definiteness is
purely algebraic, so no topology is needed for this part).
Deviations from the paper: openness of H dropped (not used by this property; the claim
is therefore at least as strong as the paper's).
-/

namespace PaperAudit.C06

open ComplexOrder in
/-- Positive definiteness, paper l. 58–62 (ℂ ordered by `ComplexOrder`). -/
def PosDef {G : Type} [AddCommGroup G] (f : G → ℂ) : Prop :=
  ∀ (n : ℕ) (c : Fin n → ℂ) (x : Fin n → G),
    (0 : ℂ) ≤ ∑ i, ∑ j, c i * (starRingEnd ℂ) (c j) * f (x i - x j)

open Classical in
/-- Trivial extension, paper l. 74–82. -/
noncomputable def trivExt {G : Type} [AddCommGroup G] (H : AddSubgroup G) (φ : H → ℝ) :
    G → ℝ :=
  fun g => if h : g ∈ H then φ ⟨g, h⟩ else 0

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] (H : AddSubgroup G) (φ : H → ℝ),
    PosDef (fun x : H => (φ x : ℂ)) → PosDef (fun g : G => (trivExt H φ g : ℂ))

end PaperAudit.C06
