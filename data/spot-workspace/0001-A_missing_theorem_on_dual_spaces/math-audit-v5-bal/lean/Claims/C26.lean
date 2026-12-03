import Mathlib

/-!
Claim C26 — proof of Theorem 3.3, §3, paper line 138.

Verbatim: "We also used the fact that for real matrices α, β we have ‖α‖ ≤ ‖α + iβ‖."

Translation: α, β real m×n matrices viewed as complex matrices by entrywise coercion. The norm of
a scalar matrix is the operator norm ℓ²ₙ → ℓ²ₘ (Mathlib's `Matrix.instL2OpNormedAddCommGroup`,
scoped in `Matrix.Norms.L2Operator`), the norm of `M_{m,n}(ℂ)` used for operator spaces.
Deviations from the paper: none (α is measured as a complex matrix; its real and complex operator
norms coincide).
-/

open scoped Matrix.Norms.L2Operator

namespace PaperAudit.C26

def claim : Prop :=
  ∀ (m n : ℕ) (α β : Matrix (Fin m) (Fin n) ℝ),
    ‖α.map (fun r : ℝ => (r : ℂ))‖ ≤
      ‖α.map (fun r : ℝ => (r : ℂ)) + Complex.I • β.map (fun r : ℝ => (r : ℂ))‖

end PaperAudit.C26
