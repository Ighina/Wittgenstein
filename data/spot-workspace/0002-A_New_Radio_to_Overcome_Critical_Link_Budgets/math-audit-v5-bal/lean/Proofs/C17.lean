import Mathlib

/-!
Claim C17 — §V, paper line 154.

Verbatim: "We choose a transmit array with N = 16 antennas and QPSK modulation at a symbol rate of 5 Msymbols/s on each subcarrier resulting in a total data rate of 160 Mbit/s. The corresponding symbol period is 200 ns."

Translation: Rates in Mbit/s and Msym/s; QPSK carries 2 bit/symbol; period in seconds.
Deviations from the paper: none
-/

open scoped Matrix

namespace PaperAudit.C17


def claim : Prop :=
  (16 : ℚ) * 5 * 2 = 160 ∧ (1 : ℚ) / (5 * 10 ^ 6) = 200 / 10 ^ 9

end PaperAudit.C17

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C17.lean): DO NOT EDIT ====

namespace PaperAudit.C17

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  unfold claim; constructor <;> norm_num

end PaperAudit.C17
