import Mathlib

/-!
Claim C07 — Proposition E.2 (1), Appendix E, paper lines 470–472.

Verbatim: "Proposition E.2. Let α ≥ 2, γ ∈ (0, 0.5], and λ > 0, then
1. log(α^{1+λ}/γ) = O(log(α/γ))"

Translation: `O(·)` is rendered as: for each fixed λ > 0 there is a constant `C` (allowed to
depend on λ, as in the paper's proof, which gives C = 1 + λ) such that the inequality holds for
all α ≥ 2 and γ ∈ (0, 1/2]. `log` is `Real.log`; `λ` is renamed `l` (keyword in Lean).
Deviations from the paper: none.
-/

namespace PaperAudit.C07

def claim : Prop :=
  ∀ l : ℝ, 0 < l → ∃ C : ℝ, ∀ α γ : ℝ, 2 ≤ α → 0 < γ → γ ≤ 1 / 2 →
    Real.log (α ^ (1 + l) / γ) ≤ C * Real.log (α / γ)

end PaperAudit.C07
