import Mathlib

/-!
Claim C22 — Example 3.13, eqs. (8)–(9), paper lines 163–171.

Verbatim: "X = X₁ ∪ X₂ = { z ∈ ℂ² : |z₁| = |z₂| = 1 and Im z₂ ≥ 0 }
        ∪  { z ∈ ℂ² : |z₁| = 2, |z₂| = 1, and Im z₂ < 0 }.      (8)
… That is, we find that
DH(X) = {z ∈ ℂ² : |z₁| ≤ 1, |z₂| = 1, and Im z₂ ≥ 0}
∪ {z ∈ ℂ² : |z₁| ≤ 2, |z₂| = 1, and Im z₂ ≤ 0}.   (9)"

Translation (notation.md): ℂ² is `ℂ × ℂ`, |zᵢ| is `‖z.i‖` (per coordinate).
An analytic disc attached to X (l. 85) is φ continuous on the closed unit disc, holomorphic on the
open disc, with φ(∂𝔻) ⊂ X; "through z" means z ∈ φ(closed disc) (l. 85, "p ∈ φ(D)", D the domain
of φ). DH(X) is eq. (2). X is (8) exactly as printed, the right-hand side is (9) exactly as printed.
Deviations from the paper: none.
-/

namespace PaperAudit.C22

open Metric Set

/-- φ is an analytic disc attached to `X` (paper l. 85). -/
def IsAttachedDisc (X : Set (ℂ × ℂ)) (φ : ℂ → ℂ × ℂ) : Prop :=
  ContinuousOn φ (closedBall (0 : ℂ) 1) ∧ DifferentiableOn ℂ φ (ball (0 : ℂ) 1) ∧
    MapsTo φ (sphere (0 : ℂ) 1) X

/-- The disc hull, eq. (2). -/
def DH (X : Set (ℂ × ℂ)) : Set (ℂ × ℂ) :=
  {z | ∃ φ : ℂ → ℂ × ℂ, IsAttachedDisc X φ ∧ ∃ ζ ∈ closedBall (0 : ℂ) 1, φ ζ = z}

/-- The set `X` of eq. (8). -/
def X : Set (ℂ × ℂ) :=
  {z | ‖z.1‖ = 1 ∧ ‖z.2‖ = 1 ∧ 0 ≤ z.2.im} ∪ {z | ‖z.1‖ = 2 ∧ ‖z.2‖ = 1 ∧ z.2.im < 0}

def claim : Prop :=
  DH X = {z | ‖z.1‖ ≤ 1 ∧ ‖z.2‖ = 1 ∧ 0 ≤ z.2.im} ∪ {z | ‖z.1‖ ≤ 2 ∧ ‖z.2‖ = 1 ∧ z.2.im ≤ 0}

end PaperAudit.C22

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C22.lean): DO NOT EDIT ====

namespace PaperAudit.C22

open Metric Set

lemma maxmod (f : ℂ → ℂ) (hc : ContinuousOn f (closedBall (0:ℂ) 1))
    (hd : DifferentiableOn ℂ f (ball (0:ℂ) 1)) (C : ℝ)
    (hC : ∀ z ∈ sphere (0:ℂ) 1, ‖f z‖ ≤ C) {z : ℂ} (hz : z ∈ closedBall (0:ℂ) 1) :
    ‖f z‖ ≤ C := by
  have hcl : closure (ball (0:ℂ) 1) = closedBall 0 1 := closure_ball _ one_ne_zero
  have hfr : frontier (ball (0:ℂ) 1) = sphere 0 1 := frontier_ball _ one_ne_zero
  refine Complex.norm_le_of_forall_mem_frontier_norm_le (U := ball (0:ℂ) 1)
    Metric.isBounded_ball ⟨hd, by rwa [hcl]⟩ ?_ (by rwa [hcl])
  rw [hfr]; exact hC

