import Mathlib

/-!
Claim C07 — l. 131.

Verbatim: "Clearly, c ∈ ℤ if and only if l divides k^2 - k = k(k-1)."

Translation: c ∈ ℤ rendered as existence of an integer c with (la+k)(lb+k) = lc+k; for all integers a, b and l ≠ 0. Deviations: none.
-/

namespace PaperAudit.C07


def claim : Prop :=
  ∀ (l k a b : ℤ), l ≠ 0 →
    ((∃ c : ℤ, (l * a + k) * (l * b + k) = l * c + k) ↔ l ∣ k * (k - 1))

end PaperAudit.C07
