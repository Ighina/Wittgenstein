import Mathlib

/-!
Claim C20 — §V, paper lines 182–194.

Verbatim: "We choose a transmit array with N = 32 antennas and QPSK modulation at a symbol rate of 2 Msymbols/s on each subcarrier resulting in a total data rate of 128 Mbit/s. This corresponds to a symbol period of 500 ns. … We set T = 46, which results in a subcarrier spacing of 2.88 MHz."

Translation: As C17/C18: rate in Mbit/s, period in s, spacing (T / period) / N in MHz, rounded to two decimals.
Deviations from the paper: Spacing formula implicit (eq. (7)).
-/

open scoped Matrix

namespace PaperAudit.C20


def claim : Prop :=
  (32 : ℚ) * 2 * 2 = 128 ∧ (1 : ℚ) / (2 * 10 ^ 6) = 500 / 10 ^ 9 ∧
    |((46 : ℚ) / (500 / 10 ^ 9)) / 32 / 10 ^ 6 - 288 / 100| ≤ 5 / 1000

end PaperAudit.C20
