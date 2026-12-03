import Mathlib

/-!
Claim C90 — Lemma 4.4.2, §4.4, paper lines 1181–1203.

Verbatim: "(i) All of a, b, c are not congruent to 0. (ii) a + b + c ≢ 0, a + b − c ≢ 0."
under "one of a, b, c is not congruent to 0 and a^2 + bc ≡ b^2 − ac ≡ c^2 + ab ≡ 0" (l. 1181–1183).

Translation: residues in `ZMod p`, p odd prime. "All of a, b, c are not congruent to 0" is read as
"none of a, b, c is ≡ 0" (as the proof shows).
Deviations from the paper: none.
-/

namespace PaperAudit.C90

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    ¬ (a = 0 ∧ b = 0 ∧ c = 0) →
    a ^ 2 + b * c = 0 → b ^ 2 - a * c = 0 → c ^ 2 + a * b = 0 →
    (a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0) ∧ (a + b + c ≠ 0 ∧ a + b - c ≠ 0)

end PaperAudit.C90
