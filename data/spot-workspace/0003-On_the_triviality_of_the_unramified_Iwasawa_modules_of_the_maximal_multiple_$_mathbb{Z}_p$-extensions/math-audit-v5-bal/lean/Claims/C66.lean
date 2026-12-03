import Mathlib

/-!
Claim C66 — Lemma 4.2.2 (i), congruences with the intended reading a², §4.2, lines 881–883.

Verbatim: "|K| ≡ 8(a + b)(a − ab + b^2) … all of a^2 + bc, b^2 − ac and c^2 + ab are congruent to
a − ab + b^2 mod p. Hence a − ab + b^2 ≢ 0 by Lemma 4.1.6, so |K| ≢ 0."

Translation: as C65 but reading the printed "a − ab + b^2" as a^2 − ab + b^2. The final step: if
a + b ≢ 0 and a^2 − ab + b^2 ≢ 0 then |K| ≢ 0 (needs 8 ≢ 0, p odd).
Deviations from the paper: "a" read as "a^2" in "a − ab + b^2" (typo reading).
-/

namespace PaperAudit.C66

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a - b + c = 0 →
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 8 * (a + b) * (a ^ 2 - a * b + b ^ 2) ∧
    a ^ 2 + b * c = a ^ 2 - a * b + b ^ 2 ∧
    b ^ 2 - a * c = a ^ 2 - a * b + b ^ 2 ∧
    c ^ 2 + a * b = a ^ 2 - a * b + b ^ 2 ∧
    (a + b ≠ 0 → a ^ 2 - a * b + b ^ 2 ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) ≠ 0)

end PaperAudit.C66
