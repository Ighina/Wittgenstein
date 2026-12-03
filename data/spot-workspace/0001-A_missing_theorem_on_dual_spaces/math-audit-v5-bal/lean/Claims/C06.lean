import Mathlib

/-!
Claim C06 — ℓ₁ complex structure map, §1 Introduction, paper line 35.

Verbatim: "by this criterion (real) ℓ₁ has isomorphic complex structure using
J(α) = (−α₂, α₁, −α₄, α₃, ···)."

Translation: sequences are `ℕ → ℝ`, 0-based, so the paper's α₁, α₂, … are `α 0, α 1, …`.
`J α` at an even index `2k` is `-α (2k+1)` and at an odd index `2k+1` is `α (2k)`.
An element of real ℓ₁ is a sequence with `Summable (fun n => |α n|)`, with norm `∑' n, |α n|`.
The criterion of l. 35 needs J to be a bounded isomorphism of ℓ₁ with J² = −I. The statement
asserts: J maps ℓ₁ into ℓ₁, preserves the ℓ₁ norm (hence is bounded; with J² = −I it is then an
isomorphism, inverse −J), and J ∘ J = −id. Real linearity of J is evident from its definition.
Version 2: revised after the statement audit (v1 asserted only J ∘ J = −id).
Deviations from the paper: none beyond the encoding of ℓ₁ as absolutely summable sequences.
-/

namespace PaperAudit.C06

/-- The paper's map `J(α) = (−α₂, α₁, −α₄, α₃, …)`, 0-based. -/
def J (α : ℕ → ℝ) : ℕ → ℝ := fun n => if n % 2 = 0 then -α (n + 1) else α (n - 1)

def claim : Prop :=
  (∀ α : ℕ → ℝ, J (J α) = -α) ∧
  (∀ α : ℕ → ℝ, Summable (fun n => |α n|) →
      Summable (fun n => |J α n|) ∧ ∑' n, |J α n| = ∑' n, |α n|)

end PaperAudit.C06
