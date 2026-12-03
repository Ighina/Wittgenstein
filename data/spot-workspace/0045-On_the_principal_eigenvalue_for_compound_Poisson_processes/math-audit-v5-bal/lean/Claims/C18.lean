import Mathlib

/-!
Claim C18 — proof of Theorem 2.1, series upper bound, §4.1, paper lines 289–297.

Verbatim: "\leq |D| ( \sum_{n=0}^{N-1} e^{-rt} \frac{(rt)^n}{n!} + (\alpha + \varepsilon)^{-N+1} e^{rt(\alpha + \varepsilon - 1)} )"
(second inequality of the display; the first one is C17 together with A ≤ 1.)

Translation: the load-bearing content is the tail estimate
  Σ_{n ≥ N} e^{-rt} (rt)^n/n! · β^{n-N+1} ≤ β^{-N+1} e^{rt(β-1)},  β = α + ε > 0.
The sum over n ≥ N is a `tsum` over ℕ of an `if N ≤ n` summand; for n ≥ N the natural-number
exponent `n - N + 1` is exact. `β^(-N+1)` is the integer power `zpow`. Summability is asserted
as well, so the `tsum` is not a junk value.
Deviations from the paper: none (r > 0, l. 29; t > 0; β = α + ε > 0 since ε > 0, α ≥ 0).
-/

namespace PaperAudit.C18

noncomputable def term (r t β : ℝ) (N n : ℕ) : ℝ :=
  if N ≤ n then Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) * β ^ (n - N + 1) else 0

def claim : Prop :=
  ∀ (r t β : ℝ) (N : ℕ), 0 < r → 0 < t → 0 < β →
    Summable (term r t β N) ∧
      ∑' n : ℕ, term r t β N n ≤ β ^ (-(N : ℤ) + 1) * Real.exp (r * t * (β - 1))

end PaperAudit.C18
