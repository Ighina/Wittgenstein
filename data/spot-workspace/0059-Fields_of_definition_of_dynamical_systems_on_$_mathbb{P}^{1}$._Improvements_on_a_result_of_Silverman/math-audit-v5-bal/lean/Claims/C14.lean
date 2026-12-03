import Mathlib

/-!
Claim C14 — proof of Theorem 2, §2, paper line 157.

Verbatim: "Recall that we are assuming that 𝒜_φ is non-trivial, or equivalently n ≠ 1.
Since a ≡ 1 (mod n) and 2a + n deg q₁ − n deg q₂ = 0, the only possibility is n = 2.
Hence, we get the equality a = deg q₂ − deg q₁"

Translation: n ∈ ℕ is the order of 𝒜_φ; a ∈ ℤ (l. 137); d₁ = deg q₁, d₂ = deg q₂ are
rendered as integers so that the equation of l. 150 is read in ℤ.
Deviations from the paper: none (n ≥ 1 is not needed: n = 0 makes the hypotheses
inconsistent).
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ (n : ℕ) (a d₁ d₂ : ℤ),
    n ≠ 1 → a ≡ 1 [ZMOD (n : ℤ)] → 2 * a + (n : ℤ) * d₁ - (n : ℤ) * d₂ = 0 →
      n = 2 ∧ a = d₂ - d₁

end PaperAudit.C14
