import Mathlib

/-!
Claim C30 — Theorem 3 exponent, paper line 162.

Verbatim: "in time O(n^(2+β/3) log n). Substituting β = 7/3 ... yields the claimed bound."
(claimed bound: O(n^(25/9) log n), l. 160)

Translation: 2 + (7/3)/3 = 25/9.
Deviations from the paper: arithmetic only.
-/

namespace PaperAudit.C30

def claim : Prop :=
  (2 : ℚ) + (7 / 3) / 3 = 25 / 9

end PaperAudit.C30
