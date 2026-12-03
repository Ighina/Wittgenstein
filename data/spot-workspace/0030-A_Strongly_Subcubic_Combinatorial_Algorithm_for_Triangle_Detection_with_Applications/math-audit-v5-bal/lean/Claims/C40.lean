import Mathlib

/-!
Claim C40 — 2^{7/9} < 1.715, Theorem 5, paper line 202.

Verbatim: "in O*(2^{7n/9}) = O(1.715^n) time"

Translation: O*(2^{7n/9}) ⊆ O(1.715^n) requires 2^{7/9} < 1.715 (strict, to absorb the
poly(n) factor). Stated as `(2 : ℝ) ^ ((7 : ℝ) / 9) < 1.715`.
Deviations from the paper: none.
-/

namespace PaperAudit.C40

def claim : Prop :=
  (2 : ℝ) ^ ((7 : ℝ) / 9) < 1.715

end PaperAudit.C40
