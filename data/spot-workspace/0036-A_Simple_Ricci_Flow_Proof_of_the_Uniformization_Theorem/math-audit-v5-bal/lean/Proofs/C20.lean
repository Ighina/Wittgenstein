import Mathlib

/-!
Claim C20 — letting A → 0 in (3.3), §3 proof of Theorem 3.2, lines 99–103.

Verbatim: "Since B = … ≥ 2 and κ(T) − 1 > (κ(0) − 1)e^{−2T}, let A → 0 in (3.3) we get
e^{−2T} ≥ e^{−BT}·1 ≥ (κ(T) − 1)/(κ(0) − 1) > e^{−2T}"

Translation: the derivation "(3.3) for all sufficiently small A ⇒ (κT − 1)/(κ0 − 1) ≤ e^{−2T}",
with B = B(A) (l. 71) depending on A. Combined with the contradiction hypothesis this gives the
contradiction of l. 101–103.
Deviations from the paper: κ0 > 1 (implicit, l. 87); T > 0 (l. 85).
-/

namespace PaperAudit.C20

open Real Filter

/-- B(A), paper line 71. -/
noncomputable def B (A : ℝ) : ℝ := (A ^ 2 + (4 * π - A) ^ 2) / (A * (4 * π - A))

def claim : Prop :=
  ∀ (κ0 κT T : ℝ), 1 < κ0 → 0 < T →
    (∀ᶠ A in nhdsWithin (0 : ℝ) (Set.Ioi 0),
      Real.exp (-B A * T) * ((4 * π * A - κT * A ^ 2) / (4 * π * A - κ0 * A ^ 2))
        ≥ (κT - 1) / (κ0 - 1)) →
    (κT - 1) / (κ0 - 1) ≤ Real.exp (-2 * T)

end PaperAudit.C20

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C20.lean): DO NOT EDIT ====

namespace PaperAudit.C20

open Real Filter in
theorem proved : claim := by
  intro κ0 κT T h1 hT h
  have hpi := Real.pi_pos
  have hr : Tendsto (fun A : ℝ => Real.exp (-2 * T) * ((4 * π - κT * A) / (4 * π - κ0 * A)))
      (nhdsWithin (0 : ℝ) (Set.Ioi 0)) (nhds (Real.exp (-2 * T) * 1)) := by
    have hc : ContinuousAt (fun A : ℝ => Real.exp (-2 * T) * ((4 * π - κT * A) / (4 * π - κ0 * A))) 0 := by
      apply ContinuousAt.mul continuousAt_const
      apply ContinuousAt.div (by fun_prop) (by fun_prop)
      simp
    have := hc.tendsto.mono_left (nhdsWithin_le_nhds (s := Set.Ioi (0:ℝ)))
    simpa [hpi.ne'] using this
  rw [mul_one] at hr
  have hδ : 0 < 4 * π / (|κ0| + |κT| + 1) := by positivity
  have hev := h.and (Ioo_mem_nhdsGT hδ)
  refine ge_of_tendsto hr ?_
  filter_upwards [hev] with A ⟨hA, hA0, hAδ⟩
  have hden : 0 < |κ0| + |κT| + 1 := by positivity
  have hAl : A * (|κ0| + |κT| + 1) < 4 * π := by
    rwa [lt_div_iff₀ hden] at hAδ
  have h0 := le_abs_self κ0
  have h0' := le_abs_self κT
  have hk0 : 0 < 4 * π - κ0 * A := by nlinarith [abs_nonneg κ0, abs_nonneg κT]
  have hkT : 0 < 4 * π - κT * A := by nlinarith [abs_nonneg κ0, abs_nonneg κT]
  have hA4 : A < 4 * π := by nlinarith [abs_nonneg κ0, abs_nonneg κT]
  have hrr : (4 * π * A - κT * A ^ 2) / (4 * π * A - κ0 * A ^ 2)
      = (4 * π - κT * A) / (4 * π - κ0 * A) := by
    rw [show 4 * π * A - κT * A ^ 2 = A * (4 * π - κT * A) by ring,
      show 4 * π * A - κ0 * A ^ 2 = A * (4 * π - κ0 * A) by ring,
      mul_div_mul_left _ _ hA0.ne']
  rw [hrr] at hA
  have hB : 2 ≤ B A := by
    unfold B
    have hBpos : 0 < A * (4 * π - A) := by nlinarith
    rw [le_div_iff₀ hBpos]
    nlinarith [sq_nonneg (4 * π - 2 * A)]
  have hex : Real.exp (-B A * T) ≤ Real.exp (-2 * T) :=
    Real.exp_le_exp.mpr (by nlinarith)
  have hq : 0 ≤ (4 * π - κT * A) / (4 * π - κ0 * A) := by positivity
  exact hA.trans (mul_le_mul_of_nonneg_right hex hq)

end PaperAudit.C20
