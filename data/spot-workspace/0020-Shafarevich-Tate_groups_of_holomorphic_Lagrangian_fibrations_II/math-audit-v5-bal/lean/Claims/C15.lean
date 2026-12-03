import Mathlib

/-!
Claim C15 — Theorem 2.1.16, Steps 1–2 (Hodge-number bookkeeping), §2.1, paper lines 204–210.

Verbatim: "h^{0,k}(X) = \sum_{i=0}^k h^{k-i}(R^i\pi_*\mathcal{O}_X). When k is odd h^{0,k} = 0 and
when k is even h^{0,k} = 1. We see immediately that H^j(R^i\pi_*\mathcal{O}_X) = 0 when i + j is
odd. When k is even, there is exactly one i ≤ k such that H^{k-i}(R^i\pi_*\mathcal{O}_X) is
non-zero. Step 2. We will show that H^i(R^i\pi_*\mathcal{O}_X) does not vanish. This will complete
the proof."

Translation: `a j i` is the dimension h^j(R^i π_* O_X) ∈ ℕ. The degeneration formula is taken as
hypothesis for 0 ≤ k ≤ 2n (h^{0,k}(X) = 1 for even k ≤ 2n, 0 for odd k, X irreducible
hyperkähler of dimension 2n). Step 2's output a i i ≠ 0 (i ≤ n) is a hypothesis. The conclusion
"cohomology as for ℙⁿ" for 0 ≤ i, j ≤ n is: a j i = 1 if i = j, else 0.
`k - i` is truncated subtraction but i ≤ k throughout `Finset.range (k+1)`.
Deviations from the paper: the range i, j ≤ n (dim B = n, implicit) is made explicit.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (n : ℕ) (a : ℕ → ℕ → ℕ),
    (∀ k, k ≤ 2 * n →
      (∑ i ∈ Finset.range (k + 1), a (k - i) i) = if Even k then 1 else 0) →
    (∀ i, i ≤ n → a i i ≠ 0) →
    ∀ i j, i ≤ n → j ≤ n → a j i = if i = j then 1 else 0

end PaperAudit.C15
