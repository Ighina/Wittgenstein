import Mathlib

/-!
Claim C20 — proof of Theorem 2.1, series lower bound, §4.1, paper lines 363–372.

Verbatim: "\geq e^{-rt} (\alpha-\varepsilon)^{-N+1} \left( e^{rt(\alpha-\varepsilon)} - \sum_{n=0}^{N-1} \frac{(rt)^n}{n!} (\alpha-\varepsilon)^n \right) \int_D \mathbb{P}_x \left(\bigcap_{k=1}^{N-1} \{S_k \in D\}\right) dx."

Translation: with β = α - ε > 0 and c₀ = ∫_D P_x(S_1..S_{N-1} ∈ D) dx ≥ 0, the second inequality
of the display: Σ_{n ≥ N} e^{-rt}(rt)^n/n! · c₀ β^{n-N+1} ≥ e^{-rt} β^{-N+1}
(e^{rtβ} - Σ_{n<N} (rt)^n/n! β^n) c₀. (The x-integral of P_x(…)·β^{n-N+1} is c₀ β^{n-N+1}.)
Summability of the left side is asserted too.
Deviations from the paper: none (β = α - ε > 0 since ε < α, l. 273).
-/

namespace PaperAudit.C20

noncomputable def term (r t β c₀ : ℝ) (N n : ℕ) : ℝ :=
  if N ≤ n then Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) * (c₀ * β ^ (n - N + 1))
  else 0

def claim : Prop :=
  ∀ (r t β c₀ : ℝ) (N : ℕ), 0 < r → 0 < t → 0 < β → 0 ≤ c₀ →
    Summable (term r t β c₀ N) ∧
      Real.exp (-(r * t)) * β ^ (-(N : ℤ) + 1) *
          (Real.exp (r * t * β) -
            ∑ n ∈ Finset.range N, (r * t) ^ n / (n.factorial : ℝ) * β ^ n) * c₀
        ≤ ∑' n : ℕ, term r t β c₀ N n

end PaperAudit.C20
