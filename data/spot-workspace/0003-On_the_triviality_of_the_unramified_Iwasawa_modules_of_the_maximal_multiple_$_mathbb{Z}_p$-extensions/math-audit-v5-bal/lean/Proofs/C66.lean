import Mathlib

/-!
Claim C66 — Lemma 4.2.2 (i), congruences with the intended reading a², §4.2, lines 881–883.

Verbatim: "|K| ≡ 8(a + b)(a − ab + b^2) … all of a^2 + bc, b^2 − ac and c^2 + ab are congruent to
a − ab + b^2 mod p. Hence a − ab + b^2 ≢ 0 by Lemma 4.1.6, so |K| ≢ 0."

Translation: as C65 but reading the printed "a − ab + b^2" as a^2 − ab + b^2. The final step: if
a + b ≢ 0 and a^2 − ab + b^2 ≢ 0 then |K| ≢ 0 (needs 8 ≢ 0, p odd).
Deviations from the paper: "a" read as "a^2" in "a − ab + b^2" (typo reading).
-/

namespace PaperAudit.C66

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a - b + c = 0 →
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 8 * (a + b) * (a ^ 2 - a * b + b ^ 2) ∧
    a ^ 2 + b * c = a ^ 2 - a * b + b ^ 2 ∧
    b ^ 2 - a * c = a ^ 2 - a * b + b ^ 2 ∧
    c ^ 2 + a * b = a ^ 2 - a * b + b ^ 2 ∧
    (a + b ≠ 0 → a ^ 2 - a * b + b ^ 2 ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) ≠ 0)

end PaperAudit.C66

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C66.lean): DO NOT EDIT ====

namespace PaperAudit.C66

theorem proved : claim := by
  intro p _ hp a b c h
  have hc : c = b - a := by linear_combination h
  subst hc
  have h8 : (8 : ZMod p) ≠ 0 := by
    have h2 : (2 : ZMod p) ≠ 0 := by
      intro h0
      have : ((2 : ℕ) : ZMod p) = 0 := by exact_mod_cast h0
      rw [ZMod.natCast_eq_zero_iff] at this
      have := (Nat.prime_dvd_prime_iff_eq (Fact.out) Nat.prime_two).mp this
      exact hp this
    have : (8 : ZMod p) = 2 * 2 * 2 := by norm_num
    rw [this]
    exact mul_ne_zero (mul_ne_zero h2 h2) h2
  have key : 2 * (a + b) * ((a + b) ^ 2 + 3 * (b - a) ^ 2) = 8 * (a + b) * (a ^ 2 - a * b + b ^ 2) := by ring
  refine ⟨key, by ring, by ring, by ring, ?_⟩
  intro h1 h2
  rw [key]
  exact mul_ne_zero (mul_ne_zero h8 h1) h2

end PaperAudit.C66
