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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro n a d₁ d₂ h1 h2 h3
  obtain ⟨k, hk⟩ := Int.modEq_iff_dvd.mp h2
  have h4 : (n : ℤ) ∣ 2 := ⟨d₂ - d₁ + 2 * k, by linarith⟩
  have h5 : n ∣ 2 := by exact_mod_cast h4
  have h6 : n ≤ 2 := Nat.le_of_dvd (by norm_num) h5
  have h7 : n = 2 := by
    interval_cases n
    · omega
    · exact absurd rfl h1
    · rfl
  subst h7
  refine ⟨rfl, ?_⟩
  push_cast at h3
  linarith

end PaperAudit.C14
