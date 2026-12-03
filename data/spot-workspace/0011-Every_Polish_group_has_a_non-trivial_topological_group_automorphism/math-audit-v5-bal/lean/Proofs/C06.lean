import Mathlib

/-!
Claim C06 — §2, paper line 44.

Verbatim: "Such general linear group GL_n(Z_2) has order (2^n-1)(2^n-2)⋯(2^n-2^{n-1})."

Translation: `Nat.card (GL (Fin n) (ZMod 2)) = ∏ i ∈ range n, (2^n - 2^i)`. ℕ subtraction is
not truncated here since `2^i ≤ 2^n` for `i < n`.
Deviations from the paper: none (n ranges over all naturals; n = 0 gives the empty product 1).
-/

namespace PaperAudit.C06

def claim : Prop :=
  ∀ n : ℕ, Nat.card (GL (Fin n) (ZMod 2)) = ∏ i ∈ Finset.range n, (2 ^ n - 2 ^ i)

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

theorem proved : claim := by
  intro n
  rw [Matrix.card_GL_field]
  simp [Finset.prod_range, ZMod.card]

end PaperAudit.C06