theorem refuted : ¬ claim := by
  intro h
  have hmem : ((3/2 : ℂ), (1 : ℂ)) ∈ {z : ℂ × ℂ | ‖z.1‖ ≤ 1 ∧ ‖z.2‖ = 1 ∧ 0 ≤ z.2.im} ∪
      {z : ℂ × ℂ | ‖z.1‖ ≤ 2 ∧ ‖z.2‖ = 1 ∧ z.2.im ≤ 0} := by
    right
    have : ‖(3/2 : ℂ)‖ = 3/2 := by
      rw [show (3/2 : ℂ) = ((3/2 : ℝ) : ℂ) by push_cast; ring, Complex.norm_real]; norm_num
    refine ⟨?_, ?_, ?_⟩ <;> simp [this] <;> norm_num
  rw [← h] at hmem
  obtain ⟨φ, ⟨hcont, hdiff, hmaps⟩, ζ0, hζ0, hφ⟩ := hmem
  have hf_c : ContinuousOn (fun ζ => (φ ζ).1) (closedBall (0:ℂ) 1) := continuous_fst.comp_continuousOn hcont
  have hg_c : ContinuousOn (fun ζ => (φ ζ).2) (closedBall (0:ℂ) 1) := continuous_snd.comp_continuousOn hcont
  have hf_d : DifferentiableOn ℂ (fun ζ => (φ ζ).1) (ball (0:ℂ) 1) := differentiable_fst.comp_differentiableOn hdiff
  have hg_d : DifferentiableOn ℂ (fun ζ => (φ ζ).2) (ball (0:ℂ) 1) := differentiable_snd.comp_differentiableOn hdiff
  have hsph : sphere (0:ℂ) 1 ⊆ closedBall 0 1 := sphere_subset_closedBall
  have h1 : (φ ζ0).1 = 3/2 := by rw [hφ]
  have h2 : (φ ζ0).2 = 1 := by rw [hφ]
  have hn : ‖(φ ζ0).1‖ = 3/2 := by
    rw [h1, show (3/2 : ℂ) = ((3/2 : ℝ) : ℂ) by push_cast; ring, Complex.norm_real]; norm_num
  have hval : ∀ ζ ∈ sphere (0:ℂ) 1, (‖(φ ζ).1‖ = 1 ∨ ‖(φ ζ).1‖ = 2) := by
    intro ζ hζ
    rcases hmaps hζ with ⟨a, _⟩ | ⟨a, _⟩
    · exact Or.inl a
    · exact Or.inr a
  have hconn : IsPreconnected (sphere (0:ℂ) 1) :=
    (isConnected_sphere (by rw [Complex.rank_real_complex]; norm_num) (0:ℂ) zero_le_one).isPreconnected
  have himg : IsPreconnected ((fun ζ => ‖(φ ζ).1‖) '' sphere (0:ℂ) 1) :=
    hconn.image _ (hf_c.norm.mono hsph)
  by_cases hone : ∀ ζ ∈ sphere (0:ℂ) 1, ‖(φ ζ).1‖ = 1
  · have := maxmod _ hf_c hf_d 1 (fun z hz => (hone z hz).le) hζ0
    rw [hn] at this; norm_num at this
  · push_neg at hone
    obtain ⟨a, ha, ha1⟩ := hone
    have ha2 : ‖(φ a).1‖ = 2 := (hval a ha).resolve_left ha1
    have htwo : ∀ ζ ∈ sphere (0:ℂ) 1, ‖(φ ζ).1‖ = 2 := by
      intro ζ hζ
      rcases hval ζ hζ with h | h
      · exfalso
        have := himg.Icc_subset ⟨ζ, hζ, h⟩ ⟨a, ha, ha2⟩ (show (3/2:ℝ) ∈ Set.Icc 1 2 by constructor <;> norm_num)
        obtain ⟨w, hw, hw'⟩ := this
        rcases hval w hw with h | h <;> (simp only at hw'; rw [h] at hw'; norm_num at hw')
      · exact h
    have hneg : ∀ ζ ∈ sphere (0:ℂ) 1, (φ ζ).2.im < 0 := by
      intro ζ hζ
      rcases hmaps hζ with ⟨a, _⟩ | ⟨_, _, c⟩
      · have := htwo ζ hζ; rw [this] at a; norm_num at a
      · exact c
    have hne : (sphere (0:ℂ) 1).Nonempty := ⟨1, by simp⟩
    obtain ⟨ζm, hζm, hmax⟩ := (isCompact_sphere (0:ℂ) 1).exists_isMaxOn hne
      (Complex.continuous_im.comp_continuousOn (hg_c.mono hsph))
    set m := (φ ζm).2.im with hm
    have hmneg : m < 0 := hneg ζm hζm
    have hH_c : ContinuousOn (fun ζ => Complex.exp (-Complex.I * (φ ζ).2)) (closedBall (0:ℂ) 1) :=
      Complex.continuous_exp.comp_continuousOn (continuousOn_const.mul hg_c)
    have hH_d : DifferentiableOn ℂ (fun ζ => Complex.exp (-Complex.I * (φ ζ).2)) (ball (0:ℂ) 1) :=
      Complex.differentiable_exp.comp_differentiableOn (differentiableOn_const _ |>.mul hg_d)
    have := maxmod _ hH_c hH_d (Real.exp m) (by
      intro z hz
      rw [Complex.norm_exp]
      apply Real.exp_le_exp.2
      have := hmax hz
      simpa using this) hζ0
    rw [Complex.norm_exp, h2] at this
    simp at this
    have := (Real.exp_lt_one_iff).2 hmneg
    linarith

end PaperAudit.C22
