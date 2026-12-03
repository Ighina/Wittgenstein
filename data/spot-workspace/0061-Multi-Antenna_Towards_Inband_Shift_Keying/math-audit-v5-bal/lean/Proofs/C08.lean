import Mathlib

/-!
Claim C08 — §II, paper line 45.

Verbatim: "we need to change the repetition code from R_u = {0000…, 1111…} to
R_l = {1010…, 0101…}. After differential precoding, this leads to an all-one sequence of at
least 147 symbols."

Translation: as in C06, bits `b : ℕ → Bool` (`true` = logical 1), precoded symbol
`xor (b (i+1)) (b i)`. A codeword of R_l of length 148 (the length of l. 39) starting at `s` is
alternating: bit `s + j` equals `xor c (j % 2 = 1)` for a starting value `c` (c = true gives
1010…, c = false gives 0101…). Its 147 internal precoded symbols i = s, …, s+146 are all `true`.
Deviations from the paper: precoding rule as in C06 (assumptions.md I1); block length 148 taken
from l. 39.
-/

namespace PaperAudit.C08

/-- Differential precoding: symbol from bits `i` and `i+1`. -/
def precode (b : ℕ → Bool) (i : ℕ) : Bool := xor (b (i + 1)) (b i)

def claim : Prop :=
  ∀ (b : ℕ → Bool) (c : Bool) (s : ℕ),
    (∀ i, s ≤ i → i < s + 148 → b i = xor c (decide ((i - s) % 2 = 1))) →
    ∀ i, s ≤ i → i < s + 147 → precode b i = true

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro b c s h i h1 h2
  unfold precode
  rw [h i h1 (by omega), h (i + 1) (by omega) (by omega)]
  rcases Nat.mod_two_eq_zero_or_one (i - s) with h0 | h0
  · have h3 : (i + 1 - s) % 2 = 1 := by omega
    rw [h0, h3]; cases c <;> decide
  · have h3 : (i + 1 - s) % 2 = 0 := by omega
    rw [h0, h3]; cases c <;> decide

end PaperAudit.C08
