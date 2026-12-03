import Mathlib

/-!
Claim C19 — Lemma 4.1, paper line 78.

Verbatim: "Lemma 4.1. It holds that ∑_{j ∈ [n]} |S̃_j \ S_{j-1}| ≤ (d_max + 1)^m."

Translation: The multi-machine DP display (l. 72) is not printed; it is reconstructed from l. 72–74
("the i-th entry of each vector corresponds to the i-th machine"; "apply our trimming
strategy point-wise, for each of the m (independent) entries"): S_0 = {0},
S̃_j = ⋃_k ((S_{j-1} ∩ {y | y_k + p_j ≤ d_j}) + p_j e_k), S_j = S̃_j ∪ S_{j-1}.
Deviations from the paper: the DP reconstruction above.
-/

namespace PaperAudit.C19

/-- Multi-machine `S̃` (l. 74, trimming point-wise): add the job `(p, d)` to some machine
`k` whose load stays `≤ d`. -/
def mTildeOf (m p d : ℕ) (S : Set (Fin m → ℕ)) : Set (Fin m → ℕ) :=
  {x | ∃ k : Fin m, ∃ y ∈ S, y k + p ≤ d ∧ x = Function.update y k (y k + p)}

/-- Multi-machine sets: `S_0 = {0}`, `S_j = S̃_j ∪ S_{j-1}`. -/
def mS (m : ℕ) (p d : ℕ → ℕ) : ℕ → Set (Fin m → ℕ)
  | 0 => {0}
  | j + 1 => mTildeOf m (p (j + 1)) (d (j + 1)) (mS m p d j) ∪ mS m p d j

/-- `S̃_j` for `j ≥ 1`. -/
def mTildeS (m : ℕ) (p d : ℕ → ℕ) (j : ℕ) : Set (Fin m → ℕ) :=
  mTildeOf m (p j) (d j) (mS m p d (j - 1))

/-- `d_max = max_{j ∈ [n]} d_j`. -/
def dmax (n : ℕ) (d : ℕ → ℕ) : ℕ := (Finset.Icc 1 n).sup d

def claim : Prop :=
  ∀ (m n : ℕ) (p d : ℕ → ℕ),
    ∑ j ∈ Finset.Icc 1 n, (mTildeS m p d j \ mS m p d (j - 1)).ncard ≤ (dmax n d + 1) ^ m

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

theorem mS_mono (m : ℕ) (p d : ℕ → ℕ) {a b : ℕ} (h : a ≤ b) : mS m p d a ⊆ mS m p d b := by
  induction h with
  | refl => exact subset_rfl
  | step _ ih => exact ih.trans Set.subset_union_right

theorem tilde_sub (m : ℕ) (p d : ℕ → ℕ) {j : ℕ} (hj : 1 ≤ j) :
    mTildeS m p d j ⊆ mS m p d j := by
  obtain ⟨i, rfl⟩ : ∃ i, j = i + 1 := ⟨j - 1, by omega⟩
  intro x hx
  show x ∈ mTildeOf m (p (i+1)) (d (i+1)) (mS m p d i) ∪ mS m p d i
  left
  simpa [mTildeS] using hx

theorem disj (m : ℕ) (p d : ℕ → ℕ) {j k : ℕ} (hj : 1 ≤ j) (hjk : j < k) {x : Fin m → ℕ}
    (hx : x ∈ mTildeS m p d j) : x ∈ mS m p d (k - 1) :=
  mS_mono m p d (by omega) (tilde_sub m p d hj hx)


theorem mS_box (m : ℕ) (p d : ℕ → ℕ) (n : ℕ) :
    ∀ i ≤ n, ∀ x ∈ mS m p d i, ∀ k, x k ≤ dmax n d := by
  intro i
  induction i with
  | zero => intro _ x hx k; simp [mS] at hx; subst hx; simp
  | succ i ih =>
    intro hi x hx k
    have hx' : x ∈ mTildeOf m (p (i+1)) (d (i+1)) (mS m p d i) ∪ mS m p d i := hx
    rcases hx' with ⟨k', y, hy, hle, rfl⟩ | h
    · by_cases hk : k = k'
      · subst hk
        rw [Function.update_self]
        have : d (i+1) ≤ dmax n d := Finset.le_sup (f := d) (Finset.mem_Icc.2 ⟨by omega, hi⟩)
        omega
      · rw [Function.update_of_ne hk]; exact ih (by omega) y hy k
    · exact ih (by omega) x h k

theorem proved : claim := by
  classical
  intro m n p d
  set B : Finset (Fin m → ℕ) := Fintype.piFinset (fun _ => Finset.range (dmax n d + 1)) with hB
  let D : ℕ → Set (Fin m → ℕ) := fun j => mTildeS m p d j \ mS m p d (j - 1)
  have hsub : ∀ j ∈ Finset.Icc 1 n, D j ⊆ (B : Set (Fin m → ℕ)) := by
    intro j hj x hx
    have hj' := Finset.mem_Icc.1 hj
    have := mS_box m p d n j hj'.2 x (tilde_sub m p d hj'.1 hx.1)
    simp only [hB, Finset.mem_coe, Fintype.mem_piFinset, Finset.mem_range]
    intro k; have := this k; omega
  let E : ℕ → Finset (Fin m → ℕ) := fun j => B.filter (fun x => x ∈ D j)
  have hE : ∀ j ∈ Finset.Icc 1 n, (D j).ncard = (E j).card := by
    intro j hj
    rw [← Set.ncard_coe_finset]
    congr 1
    ext x
    simp only [E, Finset.coe_filter, Set.mem_setOf_eq]
    constructor
    · intro hx; exact ⟨hsub j hj hx, hx⟩
    · intro hx; exact hx.2
  have hdisj : (↑(Finset.Icc 1 n) : Set ℕ).PairwiseDisjoint E := by
    intro a ha b hb hab
    rw [Function.onFun, Finset.disjoint_left]
    intro x hxa hxb
    have ha' := Finset.mem_Icc.1 (Finset.mem_coe.1 ha)
    have hb' := Finset.mem_Icc.1 (Finset.mem_coe.1 hb)
    simp only [E, Finset.mem_filter, D, Set.mem_diff] at hxa hxb
    rcases lt_or_gt_of_ne hab with h | h
    · exact hxb.2.2 (disj m p d ha'.1 h hxa.2.1)
    · exact hxa.2.2 (disj m p d hb'.1 h hxb.2.1)
  calc ∑ j ∈ Finset.Icc 1 n, (D j).ncard
      = ∑ j ∈ Finset.Icc 1 n, (E j).card := Finset.sum_congr rfl hE
    _ = ((Finset.Icc 1 n).biUnion E).card := (Finset.card_biUnion hdisj).symm
    _ ≤ B.card := Finset.card_le_card (by
        intro x hx
        obtain ⟨j, _, hj⟩ := Finset.mem_biUnion.1 hx
        exact (Finset.mem_filter.1 hj).1)
    _ = (dmax n d + 1) ^ m := by simp [hB, Fintype.card_piFinset]

end PaperAudit.C19
