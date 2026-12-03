import Mathlib

/-!
Claim C11 — §III.B, paper lines 82–99.

Verbatim: "If we allow the discrete waveform f_{b,n} to depend on the data symbols of blocks b−1, b, and b+1 … d ∈ {1, …, |A|²}"

Translation: The waveform depends on the pair of phase jumps (b−1→b, b→b+1); the number of such pairs is |jumps A|², claimed to equal |A|².
Deviations from the paper: Dependence only through the two phase jumps (implicit, l. 82).
-/

open scoped Matrix

namespace PaperAudit.C11

/-- Regular `M`-PSK constellation with rotation `c`. -/
noncomputable def psk (M : ℕ) (c : ℂ) : Finset ℂ :=
  (Finset.range M).image (fun k => c * Complex.exp (2 * Real.pi * Complex.I / M) ^ k)

/-- The set of phase jumps `a' / a` between constellation points. -/
noncomputable def jumps (A : Finset ℂ) : Finset ℂ := (A ×ˢ A).image (fun p => p.2 / p.1)

def claim : Prop :=
  ∀ (M : ℕ) (c : ℂ), 0 < M → ‖c‖ = 1 →
    (jumps (psk M c) ×ˢ jumps (psk M c)).card = (psk M c).card ^ 2

end PaperAudit.C11
