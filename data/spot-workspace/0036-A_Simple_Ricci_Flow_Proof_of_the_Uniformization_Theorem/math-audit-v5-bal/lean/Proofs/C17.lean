import Mathlib

/-!
Claim C17 — choice of A sufficiently small, §3 proof of Theorem 3.2, lines 91–93.

Verbatim: "since the inequality (2.4) is tight for A → 0, we can choose A sufficiently small such that
(4πA − κ(T)A²)/(4πA − A²) ≥ 1/(1 + e^{−BT−C})"

Translation: the displayed inequality involves only A, κ0 = κ(0), κT = κ(T), T, with
B = B(A) = (A² + (4π−A)²)/(A(4π−A)) (l. 71) and e^{−C} = E(A) = (κ0−1)A²/(4πA − κ0A²) (l. 87),
so e^{−BT−C} = e^{−B(A)T}·E(A). "Sufficiently small" is read as "for all sufficiently small A > 0"
(∀ᶠ A in 𝓝[>] 0), since the proof subsequently lets A → 0 in the resulting inequality (3.3), l. 99.
Hypotheses: those in force at this point of the proof: κ(0) > 1 (implicit, needed for C to be
defined, l. 87), T > 0 and κ(T) − 1 > (κ(0) − 1)e^{−2T} (contradiction hypothesis, l. 85).
The domain restriction A < min{4π/κ0, 4π/κT} (l. 87) is automatic for small A.
-/

namespace PaperAudit.C17

open Real Filter

/-- B(A), paper line 71. -/
noncomputable def B (A : ℝ) : ℝ := (A ^ 2 + (4 * π - A) ^ 2) / (A * (4 * π - A))

/-- e^{−C} as a function of A, paper line 87. -/
noncomputable def E (κ0 A : ℝ) : ℝ := (κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2)

def claim : Prop :=
  ∀ (κ0 κT T : ℝ), 1 < κ0 → 0 < T → κT - 1 > (κ0 - 1) * Real.exp (-2 * T) →
    ∀ᶠ A in nhdsWithin (0 : ℝ) (Set.Ioi 0),
      (4 * π * A - κT * A ^ 2) / (4 * π * A - A ^ 2)
        ≥ 1 / (1 + Real.exp (-B A * T) * E κ0 A)

end PaperAudit.C17

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C17.lean): DO NOT EDIT ====

namespace PaperAudit.C17

open Real Filter in
theorem refuted : ¬ claim := by
  intro h
  have h1 := h 2 2 1 (by norm_num) (by norm_num) (by
    have : Real.exp (-2 * 1) < 1 := Real.exp_lt_one_iff.mpr (by norm_num)
    linarith)
  obtain ⟨A, hA, hA0⟩ := (h1.and (Ioo_mem_nhdsGT (show (0:ℝ) < 1 by norm_num))).exists
  obtain ⟨hA1, hA2⟩ := hA0
  have hpi := Real.pi_gt_three
  have hb : 0 < 4 * Real.pi * A - A ^ 2 := by nlinarith
  have ha : 0 < 4 * Real.pi * A - 2 * A ^ 2 := by nlinarith
  have hBpos : 0 < A * (4 * Real.pi - A) := by nlinarith
  have hB2 : 2 ≤ B A := by
    unfold B
    rw [le_div_iff₀ hBpos]
    nlinarith [sq_nonneg (4 * Real.pi - 2 * A)]
  set u := Real.exp (-B A * 1) with hu
  have hu1 : u * Real.exp (B A) = 1 := by
    rw [hu, ← Real.exp_add]; simp
  have hexp : B A + 1 ≤ Real.exp (B A) := Real.add_one_le_exp _
  have hu0 : 0 < u := Real.exp_pos _
  have hu3 : u ≤ 1 / 3 := by nlinarith
  have hE : E 2 A = A ^ 2 / (4 * Real.pi * A - 2 * A ^ 2) := by
    unfold E; ring
  rw [hE] at hA
  have hq : 0 < 1 + u * (A ^ 2 / (4 * Real.pi * A - 2 * A ^ 2)) := by positivity
  rw [ge_iff_le, div_le_div_iff₀ hq hb] at hA
  have : (4 * Real.pi * A - 2 * A ^ 2) * (u * (A ^ 2 / (4 * Real.pi * A - 2 * A ^ 2))) = u * A ^ 2 := by
    rw [mul_left_comm, mul_div_cancel₀ _ ha.ne']
  nlinarith [sq_pos_of_pos hA1]

end PaperAudit.C17
