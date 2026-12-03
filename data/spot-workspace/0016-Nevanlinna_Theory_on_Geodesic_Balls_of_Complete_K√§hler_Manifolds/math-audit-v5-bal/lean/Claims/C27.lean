import Mathlib

/-!
Claim C27 — proof of Lemma 3.6, §3, paper lines 494–498.

Verbatim: "d/dr(r dA_k/dr) = ∫_{C(r)} k dσ_r ≥ (2πr/‖S‖_{r,sup}) E_k(r). Using Lemma 3.5 twice
(first to rA_k' and then to A_k), we obtain
E_k(r) ≤ ‖S‖_{r,sup} r^δ γ^{2+δ}(r) A_k^{(1+δ)²}(r) / (2π)."

Translation: at a fixed r outside both exceptional sets, write `A = A_k(r)`, `A' = A_k'(r)`,
`D = (r A_k')'(r)`, `E = E_k(r)`, `s = ‖S‖_{r,sup}`, `γ = γ(r)`. Lemma 3.5 applied to rA_k'
gives `D ≤ (r A')^{1+δ} γ`; applied to A_k it gives `A' ≤ A^{1+δ} γ`; the first display gives
`(2πr/s) E ≤ D`. The step asserts the conclusion follows. Positivity: r > 0, s > 0, A > 0
(the paper applies Lemma 3.5 where A_k > 0), A' ≥ 0 (A_k nondecreasing), γ ≥ 0.
Deviations from the paper: only the algebraic step is stated; the positivity hypotheses are
those under which the paper applies Lemma 3.5.
-/

namespace PaperAudit.C27

def claim : Prop :=
  ∀ r s γ δ A A' D E : ℝ,
    0 < r → 0 < s → 0 ≤ γ → 0 < δ → 0 < A → 0 ≤ A' →
    D ≤ (r * A') ^ (1 + δ) * γ →
    A' ≤ A ^ (1 + δ) * γ →
    (2 * Real.pi * r / s) * E ≤ D →
    E ≤ s * r ^ δ * γ ^ (2 + δ) * A ^ ((1 + δ) ^ 2) / (2 * Real.pi)

end PaperAudit.C27
