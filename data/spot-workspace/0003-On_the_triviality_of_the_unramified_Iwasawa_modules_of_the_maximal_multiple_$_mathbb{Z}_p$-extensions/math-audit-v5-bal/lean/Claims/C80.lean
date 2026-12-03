import Mathlib

/-!
Claim C80 — §4.3, a − c ≢ 0 and b + c ≢ 0, paper lines 1107–1113.

Verbatim: "since a + b ≡ 0, we have a^2 + bc ≡ a(a−c), b^2 − ac ≡ a(a−c), c^2 + ab ≡ (c+a)(c−a). By
Corollary 4.1.6(ii), we obtain a − c ≢ 0, so b + c ≢ 0."

Translation: residues in `ZMod p`, p odd prime. Cor. 4.1.6(ii) supplies "one of the three minors is
non-zero" (a hypothesis here).
Deviations from the paper: none.
-/

namespace PaperAudit.C80

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a + b = 0 →
    a ^ 2 + b * c = a * (a - c) ∧
    b ^ 2 - a * c = a * (a - c) ∧
    c ^ 2 + a * b = (c + a) * (c - a) ∧
    ((a ^ 2 + b * c ≠ 0 ∨ b ^ 2 - a * c ≠ 0 ∨ c ^ 2 + a * b ≠ 0) → a - c ≠ 0 ∧ b + c ≠ 0)

end PaperAudit.C80
