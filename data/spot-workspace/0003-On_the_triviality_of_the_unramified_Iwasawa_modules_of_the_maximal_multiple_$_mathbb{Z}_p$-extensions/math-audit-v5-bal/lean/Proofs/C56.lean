import Mathlib

/-!
Claim C56 — Lemma 4.1.7, determinant identities, §4.1, paper lines 751–759.

Verbatim: "det [[a, c], [−b−c, a+b]] = (a² + bc) + (c² + ab) ≠ 0" and, for
⟨γ, x, y^b z^c, y^{a−c} z^{a+b}⟩, "(b² − ac) + (c² + ab) ≠ 0".

Translation: the two 2×2 determinants equal the stated expressions (a, b, c ∈ Z_p). The second
determinant is that of the exponent matrix [[b, c], [a−c, a+b]] of y^b z^c and y^{a−c} z^{a+b}.
Deviations from the paper: the "≠ 0" parts are the lemma's conclusion (from [7]), reviewed
informally (C55), not part of this identity.
-/

namespace PaperAudit.C56

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    Matrix.det !![a, c; -b - c, a + b] = (a ^ 2 + b * c) + (c ^ 2 + a * b) ∧
    Matrix.det !![b, c; a - c, a + b] = (b ^ 2 - a * c) + (c ^ 2 + a * b)

end PaperAudit.C56

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C56.lean): DO NOT EDIT ====

namespace PaperAudit.C56

theorem proved : claim := by
  intro p _ a b c
  constructor <;> (rw [Matrix.det_fin_two]; simp; ring)

end PaperAudit.C56
