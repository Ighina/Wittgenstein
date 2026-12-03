import Mathlib

/-!
Claim C98 — Proposition 2.4.1 (ii), numeric bound, §2.4, paper lines 234–238.

Verbatim: "dim_{F_p} A(k)/pA(k) ≤ (1+√(4[k:Q]−7))/2 < 3 by Corollary 2.2.3 and (i)."

Translation: for a CM-field k of degree n = [k:Q] split at p: r_1 = 0, r_2 = n/2, ν = 0, so the
quantity 1 + 8(r_1 + r_2 + ν − 1) of Cor. 2.2.3 equals 4n − 7; by (i), n ≤ 6; n is even and ≥ 2.
The claim: the substitution is right, (1 + √(4n − 7))/2 < 3, and hence a natural number d bounded by
it is ≤ 2. Computations in ℝ.
Deviations from the paper: "n even, 2 ≤ n" is implicit (n = [k:Q] of a CM-field).
-/

namespace PaperAudit.C98

def claim : Prop :=
  ∀ n : ℕ, n % 2 = 0 → 2 ≤ n → n ≤ 6 →
    (1 + 8 * ((0 : ℝ) + (n : ℝ) / 2 + 0 - 1) = 4 * (n : ℝ) - 7) ∧
    (1 + Real.sqrt (4 * (n : ℝ) - 7)) / 2 < 3 ∧
    (∀ d : ℕ, (d : ℝ) ≤ (1 + Real.sqrt (4 * (n : ℝ) - 7)) / 2 → d ≤ 2)

end PaperAudit.C98

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C98.lean): DO NOT EDIT ====

namespace PaperAudit.C98

theorem proved : claim := by
  intro n h2 h3 h6
  have hn : (n : ℝ) ≤ 6 := by exact_mod_cast h6
  have hs : Real.sqrt (4 * (n : ℝ) - 7) < 5 := by
    rw [Real.sqrt_lt' (by norm_num)]
    nlinarith
  have hlt : (1 + Real.sqrt (4 * (n : ℝ) - 7)) / 2 < 3 := by linarith
  refine ⟨by ring, hlt, ?_⟩
  intro d hd
  have : (d : ℝ) < 3 := lt_of_le_of_lt hd hlt
  have : d < 3 := by exact_mod_cast this
  omega

end PaperAudit.C98
