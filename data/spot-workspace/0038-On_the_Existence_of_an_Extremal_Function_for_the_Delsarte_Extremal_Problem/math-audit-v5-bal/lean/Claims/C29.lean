import Mathlib

/-!
Claim C29 — Theorem 8, proof, paper lines 245–249.

Verbatim: "\left| \int_G h_n(g) d\lambda_G(g) - D_G(\Omega) \right| \leq \sum_{k=n}^{\infty}
c_k^n \left| \int_G f_k(g) d\lambda_G(g) - D_G(\Omega) \right| < \sum_{k=n}^{\infty} c_k^n
\varepsilon = \varepsilon."

Translation: the finitely many nonzero weights are indexed by a Finset s; a k = ∫ f_k,
D = D_G(Ω); c_k ≥ 0, Σ c_k = 1, |a_k − D| < ε for all k ∈ s (all k ≥ n > N in the paper).
∫ h_n = Σ c_k a_k by linearity.
Deviations from the paper: none.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∀ (ι : Type) (s : Finset ι) (c a : ι → ℝ) (D ε : ℝ),
    (∀ k ∈ s, 0 ≤ c k) → ∑ k ∈ s, c k = 1 → (∀ k ∈ s, |a k - D| < ε) →
      |∑ k ∈ s, c k * a k - D| ≤ ∑ k ∈ s, c k * |a k - D| ∧
      ∑ k ∈ s, c k * |a k - D| < ε

end PaperAudit.C29
