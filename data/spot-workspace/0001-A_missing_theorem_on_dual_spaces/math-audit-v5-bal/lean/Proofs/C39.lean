import Mathlib

/-!
Claim C39 — Remark 3 after Theorem 4.1, §4, paper line 221.

Verbatim: "Indeed if J : C(K, ℝ) → C(K, ℝ) is a surjective isometric antisymmetry then by the
Banach-Stone theorem it is of form u·(f∘τ) for a unimodular u. We also need
|1/√2 + 1/√2 u(·)| ≤ 1, which forces u = −1. Since J²(1) = −1 we have u·(u∘τ) = −1, a
contradiction."

Translation: K a nonempty type (the compact space; continuity plays no role in this step),
`u : K → ℝ` unimodular (`|u k| = 1`), `τ : K → K`. The sup-norm bound
`‖1/√2 + (1/√2)u‖∞ ≤ 1` is stated pointwise. Conclusion: `u = −1` everywhere, and then
`u·(u∘τ) = −1` cannot hold.
Deviations from the paper: `Nonempty K` (implicit: C(K, ℝ) ≠ (0)). The Banach–Stone
representation of J is cited by the paper, not formalised.
-/

namespace PaperAudit.C39

def claim : Prop :=
  ∀ (K : Type) [Nonempty K] (u : K → ℝ) (τ : K → K),
    (∀ k, |u k| = 1) →
    (∀ k, |1 / Real.sqrt 2 + 1 / Real.sqrt 2 * u k| ≤ 1) →
    (∀ k, u k = -1) ∧ ¬ (∀ k, u k * u (τ k) = -1)

end PaperAudit.C39

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C39.lean): DO NOT EDIT ====

namespace PaperAudit.C39

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro K _ u τ h1 h2
  have h3 : ∀ k, u k = -1 := by
    intro k
    rcases abs_eq (by norm_num : (0:ℝ) ≤ 1) |>.mp (h1 k) with h | h
    · exfalso
      have := h2 k
      rw [h] at this
      have hs : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
      have hp : 0 < Real.sqrt 2 := by positivity
      have e : 1 / Real.sqrt 2 + 1 / Real.sqrt 2 * 1 = Real.sqrt 2 := by field_simp; linarith
      have hgt : (1:ℝ) < Real.sqrt 2 := by nlinarith
      rw [e, abs_of_pos hp] at this
      linarith
    · exact h
  refine ⟨h3, ?_⟩
  intro h
  obtain ⟨k⟩ := ‹Nonempty K›
  have := h k
  rw [h3 k, h3 (τ k)] at this
  norm_num at this

end PaperAudit.C39
