import Mathlib

/-!
Claim C25 — Example 3.14, eq. (11), paper lines 184–192.

Verbatim: "X = {z ∈ ℂ³ : z₁ = tζ, z₂ = 0, z₃ = e^{iπt}, ζ ∈ ∂𝔻, t ∈ [0, 1]}
∪ {z ∈ ℂ³ : z₁ = 0, z₂ = tζ, z₃ = e^{-iπt}, ζ ∈ ∂𝔻, t ∈ [0, 1]}.    (11)
… The point (0, 0, −1) is in SADH_q(X) but not in X."

Translation: ℂ³ is `ℂ × ℂ × ℂ`; e^{iπt} is `Complex.exp (↑(π * t) * I)`; ∂𝔻 = {‖ζ‖ = 1}.
Only the assertion "(0, 0, −1) ∉ X" is formalised here (the SADH membership is C26/C27).
Deviations from the paper: none.
-/

namespace PaperAudit.C25

open Complex

/-- The set `X` of eq. (11). -/
def X : Set (ℂ × ℂ × ℂ) :=
  {z | ∃ t : ℝ, t ∈ Set.Icc (0 : ℝ) 1 ∧ ∃ ζ : ℂ, ‖ζ‖ = 1 ∧
      z = ((t : ℂ) * ζ, 0, Complex.exp (((Real.pi * t : ℝ) : ℂ) * I))} ∪
  {z | ∃ t : ℝ, t ∈ Set.Icc (0 : ℝ) 1 ∧ ∃ ζ : ℂ, ‖ζ‖ = 1 ∧
      z = (0, (t : ℂ) * ζ, Complex.exp (-(((Real.pi * t : ℝ) : ℂ) * I)))}

def claim : Prop :=
  ((0 : ℂ), (0 : ℂ), (-1 : ℂ)) ∉ X

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

theorem proved : claim := by
  intro h
  have key : ∀ (t : ℝ) (ζ : ℂ), ‖ζ‖ = 1 → (t : ℂ) * ζ = 0 → t = 0 := by
    intro t ζ hζ h0
    rcases mul_eq_zero.1 h0 with h | h
    · exact_mod_cast h
    · simp [h] at hζ
  rcases h with ⟨t, _, ζ, hζ, h⟩ | ⟨t, _, ζ, hζ, h⟩
  · simp only [Prod.mk.injEq] at h
    obtain ⟨h1, -, h3⟩ := h
    have := key t ζ hζ h1.symm
    subst this
    simp at h3
    have := congrArg Complex.re h3
    norm_num at this
  · simp only [Prod.mk.injEq] at h
    obtain ⟨-, h2, h3⟩ := h
    have := key t ζ hζ h2.symm
    subst this
    simp at h3
    have := congrArg Complex.re h3
    norm_num at this

end PaperAudit.C25
