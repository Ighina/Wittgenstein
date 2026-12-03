import Mathlib

/-!
Claim C27 — proof of Proposition 4.6, radius condition, §4.3, paper line 447.

Verbatim: "is equivalent to $|A| < |2D| = 2^d |D|$"

Translation: α = β = ρ_D (radius of D*), γ = ρ_A (radius of A*), |D| = ω ρ_D^d, |A| = ω ρ_A^d
with ω = ω_d > 0 (l. 118). The claim: (|α - β| < γ < α + β) ↔ |A| < 2^d |D|.
Deviations from the paper: `1 ≤ d` (implicit: ℝ^d, d ≥ 1); radii positive (sets of positive
measure, Theorem 3.1).
-/

namespace PaperAudit.C27

def claim : Prop :=
  ∀ (d : ℕ) (ω ρD ρA : ℝ), 1 ≤ d → 0 < ω → 0 < ρD → 0 < ρA →
    ((|ρD - ρD| < ρA ∧ ρA < ρD + ρD) ↔ ω * ρA ^ d < 2 ^ d * (ω * ρD ^ d))

end PaperAudit.C27

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

theorem proved : claim := by
  intro d ω ρD ρA hd hω hD hA
  have h0 : |ρD - ρD| = 0 := by simp
  have hd0 : d ≠ 0 := by omega
  have key : ρA ^ d < (2 * ρD) ^ d ↔ ρA < 2 * ρD :=
    pow_lt_pow_iff_left₀ hA.le (by linarith) hd0
  rw [mul_pow] at key
  rw [h0]
  have e : ω * ρA ^ d < 2 ^ d * (ω * ρD ^ d) ↔ ρA ^ d < 2 ^ d * ρD ^ d := by
    rw [show 2 ^ d * (ω * ρD ^ d) = ω * (2 ^ d * ρD ^ d) by ring]
    exact mul_lt_mul_iff_right₀ hω
  rw [e, key]
  constructor
  · rintro ⟨_, h2⟩; linarith
  · intro h; exact ⟨hA, by linarith⟩

end PaperAudit.C27
