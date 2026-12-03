import Mathlib

/-!
Claim C65 — Lemma 4.2.2 (i), congruences AS PRINTED, §4.2, paper line 881.

Verbatim: "Substituting c ≡ b−a in |K|, we obtain |K| ≡ 8(a + b)(a − ab + b^2). On the other hand,
all of a^2 + bc, b^2 − ac and c^2 + ab are congruent to a − ab + b^2 mod p."

Translation: e ≠ 0 means a − b + c ≡ 0 (mod p), i.e. c ≡ b − a. Residues in `ZMod p`, p odd prime.
|K| = 2(a+b)((a+b)^2 + 3c^2) (Lemma 4.1.8). The expression "a − ab + b^2" is formalised exactly as
printed (first term a, not a^2).
Deviations from the paper: none (as-printed reading).
-/

namespace PaperAudit.C65

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p, a - b + c = 0 →
    2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 8 * (a + b) * (a - a * b + b ^ 2) ∧
    a ^ 2 + b * c = a - a * b + b ^ 2 ∧
    b ^ 2 - a * c = a - a * b + b ^ 2 ∧
    c ^ 2 + a * b = a - a * b + b ^ 2

end PaperAudit.C65

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C65.lean): DO NOT EDIT ====

namespace PaperAudit.C65

theorem refuted : ¬ claim := by
  intro h
  have := (@h 5 ⟨by norm_num⟩ (by norm_num) 2 0 3 (by decide)).1
  revert this
  decide

end PaperAudit.C65
