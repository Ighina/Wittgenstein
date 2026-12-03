import Mathlib

/-!
Claim C18 — proof of Claim 4, paper lines 67–68.

Verbatim: "&\leq 4|\mathcal{P}| + 2(k-1) \\ &\leq 4(3(|X|)) + 2k \leq 12(2k) + 2k = 26k."

Translation: p = |𝒫|, x = |X|, over ℕ. Uses |𝒫| ≤ 3|X| (l. 33) and |X| ≤ 2k (l. 11).
`k - 1` is truncated subtraction; harmless, since 2(k − 1) ≤ 2k holds for every natural k.
Deviations from the paper: none; both hypotheses are stated in the paper.
-/

namespace PaperAudit.C18

def claim : Prop :=
  ∀ p x k : ℕ, p ≤ 3 * x → x ≤ 2 * k →
    4 * p + 2 * (k - 1) ≤ 4 * (3 * x) + 2 * k ∧
    4 * (3 * x) + 2 * k ≤ 12 * (2 * k) + 2 * k ∧
    12 * (2 * k) + 2 * k = 26 * k

end PaperAudit.C18
