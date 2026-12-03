import Mathlib

/-!
Claim C28 — §3.11, paper line 308.

Verbatim: "The smallest (a, b) satisfying both these conditions is (a, b) = (11, 1), which makes
the local system V_{11,1} the unique local system of weight ≤ 12 for which there is an ambiguity."
The conditions are "s_{a-b+2} > 0 and s_{a+b+4} > 0", for λ = (a,b) even with a > b (l. 308).

Translation: the weight of V_{a,b} is a+b; λ even is `Even (a + b)`; s_k is `cuspDim`
(classical formula). The claim: for b < a, a+b ≤ 12, a+b even, both conditions hold iff
(a,b) = (11,1). (This gives both "smallest" and "unique of weight ≤ 12".)
Deviations from the paper: none beyond rendering s_k by its dimension formula.
-/

namespace PaperAudit.C28

/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12

def claim : Prop :=
  ∀ a b : ℕ, b < a → a + b ≤ 12 → Even (a + b) →
    ((0 < cuspDim (a - b + 2) ∧ 0 < cuspDim (a + b + 4)) ↔ (a = 11 ∧ b = 1))

end PaperAudit.C28

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C28.lean): DO NOT EDIT ====

namespace PaperAudit.C28

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro a b hba hab hev
  have ha : a ≤ 12 := by omega
  have hb : b ≤ 12 := by omega
  interval_cases a <;> interval_cases b <;> simp_all [cuspDim, Nat.even_iff] <;> omega

end PaperAudit.C28
