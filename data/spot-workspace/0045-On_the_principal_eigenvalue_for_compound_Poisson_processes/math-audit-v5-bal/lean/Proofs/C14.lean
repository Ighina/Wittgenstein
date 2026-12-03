import Mathlib

/-!
Claim C14 — Lemma 4.5, second equality of the displayed limit, §4.1, paper lines 234–236.

Verbatim: "= \frac{1}{|D|} \int_D \mathbb{P}_x(J_1 \in D) dx = \frac{1}{|D|} \int_D \int_D j(x+u) du\, dx."

Translation:
* ℝ^d with Lebesgue measure is rendered as a nontrivial finite-dimensional real normed space `E`
  with an additive Haar measure `μ`; every such pair is linearly isomorphic to (ℝ^d, c·Lebesgue),
  d ≥ 1, and both sides of the identity transform identically under that isomorphism and scaling.
* `P_x(J₁ ∈ D)` is the probability that the walk started at x is in D after one jump,
  `P(x + J₁ ∈ D) = ∫_D j(u - x) du` (P_x = law started at x, l. 25; this is the reading under
  which α of l. 267 matches Theorem 2.1).
* Condition 4.1 (l. 161): j is a symmetric probability density: `0 ≤ j`, integrable, `∫ j = 1`,
  `j (-x) = j x`.
* |D| is `(μ D).toReal`; D bounded, open (l. 232) and nonempty (implicit: |D| > 0).
Deviations from the paper: `D.Nonempty` (implicit, needed for 1/|D|).
-/

namespace PaperAudit.C14

open MeasureTheory

def claim : Prop :=
  ∀ (E : Type) [NormedAddCommGroup E] [NormedSpace ℝ E] [FiniteDimensional ℝ E] [Nontrivial E]
    [MeasurableSpace E] [BorelSpace E] (μ : Measure E) [μ.IsAddHaarMeasure]
    (j : E → ℝ) (D : Set E),
    (∀ x, 0 ≤ j x) → Integrable j μ → ∫ x, j x ∂μ = 1 → (∀ x, j (-x) = j x) →
    IsOpen D → Bornology.IsBounded D → D.Nonempty →
    (1 / (μ D).toReal) * ∫ x in D, (∫ u in D, j (u - x) ∂μ) ∂μ =
      (1 / (μ D).toReal) * ∫ x in D, (∫ u in D, j (x + u) ∂μ) ∂μ

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

open Set MeasureTheory in
theorem refuted : ¬ claim := by
  intro hc
  let j : ℝ → ℝ := (Icc (-1 : ℝ) 1).indicator (fun _ => (1/2 : ℝ))
  have hj0 : ∀ x, 0 ≤ j x := fun x => by
    simp only [j, Set.indicator]; split_ifs <;> norm_num
  have hjint : Integrable j volume := by
    simp only [j]
    rw [integrable_indicator_iff measurableSet_Icc]
    exact integrableOn_const (by simp)
  have hj1 : ∫ x, j x = 1 := by
    simp only [j]
    rw [integral_indicator measurableSet_Icc, setIntegral_const]
    simp [Real.volume_real_Icc]; norm_num
  have hjs : ∀ x, j (-x) = j x := fun x => by
    simp only [j, Set.indicator, Set.mem_Icc]
    have : (-1 ≤ -x ∧ -x ≤ 1) ↔ (-1 ≤ x ∧ x ≤ 1) := by
      constructor <;> rintro ⟨a, b⟩ <;> constructor <;> linarith
    simp only [this]
  have h := hc ℝ volume j (Ioo 1 2) hj0 hjint hj1 hjs isOpen_Ioo
    (Metric.isBounded_Ioo 1 2) ⟨3/2, by norm_num⟩
  have hv : (volume (Ioo (1:ℝ) 2)).toReal = 1 := by simp; norm_num
  have e1 : ∀ x ∈ Ioo (1:ℝ) 2, ∫ u in Ioo (1:ℝ) 2, j (u - x) = 1/2 := by
    intro x hx
    have : ∫ u in Ioo (1:ℝ) 2, j (u - x) = ∫ u in Ioo (1:ℝ) 2, (1/2 : ℝ) := by
      refine setIntegral_congr_fun measurableSet_Ioo (fun u hu => ?_)
      simp only [j, Set.indicator, Set.mem_Icc]
      rw [if_pos]
      constructor <;> linarith [hu.1, hu.2, hx.1, hx.2]
    rw [this]; norm_num
  have e2 : ∀ x ∈ Ioo (1:ℝ) 2, ∫ u in Ioo (1:ℝ) 2, j (x + u) = 0 := by
    intro x hx
    have : ∫ u in Ioo (1:ℝ) 2, j (x + u) = ∫ u in Ioo (1:ℝ) 2, (0 : ℝ) := by
      refine setIntegral_congr_fun measurableSet_Ioo (fun u hu => ?_)
      simp only [j, Set.indicator, Set.mem_Icc]
      rw [if_neg]
      rintro ⟨a, b⟩
      linarith [hu.1, hu.2, hx.1, hx.2]
    rw [this]; norm_num
  rw [setIntegral_congr_fun measurableSet_Ioo e1, setIntegral_congr_fun measurableSet_Ioo e2] at h
  simp at h; norm_num at h

end PaperAudit.C14
