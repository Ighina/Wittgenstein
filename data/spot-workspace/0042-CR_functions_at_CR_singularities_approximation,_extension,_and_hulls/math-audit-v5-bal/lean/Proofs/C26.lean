import Mathlib

/-!
Claim C26 — Example 3.14, paper line 187 (with Definition 3.3, l. 100–103, and eq. (11)).

Verbatim: "It is clear that the discs ζ ∈ 𝔻 → (tζ, 0, e^{iπt}) and ζ ∈ 𝔻 → (0, tζ, e^{-iπt}) are
attached to X, and furthermore these give families shrinking to the point q = (0, 0, 1)."
Definition 3.3 requires a continuous family of analytic discs with "φ_t(∂𝔻) ⊂ X_ε ∀ t ∈ [0, 1],
φ₀ ≡ q, and ‖φ_t(0) − q‖ is a strictly increasing function of t".

Translation: ℂ³ = `ℂ × ℂ × ℂ`; X is eq. (11) exactly as in claim C25 (redefined here).
For each of the two families Φ(t, ζ) the claim asserts:
 (a) joint continuity of (t, ζ) ↦ Φ(t, ζ) (continuous family);
 (b) each Φ(t, ·) is holomorphic (entire);
 (c) attachment: Φ(t, ζ) ∈ X for t ∈ [0,1], ‖ζ‖ = 1 (exactly attached, so in every X_ε);
 (d) φ₀ ≡ q: Φ(0, ζ) = (0, 0, 1) for all ζ;
 (e) ‖Φ(t, 0) − q‖ is strictly increasing on [0,1]; Φ(t,0) − q = (0, 0, e^{±iπt} − 1), and the
     norm on ℂ³ is taken to be Euclidean, so it equals ‖e^{±iπt} − 1‖ (stated in that form).
Deviations from the paper: in (e) the Euclidean norm of (0,0,w) is written as ‖w‖ (Lean's
default norm on a product is the sup norm, which also equals ‖w‖ here).
-/

namespace PaperAudit.C26

open Complex

/-- The set `X` of eq. (11). -/
def X : Set (ℂ × ℂ × ℂ) :=
  {z | ∃ t : ℝ, t ∈ Set.Icc (0 : ℝ) 1 ∧ ∃ ζ : ℂ, ‖ζ‖ = 1 ∧
      z = ((t : ℂ) * ζ, 0, Complex.exp (((Real.pi * t : ℝ) : ℂ) * I))} ∪
  {z | ∃ t : ℝ, t ∈ Set.Icc (0 : ℝ) 1 ∧ ∃ ζ : ℂ, ‖ζ‖ = 1 ∧
      z = (0, (t : ℂ) * ζ, Complex.exp (-(((Real.pi * t : ℝ) : ℂ) * I)))}

/-- First family: ζ ↦ (tζ, 0, e^{iπt}). -/
noncomputable def Φ₁ (t : ℝ) (ζ : ℂ) : ℂ × ℂ × ℂ :=
  ((t : ℂ) * ζ, 0, Complex.exp (((Real.pi * t : ℝ) : ℂ) * I))

/-- Second family: ζ ↦ (0, tζ, e^{−iπt}). -/
noncomputable def Φ₂ (t : ℝ) (ζ : ℂ) : ℂ × ℂ × ℂ :=
  (0, (t : ℂ) * ζ, Complex.exp (-(((Real.pi * t : ℝ) : ℂ) * I)))

/-- The admissibility conditions of Definition 3.3 for a family Φ, with exact attachment to `X`
and base point `q`. -/
def Admissible (Φ : ℝ → ℂ → ℂ × ℂ × ℂ) (q : ℂ × ℂ × ℂ) : Prop :=
  Continuous (fun p : ℝ × ℂ => Φ p.1 p.2) ∧
  (∀ t : ℝ, Differentiable ℂ (Φ t)) ∧
  (∀ t ∈ Set.Icc (0 : ℝ) 1, ∀ ζ : ℂ, ‖ζ‖ = 1 → Φ t ζ ∈ X) ∧
  (∀ ζ : ℂ, Φ 0 ζ = q)

def claim : Prop :=
  Admissible Φ₁ (0, 0, 1) ∧ Admissible Φ₂ (0, 0, 1) ∧
  StrictMonoOn (fun t : ℝ => ‖Complex.exp (((Real.pi * t : ℝ) : ℂ) * I) - 1‖) (Set.Icc 0 1) ∧
  StrictMonoOn (fun t : ℝ => ‖Complex.exp (-(((Real.pi * t : ℝ) : ℂ) * I)) - 1‖) (Set.Icc 0 1)

end PaperAudit.C26

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C26.lean): DO NOT EDIT ====

namespace PaperAudit.C26

open Complex

lemma norm_pos_eq (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) 1) :
    ‖Complex.exp (((Real.pi * t : ℝ) : ℂ) * I) - 1‖ = 2 * Real.sin (Real.pi * t / 2) := by
  rw [mul_comm, Complex.norm_exp_I_mul_ofReal_sub_one, Real.norm_eq_abs, abs_of_nonneg]
  have h1 : 0 ≤ Real.pi * t / 2 := by have := Real.pi_pos; nlinarith [ht.1]
  have h2 : Real.pi * t / 2 ≤ Real.pi := by have := Real.pi_pos; nlinarith [ht.2]
  have := Real.sin_nonneg_of_nonneg_of_le_pi h1 h2
  linarith

lemma norm_neg_eq (t : ℝ) (ht : t ∈ Set.Icc (0:ℝ) 1) :
    ‖Complex.exp (-(((Real.pi * t : ℝ) : ℂ) * I)) - 1‖ = 2 * Real.sin (Real.pi * t / 2) := by
  rw [← norm_pos_eq t ht, ← Complex.norm_conj]
  congr 1
  rw [map_sub, ← Complex.exp_conj]
  simp [Complex.conj_ofReal]

lemma mono_aux : StrictMonoOn (fun t : ℝ => 2 * Real.sin (Real.pi * t / 2)) (Set.Icc 0 1) := by
  intro a ha b hb hab
  have hp := Real.pi_pos
  have := Real.strictMonoOn_sin (a := Real.pi * a / 2) (b := Real.pi * b / 2)
    ⟨by nlinarith [ha.1], by nlinarith [ha.2]⟩ ⟨by nlinarith [hb.1], by nlinarith [hb.2]⟩
    (by nlinarith)
  simp only
  linarith

theorem proved : claim := by
  refine ⟨⟨?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩, ?_, ?_⟩
  · unfold Φ₁; fun_prop
  · intro t; unfold Φ₁; fun_prop
  · intro t ht ζ hζ
    exact Or.inl ⟨t, ht, ζ, hζ, rfl⟩
  · intro ζ; simp [Φ₁]
  · unfold Φ₂; fun_prop
  · intro t; unfold Φ₂; fun_prop
  · intro t ht ζ hζ
    exact Or.inr ⟨t, ht, ζ, hζ, rfl⟩
  · intro ζ; simp [Φ₂]
  · intro a ha b hb hab
    simp only
    rw [norm_pos_eq a ha, norm_pos_eq b hb]; exact mono_aux ha hb hab
  · intro a ha b hb hab
    simp only
    rw [norm_neg_eq a ha, norm_neg_eq b hb]; exact mono_aux ha hb hab

end PaperAudit.C26
