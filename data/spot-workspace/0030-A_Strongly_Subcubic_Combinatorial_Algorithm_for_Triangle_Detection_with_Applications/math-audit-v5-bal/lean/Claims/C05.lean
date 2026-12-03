import Mathlib

/-!
Claim C05 — BMM in Õ(n^{25/9}) via Theorem 1, Introduction, paper line 33.

Verbatim: "via the above reduction the first truly subcubic combinatorial algorithm for BMM,
running in Õ(n²⁵/⁹) time"

Translation: only the exponent arithmetic. Triangle detection in O(n^{7/3}) is
O(n³/f(n)) with f(n) = n^{2/3}; Theorem 1 then gives O(n³/f(n^{1/3})). We state, for real
n > 0: n³ / n^{2/3} = n^{7/3} and n³ / (n^{1/3})^{2/3} = n^{25/9}.
Deviations from the paper: the algorithmic content (Theorem 1 itself) is not formalised.
-/

namespace PaperAudit.C05

def claim : Prop :=
  ∀ n : ℝ, 0 < n →
    n ^ (3 : ℝ) / n ^ ((2 : ℝ) / 3) = n ^ ((7 : ℝ) / 3) ∧
    n ^ (3 : ℝ) / (n ^ ((1 : ℝ) / 3)) ^ ((2 : ℝ) / 3) = n ^ ((25 : ℝ) / 9)

end PaperAudit.C05
