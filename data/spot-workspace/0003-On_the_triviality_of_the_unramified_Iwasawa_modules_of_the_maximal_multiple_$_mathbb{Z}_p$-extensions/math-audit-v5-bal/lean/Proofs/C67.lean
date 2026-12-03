import Mathlib

/-!
Claim C67 — Lemma 4.2.2 (ii), congruences, §4.2, paper lines 884–888.

Verbatim: "If c ≡ 0, then |K| ≡ 2(a+b)^3 ≢ 0, since a + b ≢ 0. Suppose that c ≢ 0, then substituting
a^2 ≡ −bc−(c^2 + ab) and b^2 ≡ ac−(c^2+ab) in |K|, we obtain |K| ≡ 2(a+b) c(a−b+c). Since
a−b+c ≢ 0 and a+b ≢ 0, we obtain |K| ≢ 0"

Translation: residues in `ZMod p`, p odd prime; hypotheses (a^2+bc)+(c^2+ab) ≡ 0 and
(b^2−ac)+(c^2+ab) ≡ 0 (l. 879); |K| = 2(a+b)((a+b)^2+3c^2).
Version 2: revised after the statement audit (the c ≢ 0 case premise is now explicit).
Deviations from the paper: none.
-/

namespace PaperAudit.C67

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    (a ^ 2 + b * c) + (c ^ 2 + a * b) = 0 → (b ^ 2 - a * c) + (c ^ 2 + a * b) = 0 →
    (c = 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 2 * (a + b) ^ 3) ∧
    (c ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) = 2 * (a + b) * c * (a - b + c)) ∧
    (a - b + c ≠ 0 → a + b ≠ 0 → 2 * (a + b) * ((a + b) ^ 2 + 3 * c ^ 2) ≠ 0)

end PaperAudit.C67

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C67.lean): DO NOT EDIT ====

namespace PaperAudit.C67

theorem proved : claim := by
  intro p hp h2 a b c h1 h2'
  haveI : Fact p.Prime := hp
  have hfac : (a + b) * (a - b + c) = 0 := by linear_combination h1 - h2'
  refine ⟨?_, ?_, ?_⟩
  · intro hc; subst hc; ring
  · intro _; linear_combination 2 * (a + b) * (h1 + h2')
  · intro hx hy
    exact absurd hfac (mul_ne_zero hy hx)

end PaperAudit.C67
