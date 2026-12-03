import Mathlib

/-!
Claim C09 — §II, paper lines 51–58.

Verbatim: "Instead of changing the code, we could alternatively change the mapping. Let us use the
code R_u for all subcarriers. However, for the subcarriers in the upper sideband, we use the
mapping φ(s) = π/2 for s = 0, −π/2 for s = 1 (3). For subcarriers in the lower sideband, we use
the mapping −φ(s). Clearly, this gives the same result, as the two codes just differ in the sign
of the symbols fed into the modulator."

Translation: bits and precoding as in C06 (`true` = logical 1). φ is `phi`, with
`phi false = π/2`, `phi true = -π/2`. The R_l codewords are the R_u codewords XOR-ed with an
alternating pattern `alt c j = xor c (j % 2 = 1)`. "Same result" = the modulator input
(phase-shift sequence) for code R_l under mapping φ equals that for code R_u under −φ. Stated for
every bit stream `b` (in particular every R_u codeword) and both alternating patterns.
Deviations from the paper: precoding rule as in C06 (assumptions.md I1).
-/

namespace PaperAudit.C09

/-- Differential precoding: symbol from bits `i` and `i+1`. -/
def precode (b : ℕ → Bool) (i : ℕ) : Bool := xor (b (i + 1)) (b i)

/-- The MSK mapping of eq. (3); `false` is s = 0, `true` is s = 1. -/
noncomputable def phi : Bool → ℝ
  | false => Real.pi / 2
  | true => -(Real.pi / 2)

/-- Alternating pattern turning an R_u codeword into an R_l codeword. -/
def alt (c : Bool) (j : ℕ) : Bool := xor c (decide (j % 2 = 1))

def claim : Prop :=
  ∀ (b : ℕ → Bool) (c : Bool) (i : ℕ),
    phi (precode (fun j => xor (b j) (alt c j)) i) = -phi (precode b i)

end PaperAudit.C09
