import Mathlib

/-!
Claim C23 — Example 3.13, paper line 173.

Verbatim: "In particular, DH(X) contains the torus 𝕋² given by |z₁| = |z₂| = 1. … It is a relatively
routine computation that DH(𝕋²) = 𝔻²."

Translation: 𝕋² = {|z₁| = |z₂| = 1} ⊂ ℂ × ℂ; 𝔻² is read as the CLOSED bidisc
{|z₁| ≤ 1, |z₂| ≤ 1} (with the open bidisc the equality is false: (1, 0) lies on the attached
disc ζ ↦ (1, ζ)). Analytic disc and DH as in eq. (2) / l. 85 (same definitions as C22).
Deviations from the paper: 𝔻² read as closed (assumptions.md); the paper's D in l. 85 is the
domain of a continuous disc, i.e. closed.
-/

namespace PaperAudit.C23

open Metric Set

/-- φ is an analytic disc attached to `X` (paper l. 85). -/
def IsAttachedDisc (X : Set (ℂ × ℂ)) (φ : ℂ → ℂ × ℂ) : Prop :=
  ContinuousOn φ (closedBall (0 : ℂ) 1) ∧ DifferentiableOn ℂ φ (ball (0 : ℂ) 1) ∧
    MapsTo φ (sphere (0 : ℂ) 1) X

/-- The disc hull, eq. (2). -/
def DH (X : Set (ℂ × ℂ)) : Set (ℂ × ℂ) :=
  {z | ∃ φ : ℂ → ℂ × ℂ, IsAttachedDisc X φ ∧ ∃ ζ ∈ closedBall (0 : ℂ) 1, φ ζ = z}

/-- The torus 𝕋². -/
def T2 : Set (ℂ × ℂ) := {z | ‖z.1‖ = 1 ∧ ‖z.2‖ = 1}

def claim : Prop :=
  DH T2 = {z | ‖z.1‖ ≤ 1 ∧ ‖z.2‖ ≤ 1}

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

open Metric Set

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
lemma exists_disc (a : ℂ) (ha : ‖a‖ ≤ 1) :
    ∃ g : ℂ → ℂ, ContinuousOn g (closedBall 0 1) ∧ DifferentiableOn ℂ g (ball 0 1) ∧
      MapsTo g (sphere 0 1) (sphere 0 1) ∧ g 0 = a := by
  rcases ha.lt_or_eq with h | h
  · have hden : ∀ ζ : ℂ, ‖ζ‖ ≤ 1 → 1 + (starRingEnd ℂ) a * ζ ≠ 0 := by
      intro ζ hζ h0
      have h1 : ‖(starRingEnd ℂ) a * ζ‖ < 1 := by
        rw [norm_mul, Complex.norm_conj]
        calc ‖a‖ * ‖ζ‖ ≤ ‖a‖ * 1 := by gcongr
          _ < 1 := by simpa using h
      have : (starRingEnd ℂ) a * ζ = -1 := by linear_combination h0
      rw [this] at h1
      simp at h1
    refine ⟨fun ζ => (ζ + a) / (1 + (starRingEnd ℂ) a * ζ), ?_, ?_, ?_, ?_⟩
    · apply ContinuousOn.div (by fun_prop) (by fun_prop)
      intro ζ hζ
      exact hden ζ (by simpa using hζ)
    · apply DifferentiableOn.div (by fun_prop) (by fun_prop)
      intro ζ hζ
      exact hden ζ (by simpa using (le_of_lt (by simpa using hζ : ‖ζ‖ < 1)))
    · intro ζ hζ
      have hz : ‖ζ‖ = 1 := by simpa using hζ
      have key : 1 + (starRingEnd ℂ) a * ζ = ζ * (starRingEnd ℂ (ζ + a)) := by
        have : ζ * (starRingEnd ℂ) ζ = 1 := by
          rw [Complex.mul_conj, Complex.normSq_eq_norm_sq, hz]; simp
        rw [map_add]; linear_combination -this
      simp only [mem_sphere_iff_norm, sub_zero, norm_div, key, norm_mul, hz, Complex.norm_conj,
        one_mul]
      have : ‖ζ + a‖ ≠ 0 := by
        intro h0
        have : ζ + a = 0 := norm_eq_zero.mp h0
        have h2 : ‖a‖ = 1 := by
          have : a = -ζ := by linear_combination this
          rw [this, norm_neg, hz]
        linarith
      exact div_self this
    · simp
  · exact ⟨fun _ => a, continuousOn_const, differentiableOn_const _,
      fun ζ _ => by simpa using h, rfl⟩

theorem proved : claim := by
  ext ⟨z1, z2⟩
  constructor
  · rintro ⟨φ, ⟨hc, hd, hm⟩, ζ, hζ, hz⟩
    rw [← hz]
    have bound : ∀ (ψ : ℂ → ℂ), ContinuousOn ψ (closedBall 0 1) → DifferentiableOn ℂ ψ (ball 0 1) →
        (∀ ζ ∈ sphere (0:ℂ) 1, ‖ψ ζ‖ = 1) → ∀ ζ ∈ closedBall (0:ℂ) 1, ‖ψ ζ‖ ≤ 1 := by
      intro ψ h1 h2 h3 ζ hζ
      refine Complex.norm_le_of_forall_mem_frontier_norm_le (U := ball 0 1) Metric.isBounded_ball
        ⟨h2, by rwa [closure_ball _ one_ne_zero]⟩ ?_ (by rwa [closure_ball _ one_ne_zero])
      intro w hw
      rw [frontier_ball _ one_ne_zero] at hw
      exact (h3 w hw).le
    refine ⟨bound (fun ζ => (φ ζ).1) (continuousOn_fst.comp hc (mapsTo_univ _ _)) ?_ ?_ ζ hζ,
      bound (fun ζ => (φ ζ).2) (continuousOn_snd.comp hc (mapsTo_univ _ _)) ?_ ?_ ζ hζ⟩
    · exact differentiableOn_fst.comp hd (mapsTo_univ _ _)
    · intro w hw; exact (hm hw).1
    · exact differentiableOn_snd.comp hd (mapsTo_univ _ _)
    · intro w hw; exact (hm hw).2
  · rintro ⟨h1, h2⟩
    obtain ⟨g1, c1, d1, m1, e1⟩ := exists_disc z1 h1
    obtain ⟨g2, c2, d2, m2, e2⟩ := exists_disc z2 h2
    refine ⟨fun ζ => (g1 ζ, g2 ζ), ⟨c1.prodMk c2, d1.prodMk d2, ?_⟩, 0, by simp, ?_⟩
    · intro ζ hζ
      exact ⟨by simpa using m1 hζ, by simpa using m2 hζ⟩
    · simp [e1, e2]

end PaperAudit.C23
