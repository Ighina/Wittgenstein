import Mathlib

/-!
Claim C79 — Remark 4.3.2, §4.3, paper lines 1099–1105.

Verbatim: "assume that p = 3, A(k) is cyclic and a + b ≡ 0. Then, by Corollary 4.1.6(ii), we have
0 ≡ |A| ≡ (c−a)^3 ≡ c−a. From this, we obtain a^2 + bc ≡ b^2 − ac ≡ c^2 + ab ≡ 0."

Translation: residues in `ZMod 3`; |A| = (a−b+c)((a^2+bc)+(b^2−ac)+(c^2+ab)) (l. 689).
The claim: if a + b = 0 then |A| = (c−a)^3 = c − a, and c − a = 0 forces the three minors to vanish.
Deviations from the paper: none.
-/

namespace PaperAudit.C79

def claim : Prop :=
  ∀ a b c : ZMod 3, a + b = 0 →
    (a - b + c) * ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b)) = (c - a) ^ 3 ∧
    (c - a) ^ 3 = c - a ∧
    (c - a = 0 → a ^ 2 + b * c = 0 ∧ b ^ 2 - a * c = 0 ∧ c ^ 2 + a * b = 0)

end PaperAudit.C79

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C79.lean): DO NOT EDIT ====

namespace PaperAudit.C79

theorem proved : claim := by
  unfold claim
  decide

end PaperAudit.C79
