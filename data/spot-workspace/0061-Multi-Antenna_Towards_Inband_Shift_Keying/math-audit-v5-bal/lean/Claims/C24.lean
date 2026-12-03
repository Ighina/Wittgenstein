import Mathlib

/-!
Claim C24 — §IV numerical example, paper line 171 (with l. 11 and l. 147).

Verbatim: "The temporal combining gain is 18.1 dB. Note that the temporal combining gain can
slightly exceed 18 dB as T = 70 > N = 64."

Context: l. 11 "Let all data be repeated T times. … Coherent superposition within the receiver
improves the SNR by a factor of T."; l. 147 "we set T = 70".

Translation: the temporal combining gain is the SNR factor T of l. 11, expressed in decibels,
10·log₁₀ T, with T = 70 (l. 147). "is 18.1 dB" is read as: 18.1 is that value rounded to one
decimal, i.e. |10·log₁₀ 70 − 18.1| ≤ 0.05.
Deviations from the paper: "18.1 dB" interpreted with rounding tolerance ±0.05 dB (the most
lenient reading of a one-decimal figure).
-/

namespace PaperAudit.C24

/-- Number of repetitions of the §IV example (l. 147). -/
def T : ℕ := 70

/-- Temporal combining gain in dB: SNR factor T (l. 11), in decibels. -/
noncomputable def gainDB : ℝ := 10 * Real.logb 10 (T : ℝ)

def claim : Prop :=
  |gainDB - 18.1| ≤ 0.05

end PaperAudit.C24
