import Mathlib

/-!
Claim C06 — Proposition E.1, Appendix E, paper lines 461–464.

Verbatim: "Proposition E.1. For any x ∈ (0, 1), n > 0 and m ∈ ℤ^+, we have that,
(1-x)^{mx^{-1} log(n)} ≤ n^{-m}"

Translation: `log` is `Real.log` (the paper allows base 2 or e, l. 477; the statement is
base-independent in form since both sides are powers). Real powers are `Real.rpow`.
`x, n` are real, `m` a positive natural number.
Deviations from the paper: none.
-/

namespace PaperAudit.C06

def claim : Prop :=
  ∀ (x n : ℝ) (m : ℕ), 0 < x → x < 1 → 0 < n → 1 ≤ m →
    (1 - x) ^ ((m : ℝ) * x⁻¹ * Real.log n) ≤ n ^ (-(m : ℝ))

end PaperAudit.C06
