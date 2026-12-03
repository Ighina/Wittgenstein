import Mathlib

/-!
Claim C11 — sampling bound, Analysis, paper line 82.

Verbatim: "Prob(E) = ∏_{i=1}^{⎡70n/x⎤} Prob(E_v) ≤ (1 - x/n)^{70n/x} ≤ exp(−70) ≤ 10^{-30},"

Translation: the analytic part: for reals 0 < x ≤ n,
(1 − x/n)^{⌈70n/x⌉} ≤ (1 − x/n)^{70n/x} (real power) ≤ e^{−70}. The last step
"≤ 10^{-30}" is claim C12.
Deviations from the paper: x, n real with 0 < x ≤ n (the paper's context has 1 ≤ x ≤ n/2,
l. 100; the statement here covers a larger range, so no hypothesis is added).
-/

namespace PaperAudit.C11

def claim : Prop :=
  ∀ x n : ℝ, 0 < x → x ≤ n →
    (1 - x / n) ^ (⌈70 * n / x⌉₊) ≤ (1 - x / n) ^ (70 * n / x) ∧
    (1 - x / n) ^ (70 * n / x) ≤ Real.exp (-70)

end PaperAudit.C11
