import Mathlib

/-!
Claim C18 — rearrangement to (3.3), §3 proof of Theorem 3.2, lines 95–98.

Verbatim: "putting e^{−C} = (κ(0) − 1)A²/(4πA − κ(0)A²) back into the above inequality and
rearranging the terms yield e^{−BT} · (4πA − κ(T)A²)/(4πA − κ(0)A²) ≥ (κ(T) − 1)/(κ(0) − 1)."

Translation: an implication between real inequalities for arbitrary real B, T; e^{−BT−C} is
e^{−BT}·E with E the prescribed value of e^{−C}.
Deviations from the paper: κ0 > 1 (implicit, l. 87); 0 < κT (κ ≥ 1 by Gauss–Bonnet, l. 45) so that
4π/κT is meaningful; A ∈ (0, min{4π/κ0, 4π/κT}) (l. 87).
-/

namespace PaperAudit.C18

open Real

def claim : Prop :=
  ∀ (κ0 κT A B T : ℝ), 1 < κ0 → 0 < κT → 0 < A → A < 4 * π / κ0 → A < 4 * π / κT →
    (4 * π * A - κT * A ^ 2) / (4 * π * A - A ^ 2)
        ≥ 1 / (1 + Real.exp (-B * T) * ((κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2))) →
    Real.exp (-B * T) * ((4 * π * A - κT * A ^ 2) / (4 * π * A - κ0 * A ^ 2))
        ≥ (κT - 1) / (κ0 - 1)

end PaperAudit.C18

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro κ0 κT A B T hκ0 hκT hA hA0 hAT h
  have hk : 0 < κ0 := by linarith
  have h1 : κ0 * A < 4 * Real.pi := by
    rw [lt_div_iff₀ hk] at hA0; linarith
  have h2 : κT * A < 4 * Real.pi := by
    rw [lt_div_iff₀ hκT] at hAT; linarith
  have hD1 : 0 < 4 * Real.pi * A - κ0 * A ^ 2 := by nlinarith
  have hD : 0 < 4 * Real.pi * A - A ^ 2 := by nlinarith
  have hx := Real.exp_pos (-B * T)
  have ha : 0 < κ0 - 1 := by linarith
  set x := Real.exp (-B * T)
  set D1 := 4 * Real.pi * A - κ0 * A ^ 2 with hD1def
  set D := 4 * Real.pi * A - A ^ 2 with hDdef
  set N := 4 * Real.pi * A - κT * A ^ 2 with hNdef
  have hE : 0 < (κ0 - 1) * A ^ 2 / D1 := by positivity
  have hxE : 0 < 1 + x * ((κ0 - 1) * A ^ 2 / D1) := by positivity
  rw [ge_iff_le, div_le_div_iff₀ hxE hD] at h
  have hND : N = D - (κT - 1) * A ^ 2 := by simp only [hNdef, hDdef]; ring
  have hkey : (κT - 1) * A ^ 2 ≤ N * (x * ((κ0 - 1) * A ^ 2 / D1)) := by
    rw [hND] at h ⊢; nlinarith
  have hA2 : 0 < A ^ 2 := by positivity
  rw [ge_iff_le, div_le_iff₀ ha]
  have : A ^ 2 * (κT - 1) ≤ A ^ 2 * (x * (N / D1) * (κ0 - 1)) := by
    calc A ^ 2 * (κT - 1) = (κT - 1) * A ^ 2 := by ring
      _ ≤ _ := hkey
      _ = _ := by field_simp
  exact le_of_mul_le_mul_left this hA2

end PaperAudit.C18
