import Mathlib

/-!
Claim C52 — Corollary 4.1.6, determinant identity, §4.1, paper lines 689 and 741–745.

Verbatim: "|A| := (a − b + c)((a² + bc) + (b² − ac) + (c² + ab))" … "Put A := [[a, b, c], [−c, a, b],
[−b, −c, a]]. Then the determinant of A coincides with |A|."

Translation: a, b, c ∈ Z_p (`ℤ_[p]`).
Deviations from the paper: none.
-/

namespace PaperAudit.C52

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    Matrix.det !![a, b, c; -c, a, b; -b, -c, a] =
      (a - b + c) * ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b))

end PaperAudit.C52

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C52.lean): DO NOT EDIT ====

namespace PaperAudit.C52

theorem proved : claim := by
  intro p _ a b c
  rw [Matrix.det_fin_three]
  simp
  ring

end PaperAudit.C52
