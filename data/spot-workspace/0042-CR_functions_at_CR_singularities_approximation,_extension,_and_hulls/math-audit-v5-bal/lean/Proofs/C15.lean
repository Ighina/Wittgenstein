import Mathlib

/-!
Claim C15 — Lemma 3.8, paper line 133 (definition: Definition 3.3, lines 100–105).

Verbatim (Lemma 3.8): "If X ⊂ ℂⁿ is compact, then SADH_q(X) is compact."
Verbatim (Def. 3.3): "Let q ∈ X ⊂ C^n. For ε > 0 let X_ε denote the ε-neighborhood of X. Define
SADH_q(X) = {z ∈ C^n : for each ε > 0, ∃ a continuous family of analytic discs φ_t : 𝔻 → C^n,
t ∈ [0, 1], z = φ₁(0), φ_t(∂𝔻) ⊂ X_ε ∀ t ∈ [0, 1], φ₀ ≡ q, and
‖φ_t(0) − q‖ is a strictly increasing function of t}"

Translation (notation.md): ℂⁿ is `EuclideanSpace ℂ (Fin n)` (Euclidean norm, Remark 3.5 default).
An analytic disc is continuous on the closed unit disc and holomorphic on the open disc (l. 85).
"Continuous family" is read as joint continuity of (t, ζ) ↦ φ_t(ζ) on [0,1] × closed disc.
X_ε is `Metric.thickening ε X` = {x | infEdist x X < ε}. "φ₀ ≡ q" is φ₀(ζ) = q on the closed disc.
"Strictly increasing function of t" is `StrictMonoOn` on [0, 1].
Deviations from the paper: none. (q ∈ X is a hypothesis of Definition 3.3.)
-/

namespace PaperAudit.C15

open Metric Set

/-- The shrinking approximate disc hull SADH_q(X), eq. (4). -/
def SADH {n : ℕ} (q : EuclideanSpace ℂ (Fin n)) (X : Set (EuclideanSpace ℂ (Fin n))) :
    Set (EuclideanSpace ℂ (Fin n)) :=
  {z | ∀ ε : ℝ, 0 < ε → ∃ Φ : ℝ → ℂ → EuclideanSpace ℂ (Fin n),
      ContinuousOn (fun p : ℝ × ℂ => Φ p.1 p.2) (Icc (0 : ℝ) 1 ×ˢ closedBall (0 : ℂ) 1) ∧
      (∀ t ∈ Icc (0 : ℝ) 1, DifferentiableOn ℂ (Φ t) (ball (0 : ℂ) 1)) ∧
      z = Φ 1 0 ∧
      (∀ t ∈ Icc (0 : ℝ) 1, MapsTo (Φ t) (sphere (0 : ℂ) 1) (thickening ε X)) ∧
      (∀ ζ ∈ closedBall (0 : ℂ) 1, Φ 0 ζ = q) ∧
      StrictMonoOn (fun t : ℝ => ‖Φ t 0 - q‖) (Icc (0 : ℝ) 1)}

def claim : Prop :=
  ∀ (n : ℕ) (q : EuclideanSpace ℂ (Fin n)) (X : Set (EuclideanSpace ℂ (Fin n))),
    q ∈ X → IsCompact X → IsCompact (SADH q X)

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

open Metric Set

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma mem_SADH (w : EuclideanSpace ℂ (Fin 1))
    (hw : ‖w‖ ≤ 1) (hne : w ≠ 0) : w ∈ SADH 0 (closedBall (0 : EuclideanSpace ℂ (Fin 1)) 1) := by
  intro ε hε
  refine ⟨fun t _ => t • w, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · apply Continuous.continuousOn
    fun_prop
  · intro t _
    exact (differentiableOn_const _)
  · simp
  · intro t ht ζ hζ
    apply self_subset_thickening hε
    rw [mem_closedBall_zero_iff, norm_smul, Real.norm_eq_abs, abs_of_nonneg ht.1]
    calc t * ‖w‖ ≤ 1 * 1 := mul_le_mul ht.2 hw (norm_nonneg _) zero_le_one
      _ = 1 := by norm_num
  · intro ζ _
    simp
  · intro a ha b hb hab
    simp only [sub_zero, norm_smul, Real.norm_eq_abs, abs_of_nonneg ha.1, abs_of_nonneg hb.1]
    exact mul_lt_mul_of_pos_right hab (norm_pos_iff.mpr hne)

theorem refuted : ¬ claim := by
  intro h
  have hc := h 1 0 (closedBall 0 1) (by simp) (isCompact_closedBall _ _)
  have hcl := hc.isClosed
  set e : EuclideanSpace ℂ (Fin 1) := EuclideanSpace.single 0 1 with he
  have hen : ‖e‖ = 1 := by simp [he]
  have hne : e ≠ 0 := by
    intro h0; rw [h0] at hen; simp at hen
  have hmem : ∀ k : ℕ, (1 / ((k : ℝ) + 1)) • e ∈ SADH 0 (closedBall (0 : EuclideanSpace ℂ (Fin 1)) 1) := by
    intro k
    have hk : (0:ℝ) < 1 / ((k : ℝ) + 1) := by positivity
    apply mem_SADH
    · rw [norm_smul, hen, Real.norm_eq_abs, abs_of_pos hk]
      have : (1:ℝ) ≤ (k:ℝ) + 1 := by linarith [(Nat.cast_nonneg k : (0:ℝ) ≤ k)]
      rw [mul_one]
      exact (div_le_one (by linarith)).mpr this
    · exact smul_ne_zero hk.ne' hne
  have ht : Filter.Tendsto (fun k : ℕ => (1 / ((k : ℝ) + 1)) • e) Filter.atTop (nhds ((0:ℝ) • e)) :=
    (tendsto_one_div_add_atTop_nhds_zero_nat).smul_const e
  rw [zero_smul] at ht
  have h0 : (0 : EuclideanSpace ℂ (Fin 1)) ∈ SADH 0 (closedBall (0 : EuclideanSpace ℂ (Fin 1)) 1) :=
    hcl.mem_of_tendsto ht (Filter.Eventually.of_forall hmem)
  obtain ⟨Φ, -, -, hz, -, h0q, hs⟩ := h0 1 one_pos
  have := hs (a := 0) (b := 1) (by simp) (by simp) one_pos
  simp only [] at this
  rw [h0q 0 (by simp), ← hz] at this
  simp at this

end PaperAudit.C15
