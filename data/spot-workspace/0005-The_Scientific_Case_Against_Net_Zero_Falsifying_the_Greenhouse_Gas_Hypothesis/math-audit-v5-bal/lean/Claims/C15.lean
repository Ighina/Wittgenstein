import Mathlib

/-!
Claim C15 — human breathing total, paper line 232.

Verbatim: "the average resting adult produces 500g CO₂ per person per day (TOXNET) ... This gives a
baseline of 1.2775Pg per annum" with "7 billion people" earlier on the same line.

Translation: grams per year = 500 × (7 × 10⁹) × 365; 1 Pg = 10¹⁵ g.
Deviations from the paper: 365-day year (implicit).
-/

namespace PaperAudit.C15

def claim : Prop :=
  (500 : ℝ) * (7 * 10 ^ 9) * 365 = 1.2775 * 10 ^ 15

end PaperAudit.C15
