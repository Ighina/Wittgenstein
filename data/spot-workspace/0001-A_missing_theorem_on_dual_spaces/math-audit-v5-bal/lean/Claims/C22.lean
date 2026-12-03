import Mathlib

/-!
Claim C22 — proof of Theorem 3.3 (1), §3, paper line 124.

Verbatim: "Let J : X → X be the predual map of L_i. It is easy to see by duality theory that
J² = I (since (J²)* = -I)."

Translation: X a real Banach space, `J : X →L[ℝ] X`. The adjoint of `J²` acts on
`X† = X →L[ℝ] ℝ` by `φ ↦ φ ∘ J²`, so "(J²)* = −I" is `∀ φ, φ ∘ J² = −φ`. The printed inference
"(J²)* = −I, hence J² = I" is rendered with conclusion `J ∘ J = id`.
Deviations from the paper: none. The context hypothesis "J is the predual of multiplication by i
on a complex structure of X†" is not added: the printed inference uses only (J²)* = −I, and every
predual of L_i satisfies that hypothesis.
-/

namespace PaperAudit.C22

def claim : Prop :=
  ∀ (X : Type) [NormedAddCommGroup X] [NormedSpace ℝ X] [CompleteSpace X] (J : X →L[ℝ] X),
    (∀ φ : X →L[ℝ] ℝ, φ.comp (J.comp J) = -φ) →
    J.comp J = ContinuousLinearMap.id ℝ X

end PaperAudit.C22
