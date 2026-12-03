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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open Complex in
lemma norm_deriv (g : ℝ → ℂ) (g' : ℂ) (hg : HasDerivAt g g' 0) (h0 : g 0 ≠ 0) :
    HasDerivAt (fun t => ‖g t‖) (((starRingEnd ℂ) (g 0) * g').re / ‖g 0‖) 0 := by
  have h1 := hg.norm_sq
  have hpos : 0 < ‖g 0‖ ^ 2 := by positivity
  have h2 := h1.sqrt hpos.ne'
  have e : (fun t => Real.sqrt (‖g t‖ ^ 2)) = fun t => ‖g t‖ := by
    funext t; exact Real.sqrt_sq (norm_nonneg _)
  rw [e] at h2
  convert h2 using 1
  rw [Real.sqrt_sq (norm_nonneg _)]
  have : inner ℝ (g 0) g' = ((starRingEnd ℂ) (g 0) * g').re := by
    simp [Complex.inner]
    ring
  rw [this]
  have hn : ‖g 0‖ ≠ 0 := norm_ne_zero_iff.mpr h0
  field_simp

open Complex in
theorem proved : claim := by
  intro L z0 φ hL h0
  intro w
  have hn : ‖L z0‖ ≠ 0 := norm_ne_zero_iff.mpr h0
  have h1 : HasDerivAt (fun z : ℂ => L (z0 + z)) φ 0 :=
    HasDerivAt.comp_const_add z0 0 (by simpa using hL)
  have hc : HasDerivAt (fun t : ℝ => L (z0 + (t:ℂ))) φ 0 := by
    simpa using h1.comp_ofReal (z := 0)
  have hd : HasDerivAt (fun t : ℝ => L (z0 + (t:ℂ) * I)) (φ * I) 0 := by
    have h2 : HasDerivAt (fun t : ℝ => (t:ℂ) * I) I 0 := by
      simpa using (hasDerivAt_id (0:ℝ)).ofReal_comp.mul_const I
    have := (h1.scomp_of_eq (0:ℝ) (by simpa using h2) (by simp))
    rw [smul_eq_mul, mul_comm] at this
    exact this
  have hw1 : w.re = ((starRingEnd ℂ) (L z0) * φ).re / ‖L z0‖ := by
    simp only [w, Complex.div_ofReal_re, mul_comm]
  have hw2 : -w.im = ((starRingEnd ℂ) (L z0) * (φ * I)).re / ‖L z0‖ := by
    simp only [w, Complex.div_ofReal_im]
    simp [mul_comm]
    rw [← neg_div]
    congr 1
    ring
  refine ⟨?_, ?_, ?_⟩
  · have := norm_deriv _ _ hc (by simpa using h0)
    rw [hw1]; simpa using this
  · have := norm_deriv _ _ hd (by simpa using h0)
    rw [hw2]; simpa using this
  · have hwn : ‖w‖ = ‖φ‖ := by
      simp only [w, norm_div, norm_mul, Complex.norm_real, norm_norm, Complex.norm_conj]
      field_simp
    rw [← hwn, Complex.norm_def, Complex.normSq_apply]
    congr 1
    ring
end PaperAudit.C12
