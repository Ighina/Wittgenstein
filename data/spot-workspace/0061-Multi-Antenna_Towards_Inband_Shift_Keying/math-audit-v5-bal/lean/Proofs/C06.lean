import Mathlib

/-!
Claim C06 — §II, paper line 39.

Verbatim: "This is as GSM uses differential precoding. Thus, a sequence of 148 1-bits is first
converted into a sequence of at least 147 0-symbols before it is fed into the modulator."

Translation: a bit stream is `b : ℕ → Bool` (`true` = logical 1). GSM differential precoding
produces the symbol `xor (b (i+1)) (b i)` from consecutive bits i, i+1 (`precode b i`). A block of
148 consecutive 1-bits starting at position `s` (bits s, …, s+147) yields 147 consecutive
0-symbols `precode b i = false` for i = s, …, s+146 (the symbol at the block start also depends on
the preceding bit, hence "at least").
Deviations from the paper: the precoding rule dᵢ = bᵢ ⊕ bᵢ₋₁ is not written in the paper; it is
the GSM convention the paper refers to (assumptions.md I1).
-/

namespace PaperAudit.C06

/-- Differential precoding: symbol from bits `i` and `i+1`. -/
def precode (b : ℕ → Bool) (i : ℕ) : Bool := xor (b (i + 1)) (b i)

def claim : Prop :=
  ∀ (b : ℕ → Bool) (s : ℕ),
    (∀ i, s ≤ i → i < s + 148 → b i = true) →
    ∀ i, s ≤ i → i < s + 147 → precode b i = false

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro b s h i h1 h2
  unfold precode
  rw [h i h1 (by omega), h (i + 1) (by omega) (by omega)]
  rfl

end PaperAudit.C06
