import Mathlib

/-!
Claim C06 — Lemma 1 (positive definiteness of the trivial extension, via
[13, Theorem 32.43(a)]), paper lines 84–86.

Verbatim: "It is positive definite by [13, Theorem 32.43(a)]."

Translation: positive definite as at l. 58–62 (complex coefficients, ℂ's partial order);
φ : H → ℝ is real-valued as in the class 𝒢 (l. 17), viewed in ℂ. H is an additive subgroup
of the additive commutative group G (the paper's H is open; positive definiteness is
purely algebraic, so no topology is needed for this part).
Deviations from the paper: openness of H dropped (not used by this property; the claim
is therefore at least as strong as the paper's).
-/

namespace PaperAudit.C06

open ComplexOrder in
/-- Positive definiteness, paper l. 58–62 (ℂ ordered by `ComplexOrder`). -/
def PosDef {G : Type} [AddCommGroup G] (f : G → ℂ) : Prop :=
  ∀ (n : ℕ) (c : Fin n → ℂ) (x : Fin n → G),
    (0 : ℂ) ≤ ∑ i, ∑ j, c i * (starRingEnd ℂ) (c j) * f (x i - x j)

open Classical in
/-- Trivial extension, paper l. 74–82. -/
noncomputable def trivExt {G : Type} [AddCommGroup G] (H : AddSubgroup G) (φ : H → ℝ) :
    G → ℝ :=
  fun g => if h : g ∈ H then φ ⟨g, h⟩ else 0

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] (H : AddSubgroup G) (φ : H → ℝ),
    PosDef (fun x : H => (φ x : ℂ)) → PosDef (fun g : G => (trivExt H φ g : ℂ))

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open ComplexOrder in
theorem posDef_finset {G : Type} [AddCommGroup G] (f : G → ℂ) (hf : PosDef f)
    {ι : Type} [DecidableEq ι] (s : Finset ι) (c : ι → ℂ) (x : ι → G) :
    (0 : ℂ) ≤ ∑ i ∈ s, ∑ j ∈ s, c i * (starRingEnd ℂ) (c j) * f (x i - x j) := by
  have e := s.equivFin
  have h := hf s.card (fun k => c (e.symm k)) (fun k => x (e.symm k))
  have h2 : ∑ i ∈ s, ∑ j ∈ s, c i * (starRingEnd ℂ) (c j) * f (x i - x j)
      = ∑ k : Fin s.card, ∑ l : Fin s.card,
        c (e.symm k) * (starRingEnd ℂ) (c (e.symm l)) * f (x (e.symm k) - x (e.symm l)) := by
    rw [← Finset.sum_coe_sort s]
    simp_rw [← Finset.sum_coe_sort s (fun j => c _ * (starRingEnd ℂ) (c j) * f (x _ - x j))]
    rw [← Equiv.sum_comp e.symm]
    refine Finset.sum_congr rfl fun k _ => ?_
    rw [← Equiv.sum_comp e.symm]
  rw [h2]; exact h

open ComplexOrder in
theorem proved : claim := by
  classical
  intro G _ H φ hφ n c x
  set T : Fin n → Fin n → ℂ := fun i j =>
    c i * (starRingEnd ℂ) (c j) * ((trivExt H φ (x i - x j) : ℝ) : ℂ) with hT
  let cls : Fin n → G ⧸ H := fun i => (x i : G ⧸ H)
  have hzero : ∀ i j, cls i ≠ cls j → T i j = 0 := by
    intro i j hij
    have : x i - x j ∉ H := by
      intro hm
      apply hij
      simp only [cls]
      rw [QuotientAddGroup.eq]
      have e : -x i + x j = -(x i - x j) := by abel
      rw [e]; exact H.neg_mem hm
    simp [hT, trivExt, this]
  have step1 : ∑ i, ∑ j, T i j = ∑ i, ∑ j ∈ Finset.univ.filter (fun j => cls j = cls i), T i j := by
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_filter]
    refine Finset.sum_congr rfl fun j _ => ?_
    by_cases h : cls j = cls i
    · simp [h]
    · simp [h, hzero i j (Ne.symm h)]
  have step2 : ∑ i, ∑ j ∈ Finset.univ.filter (fun j => cls j = cls i), T i j
      = ∑ q ∈ Finset.univ.image cls, ∑ i ∈ Finset.univ.filter (fun i => cls i = q),
          ∑ j ∈ Finset.univ.filter (fun j => cls j = cls i), T i j := by
    rw [Finset.sum_fiberwise_of_maps_to (g := cls)]
    intro i _; exact Finset.mem_image_of_mem _ (Finset.mem_univ i)
  show (0:ℂ) ≤ ∑ i, ∑ j, T i j
  rw [step1, step2]
  refine Finset.sum_nonneg fun q _ => ?_
  set r : G := Quotient.out q with hr
  have hmem : ∀ i, cls i = q → x i - r ∈ H := by
    intro i hi
    have h1 : (x i : G ⧸ H) = (r : G ⧸ H) := by
      rw [hr]; exact hi.trans (Quotient.out_eq' q).symm
    rw [QuotientAddGroup.eq] at h1
    have := H.neg_mem h1
    simpa [sub_eq_add_neg, add_comm] using this
  let y : Fin n → H := fun i => if h : x i - r ∈ H then ⟨x i - r, h⟩ else 0
  have hy : ∀ i, cls i = q → ((y i : H) : G) = x i - r := by
    intro i hi
    simp [y, hmem i hi]
  have key := posDef_finset (fun z : H => (φ z : ℂ)) hφ
    (Finset.univ.filter (fun i => cls i = q)) c y
  refine le_of_le_of_eq key ?_
  refine Finset.sum_congr rfl fun i hi => ?_
  have hi' : cls i = q := (Finset.mem_filter.mp hi).2
  rw [hi']
  refine Finset.sum_congr rfl fun j hj => ?_
  have hj' : cls j = q := (Finset.mem_filter.mp hj).2
  have hxy : x i - x j = ((y i - y j : H) : G) := by
    rw [AddSubgroup.coe_sub, hy i hi', hy j hj']; abel
  have hmm : x i - x j ∈ H := by rw [hxy]; exact (y i - y j).2
  simp only [hT, trivExt, dif_pos hmm]
  have hh : (⟨x i - x j, hmm⟩ : H) = y i - y j := Subtype.ext hxy
  rw [hh]

end PaperAudit.C06
