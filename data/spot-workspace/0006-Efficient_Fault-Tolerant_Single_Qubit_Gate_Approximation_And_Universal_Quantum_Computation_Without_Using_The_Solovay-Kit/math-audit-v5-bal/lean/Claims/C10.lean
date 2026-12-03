import Mathlib

/-!
Claim C10 — Conclusions, paper line 53: the gate-set index m.

Verbatim: "For any given precision ϵ, the gates needed are drawn from the set
{H, P(πℓ/2^m) : m, ℓ ∈ Z^+, ℓ < 2^m} where m = ⌈ϵ/ [log_2(1/ϵ) log_2 log_2(1/ϵ)···]⌉."
Context (same paragraph): "one simply finds non-negative integers m, ℓ such that
|α − πℓ/2^m| < δ with δ ≤ ϵ/⌈log_2(1/ϵ)⌉" for a phase gate P(α) with 0 < α < 2π.

Translation: L stands for the iterated-log product log_2(1/ϵ) log_2 log_2(1/ϵ) ···,
"terminated when log log ··· log(1/ε) becomes O(1)" (l. 15). The paper does not define the
termination precisely, so L is a binder constrained only by `1 ≤ L`; and ϵ is restricted to
(0, 1/2], where the first factor log_2(1/ϵ) is ≥ 1. With m = ⌈ϵ / L⌉, the claim that the
needed phase gates come from {P(πℓ/2^m) : ℓ ∈ Z^+, ℓ < 2^m} is rendered as its weakest
consequence: every angle α ∈ (0, 2π) is within ϵ of some πℓ/2^m with 0 < ℓ < 2^m (the paper
needs the stronger accuracy δ ≤ ϵ).
Deviations from the paper: ϵ ≤ 1/2 (paper: ϵ ∈ (0,1], l. 5); L abstracted to any real ≥ 1;
accuracy weakened from δ to ϵ.
-/

namespace PaperAudit.C10

open Real

def claim : Prop :=
  ∀ ε L : ℝ, 0 < ε → ε ≤ 1 / 2 → 1 ≤ L →
    ∀ α : ℝ, 0 < α → α < 2 * π →
      ∃ ℓ : ℕ, 0 < ℓ ∧ ℓ < 2 ^ (⌈ε / L⌉₊) ∧
        |α - π * (ℓ : ℝ) / 2 ^ (⌈ε / L⌉₊)| < ε

end PaperAudit.C10
