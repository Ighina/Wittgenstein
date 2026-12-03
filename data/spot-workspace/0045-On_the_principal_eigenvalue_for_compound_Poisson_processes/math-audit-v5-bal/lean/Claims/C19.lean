import Mathlib

/-!
Claim C19 — proof of Theorem 2.1, limsup bound, §4.1, paper lines 299–308.

Verbatim: "\limsup_{t \to \infty} \frac{\log Q_D^X(t)}{t} \leq -r(1 - \alpha) + r \varepsilon."

Translation: Q = Q_D^X is an arbitrary positive function satisfying the bound just derived
(l. 295): Q(t) ≤ |D| (Σ_{n<N} e^{-rt}(rt)^n/n! + β^{-N+1} e^{rt(β-1)}), β = α + ε > 0, V = |D| > 0.
Note -r(1-α) + rε = -r(1-β). "limsup f ≤ L" is rendered as: for every δ > 0, eventually
f(t) ≤ L + δ (Mathlib's real `Filter.limsup` is a junk value when f is unbounded below).
Deviations from the paper: `0 < Q t` (Q_D^X(t) > 0 for open nonempty D, implicit in taking log).
-/

namespace PaperAudit.C19

open Filter

def claim : Prop :=
  ∀ (Q : ℝ → ℝ) (r β V : ℝ) (N : ℕ), 0 < r → 0 < β → 0 < V →
    (∀ t > 0, 0 < Q t) →
    (∀ t > 0, Q t ≤ V * ((∑ n ∈ Finset.range N,
        Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ)) +
        β ^ (-(N : ℤ) + 1) * Real.exp (r * t * (β - 1)))) →
    ∀ δ > 0, ∀ᶠ t in atTop, Real.log (Q t) / t ≤ -r * (1 - β) + δ

end PaperAudit.C19
