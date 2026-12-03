import Mathlib

/-!
Claim C13 — proof of Lemma 1.3, §1, paper line 67.

Verbatim: "By [23, Proposition 1.1.6] we have Y* ≅ E† real linear isometrically via the map
j_Y : φ ↦ Re φ. The inverse map is φ ↦ φ̃ where φ̃(x) = φ(x) − i φ(ix)."

Translation: `Y` a complex normed space; `E = Y_r` is `Y` with the real structure
`NormedSpace.complexToReal`. `Y* = Y →L[ℂ] ℂ`, `E† = Y →L[ℝ] ℝ`, `j_Y φ = re ∘ φ`.
Part 1: `j_Y` is norm preserving (isometric; real linearity is evident).
Part 2: every real functional ψ equals `j_Y φ` for the complex functional
`φ x = ψ x − i ψ(i x)` (surjectivity with the inverse formula; injectivity follows from part 1).
Deviations from the paper: completeness of Y is not required (the paper has Y Banach; the
statement holds for normed spaces, which only weakens a hypothesis). The weak*-homeomorphism
assertion is not part of this claim.
-/

namespace PaperAudit.C13

def claim : Prop :=
  ∀ (Y : Type) [NormedAddCommGroup Y] [NormedSpace ℂ Y],
    (∀ φ : Y →L[ℂ] ℂ, ‖Complex.reCLM.comp (φ.restrictScalars ℝ)‖ = ‖φ‖) ∧
    (∀ ψ : Y →L[ℝ] ℝ, ∃ φ : Y →L[ℂ] ℂ,
        Complex.reCLM.comp (φ.restrictScalars ℝ) = ψ ∧
        ∀ x : Y, φ x = (ψ x : ℂ) - Complex.I * (ψ (Complex.I • x) : ℂ))

end PaperAudit.C13
