import Mathlib

/-!
Claim C08 — Proposition E.2 (2), Appendix E, paper lines 470–473.

Verbatim: "Proposition E.2. Let α ≥ 2, γ ∈ (0, 0.5], and λ > 0, then ...
2. log(α/γ) = O(log(α) log(1/γ))."

Translation: `O(·)`: there is a constant `C` such that for all α ≥ 2 and γ ∈ (0, 1/2],
log(α/γ) ≤ C · log α · log(1/γ). `log` is `Real.log`. λ does not occur in item 2.
Deviations from the paper: none.
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∃ C : ℝ, ∀ α γ : ℝ, 2 ≤ α → 0 < γ → γ ≤ 1 / 2 →
    Real.log (α / γ) ≤ C * Real.log α * Real.log (1 / γ)

end PaperAudit.C08
