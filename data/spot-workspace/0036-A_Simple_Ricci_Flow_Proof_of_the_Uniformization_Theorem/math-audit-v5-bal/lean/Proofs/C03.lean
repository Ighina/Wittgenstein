import Mathlib

/-!
Claim C03 — equality case on the round sphere, §2, paper line 39.

Verbatim: "It is obvious that the equality can be achieved for ∀A ∈ (0,4π) on the round sphere"

Translation: the round sphere of area 4π (curvature κ = 1); a geodesic disk (spherical cap)
of geodesic radius ρ ∈ (0,π) has area A = 2π(1 − cos ρ) and boundary length L = 2π sin ρ.
The claim is that every A ∈ (0,4π) is the area of such a cap, and that the cap satisfies
equality in (2.3) with κ = 1: L² = 4πA − A².
Deviations from the paper: the cap area/perimeter formulas are standard and supplied by us.
-/

namespace PaperAudit.C03

open Real

def claim : Prop :=
  (∀ A : ℝ, 0 < A → A < 4 * π → ∃ ρ : ℝ, 0 < ρ ∧ ρ < π ∧ 2 * π * (1 - Real.cos ρ) = A) ∧
  (∀ ρ : ℝ, 0 < ρ → ρ < π →
    (2 * π * Real.sin ρ) ^ 2 = 4 * π * (2 * π * (1 - Real.cos ρ)) - (2 * π * (1 - Real.cos ρ)) ^ 2)

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

open Real in
theorem proved : claim := by
  have hpi := Real.pi_pos
  refine ⟨fun A hA hA4 => ?_, fun ρ h0 hπ => ?_⟩
  · have hx1 : 1 - A / (2 * π) < 1 := by
      have : 0 < A / (2 * π) := by positivity
      linarith
    have hx2 : -1 < 1 - A / (2 * π) := by
      have : A / (2 * π) < 2 := by
        rw [div_lt_iff₀ (by positivity)]; linarith
      linarith
    refine ⟨Real.arccos (1 - A / (2 * π)), Real.arccos_pos.mpr hx1,
      Real.arccos_lt_pi.mpr hx2, ?_⟩
    rw [Real.cos_arccos hx2.le hx1.le]
    field_simp
    ring
  · have := Real.sin_sq_add_cos_sq ρ
    have h : Real.sin ρ ^ 2 = 1 - Real.cos ρ ^ 2 := by linarith
    calc (2 * π * Real.sin ρ) ^ 2 = 4 * π ^ 2 * Real.sin ρ ^ 2 := by ring
      _ = _ := by rw [h]; ring

end PaperAudit.C03
