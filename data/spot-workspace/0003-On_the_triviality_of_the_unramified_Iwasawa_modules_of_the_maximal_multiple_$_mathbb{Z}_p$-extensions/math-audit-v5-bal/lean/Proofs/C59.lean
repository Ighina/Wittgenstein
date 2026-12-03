import Mathlib

/-!
Claim C59 — Lemma 4.1.8 proof, determinant of the 3×3 block, §4.1, paper lines 832–838.

Verbatim: "−det [[a+b−c, 0, −a−b−c], [a+b+c, a+b−c, 0], [0, a+b+c, −a−b+c]] = (a+b+c)^3 + (a+b−c)^3"

Translation: a, b, c ∈ Z_p. (The trailing "≡ 0 (mod p)" at l. 838 is a different matter, reviewed
informally.)
Deviations from the paper: none.
-/

namespace PaperAudit.C59

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    -Matrix.det !![a + b - c, 0, -a - b - c; a + b + c, a + b - c, 0; 0, a + b + c, -a - b + c] =
      (a + b + c) ^ 3 + (a + b - c) ^ 3

end PaperAudit.C59

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C59.lean): DO NOT EDIT ====

namespace PaperAudit.C59

theorem proved : claim := by
  intro p _ a b c
  rw [Matrix.det_fin_three]
  simp
  ring

end PaperAudit.C59
