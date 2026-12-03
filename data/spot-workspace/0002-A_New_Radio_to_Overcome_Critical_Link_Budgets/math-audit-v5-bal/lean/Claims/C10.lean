import Mathlib

/-!
Claim C10 — §III.B, paper line 82.

Verbatim: "Note that for any regular PSK constellation A there are only as many possible phase jumps as there are constellation points."

Translation: Regular M-PSK: A = {c·ω^k : k < M}, |c| = 1, ω = exp(2πi/M). Phase jump from a to a' is the ratio a'/a.
Deviations from the paper: none
-/

open scoped Matrix

namespace PaperAudit.C10

/-- Regular `M`-PSK constellation with rotation `c`. -/
noncomputable def psk (M : ℕ) (c : ℂ) : Finset ℂ :=
  (Finset.range M).image (fun k => c * Complex.exp (2 * Real.pi * Complex.I / M) ^ k)

/-- The set of phase jumps `a' / a` between constellation points. -/
noncomputable def jumps (A : Finset ℂ) : Finset ℂ := (A ×ˢ A).image (fun p => p.2 / p.1)

def claim : Prop :=
  ∀ (M : ℕ) (c : ℂ), 0 < M → ‖c‖ = 1 → (jumps (psk M c)).card = (psk M c).card

end PaperAudit.C10
