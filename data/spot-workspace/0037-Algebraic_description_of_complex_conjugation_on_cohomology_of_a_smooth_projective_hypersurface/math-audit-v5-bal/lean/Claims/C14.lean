import Mathlib

/-!
Claim C14 — §2.2, paper line 180.

Verbatim: "In this case, the intersection pairing ... is skew-symmetric and non-degenerate.
Thus \(\mu\) is an even number \(2g\) for some positive integer \(g\)."

Translation: n = 2m+2 (m ≥ 0, l. 180), e > 1 (l. 178); μ is the explicit expression of l. 175
in ℚ. Claim: μ = 2g for some natural g with 0 < g.
Deviations from the paper: none (μ is taken from the paper's formula l. 175 rather than as a
Betti number; C12 records that formula separately).
-/

namespace PaperAudit.C14

/-- μ from l. 175. -/
def mu (n e : ℕ) : ℚ := ((e : ℚ) - 1) / e * (((e : ℚ) - 1) ^ n + (-1) ^ (n + 1))

def claim : Prop :=
  ∀ (m e : ℕ), 1 < e → ∃ g : ℕ, 0 < g ∧ mu (2 * m + 2) e = 2 * g

end PaperAudit.C14
