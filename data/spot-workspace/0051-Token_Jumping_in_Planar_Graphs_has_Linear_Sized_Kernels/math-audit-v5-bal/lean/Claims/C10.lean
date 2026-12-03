import Mathlib

/-!
Claim C10 — proof of Claim 2, paper line 31.

Verbatim: "Thus, |C_3| ≤ 2(2|X|) ≤ 4(2k)."

Translation: x = |X| ∈ ℕ; the step 2(2|X|) ≤ 4(2k) uses |X| ≤ 2k (l. 11).
Deviations from the paper: none; |X| ≤ 2k is stated at l. 11.
-/

namespace PaperAudit.C10

def claim : Prop :=
  ∀ x k : ℕ, x ≤ 2 * k → 2 * (2 * x) ≤ 4 * (2 * k)

end PaperAudit.C10
