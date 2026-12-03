import Mathlib

/-!
Claim C08 — Remark 2.2, §2, paper line 47.

Verbatim: "The first order expansion L = √(4πA − κA²) = √(4πA − κA³/(4√π)) + o(A²) as A → 0 of (2.3)"

Translation: for the curvature maximum κ (κ ≥ 1 on a sphere of area 4π, by Gauss–Bonnet, l. 45),
  √(4πA − κA²) − √(4πA − κA³/(4√π)) = o(A²) as A → 0⁺,
rendered with `Asymptotics.IsLittleO` along `𝓝[>] 0`.
Deviations from the paper: κ ≥ 1 (l. 45).
-/

namespace PaperAudit.C08

open Real Filter Asymptotics

def claim : Prop :=
  ∀ κ : ℝ, 1 ≤ κ →
    (fun A : ℝ => Real.sqrt (4 * π * A - κ * A ^ 2)
        - Real.sqrt (4 * π * A - κ * A ^ 3 / (4 * Real.sqrt π)))
      =o[nhdsWithin 0 (Set.Ioi 0)] (fun A : ℝ => A ^ 2)

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

open Real Filter Asymptotics in
theorem refuted : ¬ claim := by
  intro h
  have h1 := (h 1 le_rfl).def (c := 1) one_pos
  obtain ⟨A, hA, hA0⟩ := (h1.and (Ioo_mem_nhdsGT (show (0:ℝ) < 1/1000 by norm_num))).exists
  obtain ⟨hA1, hA2⟩ := hA0
  have hpi := Real.pi_gt_three
  have hpi4 := Real.pi_lt_four
  set s := Real.sqrt Real.pi with hs
  have hs2 : s ^ 2 = Real.pi := Real.sq_sqrt (by positivity)
  have hs0 : 0 < s := Real.sqrt_pos.mpr (by positivity)
  have hs1 : 1 < s := by nlinarith
  have hc : A ^ 3 / (4 * s) ≤ A ^ 2 / 2 := by
    rw [div_le_iff₀ (by positivity)]; nlinarith [sq_nonneg A, mul_pos hA1 hA1]
  have hc0 : 0 ≤ A ^ 3 / (4 * s) := by positivity
  have hP : 0 ≤ 4 * Real.pi * A - 1 * A ^ 2 := by nlinarith
  have hQ : 0 ≤ 4 * Real.pi * A - 1 * A ^ 3 / (4 * s) := by
    have : 1 * A ^ 3 / (4 * s) = A ^ 3 / (4 * s) := by ring
    rw [this]; nlinarith
  set r := Real.sqrt (4 * Real.pi * A - 1 * A ^ 2) with hr
  set q := Real.sqrt (4 * Real.pi * A - 1 * A ^ 3 / (4 * s)) with hq
  have hr2 : r ^ 2 = 4 * Real.pi * A - 1 * A ^ 2 := Real.sq_sqrt hP
  have hq2 : q ^ 2 = 4 * Real.pi * A - 1 * A ^ 3 / (4 * s) := Real.sq_sqrt hQ
  have hr0 : 0 ≤ r := Real.sqrt_nonneg _
  have hq0 : 0 ≤ q := Real.sqrt_nonneg _
  have hrl : r < 1 / 4 := by nlinarith
  have hq16 : q ^ 2 < 1 / 16 := by rw [hq2, one_mul]; nlinarith [mul_lt_mul_of_pos_right hpi4 hA1]
  have hql : q < 1 / 4 := by nlinarith
  have hA' : |r - q| ≤ A ^ 2 := by
    have := hA
    simp only [Real.norm_eq_abs, one_mul] at this
    rwa [abs_of_nonneg (by positivity : (0:ℝ) ≤ A ^ 2)] at this
  have hqr : q - r ≤ A ^ 2 := by
    have := neg_abs_le (r - q); linarith
  have hpos : 0 < A ^ 2 := by positivity
  have key : (q - r) * (q + r) = A ^ 2 - A ^ 3 / (4 * s) := by
    have : (q - r) * (q + r) = q ^ 2 - r ^ 2 := by ring
    rw [this, hq2, hr2]; ring
  have h3 := mul_le_mul_of_nonneg_right hqr (by linarith : (0:ℝ) ≤ q + r)
  have h4 := mul_lt_mul_of_pos_left (by linarith : q + r < 1 / 2) hpos
  nlinarith

end PaperAudit.C08
