import Mathlib

/-!
Claim C12 — proof of Lemma 2.12, §2, paper lines 296–303.

Verbatim: "Write 𝒮 = φ dz in the local coordinate z, a direct computation follows that
∂|L(x0)|/∂ξ1 = ℜ[φ(x0) \bar{L(x0)}^{1/2} / L(x0)^{1/2}],
∂|L(x0)|/∂ξ2 = −ℑ[φ(x0) \bar{L(x0)}^{1/2} / L(x0)^{1/2}].
Then ∂|L(x0)|/∂n = (∂|L|/∂ξ1, ∂|L|/∂ξ2) · n|x0 = |φ(x0)| = ‖𝒮_{x0}‖_h."

Translation: the coordinate is `z = ξ1 + i ξ2` around `z0`; `L` is complex-differentiable at
`z0` with `L'(z0) = φ` (since dL = 𝒮 = φ dz), and `L z0 ≠ 0` (|L(x0)| = r > 0). The
paper's factor `\bar L^{1/2} / L^{1/2}` is rendered as `\bar L / |L|`, the only reading
under which the two square roots are taken with conjugate branches (with an independent
principal branch on both, the quotient is ±\bar L/|L|). The partial derivatives are the
derivatives of `t ↦ |L(z0 + t)|` and `t ↦ |L(z0 + t i)|` at `t = 0`. The unit normal of
l. 293 is the normalised gradient, so the normal derivative equals the Euclidean length of
the gradient, asserted to be `|φ|`.
Deviations from the paper: the branch reading above.
-/

namespace PaperAudit.C12

open Complex

def claim : Prop :=
  ∀ (L : ℂ → ℂ) (z0 φ : ℂ), HasDerivAt L φ z0 → L z0 ≠ 0 →
    let w : ℂ := φ * (starRingEnd ℂ) (L z0) / ((‖L z0‖ : ℝ) : ℂ)
    HasDerivAt (fun t : ℝ => ‖L (z0 + (t : ℂ))‖) w.re 0 ∧
    HasDerivAt (fun t : ℝ => ‖L (z0 + (t : ℂ) * I)‖) (-w.im) 0 ∧
    Real.sqrt (w.re ^ 2 + (-w.im) ^ 2) = ‖φ‖

end PaperAudit.C12
