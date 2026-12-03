import Mathlib

/-!
Claim C23 — proof of Claim 6, paper lines 87–89.

Verbatim: "< 4|\mathcal{P}| + 2k < 12|X| + 2k < 24k + 2k = 26k."

Translation: the last strict step of the chain, "12|X| + 2k < 24k + 2k", with x = |X| ∈ ℕ and the
only bound on |X| the paper provides, |X| ≤ 2k (l. 11).
Deviations from the paper: none.
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ x k : ℕ, x ≤ 2 * k → 12 * x + 2 * k < 24 * k + 2 * k

end PaperAudit.C23
