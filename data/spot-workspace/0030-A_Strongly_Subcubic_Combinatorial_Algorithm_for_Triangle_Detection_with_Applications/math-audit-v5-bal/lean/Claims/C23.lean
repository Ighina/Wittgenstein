import Mathlib

/-!
Claim C23 — balancing for TRIANGLE-DETECTION-1, Time analysis, paper line 144 (and l. 58).

Verbatim: "With the setting x ∼ m^{1/3}, the run-time is O(m^{2/3}n) for each phase, thus
O(m^{2/3}n) overall. In particular, this is O(n^{7/3})"

Translation: phase costs n·x² and m·n/x at x = m^{1/3}; for reals m > 0, n ≥ 0:
n·(m^{1/3})² + m·n/m^{1/3} = 2·m^{2/3}·n, and m^{2/3}·n ≤ n^{7/3} when m ≤ n².
Deviations from the paper: `m ≤ n ^ 2` is implicit (simple graph, m ≤ n(n−1)/2); x is
taken exactly m^{1/3} rather than ⌊m^{1/3}⌋ (asymptotic "∼").
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ m n : ℝ, 0 < m → 0 ≤ n → m ≤ n ^ 2 →
    n * (m ^ ((1 : ℝ) / 3)) ^ 2 + m * n / m ^ ((1 : ℝ) / 3) = 2 * m ^ ((2 : ℝ) / 3) * n ∧
    m ^ ((2 : ℝ) / 3) * n ≤ n ^ ((7 : ℝ) / 3)

end PaperAudit.C23
