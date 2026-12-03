import Mathlib

/-!
Claim C39 — Remark 3 after Theorem 4.1, §4, paper line 221.

Verbatim: "Indeed if J : C(K, ℝ) → C(K, ℝ) is a surjective isometric antisymmetry then by the
Banach-Stone theorem it is of form u·(f∘τ) for a unimodular u. We also need
|1/√2 + 1/√2 u(·)| ≤ 1, which forces u = −1. Since J²(1) = −1 we have u·(u∘τ) = −1, a
contradiction."

Translation: K a nonempty type (the compact space; continuity plays no role in this step),
`u : K → ℝ` unimodular (`|u k| = 1`), `τ : K → K`. The sup-norm bound
`‖1/√2 + (1/√2)u‖∞ ≤ 1` is stated pointwise. Conclusion: `u = −1` everywhere, and then
`u·(u∘τ) = −1` cannot hold.
Deviations from the paper: `Nonempty K` (implicit: C(K, ℝ) ≠ (0)). The Banach–Stone
representation of J is cited by the paper, not formalised.
-/

namespace PaperAudit.C39

def claim : Prop :=
  ∀ (K : Type) [Nonempty K] (u : K → ℝ) (τ : K → K),
    (∀ k, |u k| = 1) →
    (∀ k, |1 / Real.sqrt 2 + 1 / Real.sqrt 2 * u k| ≤ 1) →
    (∀ k, u k = -1) ∧ ¬ (∀ k, u k * u (τ k) = -1)

end PaperAudit.C39
