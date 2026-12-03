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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C26.lean): DO NOT EDIT ====

namespace PaperAudit.C26

open Matrix in
lemma conj_le {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℂ) : ‖A.map star‖ ≤ ‖A‖ := by
  rw [Matrix.l2_opNorm_def]
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg _)
  intro x
  have h := Matrix.l2_opNorm_mulVec A (WithLp.toLp 2 (star x.ofLp))
  have e1 : ‖(WithLp.toLp 2 (star x.ofLp) : EuclideanSpace ℂ (Fin n))‖ = ‖x‖ := by
    simp [EuclideanSpace.norm_eq]
  rw [e1] at h
  refine le_trans (le_of_eq ?_) h
  simp only [EuclideanSpace.norm_eq]
  congr 1
  apply Finset.sum_congr rfl
  intro i _
  simp [Matrix.mulVec, dotProduct, Matrix.toEuclideanLin, Matrix.toLpLin]
  rw [← norm_star, star_sum]; simp [mul_comm]

theorem proved : claim := by
  intro m n α β
  set a := α.map (fun r : ℝ => (r : ℂ)) with ha
  set b := β.map (fun r : ℝ => (r : ℂ)) with hb
  set M := a + Complex.I • b with hM
  have hbar : M.map star = a - Complex.I • b := by
    ext i j
    simp [hM, ha, hb, Matrix.map_apply]; ring
  have hsplit : a = (1 / 2 : ℂ) • (M + M.map star) := by
    rw [hbar, hM]; ext i j; simp; ring
  have h1 : ‖M.map star‖ ≤ ‖M‖ := conj_le M
  calc ‖a‖ = ‖(1 / 2 : ℂ) • (M + M.map star)‖ := by rw [← hsplit]
    _ = (1 / 2) * ‖M + M.map star‖ := by rw [norm_smul]; simp
    _ ≤ (1 / 2) * (‖M‖ + ‖M.map star‖) := by
        gcongr; exact norm_add_le _ _
    _ ≤ ‖M‖ := by linarith

end PaperAudit.C26
