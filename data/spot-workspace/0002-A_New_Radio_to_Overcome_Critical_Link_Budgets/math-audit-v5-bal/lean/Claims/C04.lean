import Mathlib

/-!
Claim C04 — §III.A, paper line 52.

Verbatim: "The well-known theory of matched filters implies that φ = h† (complex conjugate transpose of h) is an optimal choice."

Translation: Optimality = maximal received amplitude |hφ| among φ with the same transmit power ‖φ‖² = ‖h‖²; φ = h† is φ_n = conj(h_n) = `star (h n)`.
Deviations from the paper: The power constraint ‖φ‖² = ‖h‖² is implicit in the paper (no constraint is stated).
-/

open scoped Matrix

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (N : ℕ) (h φ : Fin N → ℂ), (∑ n, ‖φ n‖ ^ 2) = (∑ n, ‖h n‖ ^ 2) →
    ‖∑ n, h n * φ n‖ ≤ ∑ n, ‖h n‖ ^ 2 ∧ ‖∑ n, h n * star (h n)‖ = ∑ n, ‖h n‖ ^ 2

end PaperAudit.C04
