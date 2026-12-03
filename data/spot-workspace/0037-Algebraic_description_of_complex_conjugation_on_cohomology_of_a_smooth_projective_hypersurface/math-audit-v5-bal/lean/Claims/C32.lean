import Mathlib

/-!
Claim C32 — step (2.15)→(2.16) in the proof of Lemma 2.5, §2.3, paper lines 432–439.

Verbatim: "= \frac{b_{i, j} \cdot e}{2\pi\sqrt{-1}} \int_{\mathbb{P}^n} \frac{f(x)g(x)\Omega_x}{...}
\tag{2.16} = b_{i, j}(2\pi\sqrt{-1})^{n-1} e(e-1)^n r_{f(x)g(x)}."

Translation: by (2.16) the integral equals (2π√−1)^n (e−1)^n r (r = r_{fg}); the claim is
(b e / (2π√−1)) · (2π√−1)^n (e−1)^n r = b (2π√−1)^{n−1} e (e−1)^n r in ℂ.
Deviations from the paper: `1 ≤ n` (so the exponent n − 1 is a genuine natural).
-/

namespace PaperAudit.C32

def claim : Prop :=
  ∀ (n : ℕ) (b e r : ℂ), 1 ≤ n →
    b * e / (2 * Real.pi * Complex.I) * ((2 * Real.pi * Complex.I) ^ n * (e - 1) ^ n * r) =
      b * (2 * Real.pi * Complex.I) ^ (n - 1) * e * (e - 1) ^ n * r

end PaperAudit.C32
