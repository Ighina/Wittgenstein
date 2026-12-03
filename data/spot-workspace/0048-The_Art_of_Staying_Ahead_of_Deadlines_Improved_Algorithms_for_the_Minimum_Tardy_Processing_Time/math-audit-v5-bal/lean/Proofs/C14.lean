import Mathlib

/-!
Claim C14 — Lemma 3.2, paper line 56.

Verbatim: "Lemma 3.2. It holds that ∑_{i ∈ [n]} |S̃_j \ S_{j-1}| ≤ d_max + 1."

Translation: Sets of the new algorithm (l. 31): S_0 = {0}, S̃_j = (S_{j-1} ∩ [0..d_j − p_j]) + p_j,
S_j = S̃_j ∪ S_{j-1}. Cardinalities are `Set.ncard` (all sets involved are finite).
Summation index i read as j (printing slip).
Deviations from the paper: none beyond the i/j reading (no sortedness assumed).
-/

namespace PaperAudit.C14

/-- `L + p` where `L = S ∩ [0..d - p]` (integer subtraction, rendered as `y + p ≤ d`). -/
def tildeOf (p d : ℕ) (S : Set ℕ) : Set ℕ :=
  {x | ∃ y ∈ S, y + p ≤ d ∧ x = y + p}

/-- The new algorithm's sets: `S_0 = {0}`, `S_j = S̃_j ∪ S_{j-1}`. -/
def newS (p d : ℕ → ℕ) : ℕ → Set ℕ
  | 0 => {0}
  | j + 1 => tildeOf (p (j + 1)) (d (j + 1)) (newS p d j) ∪ newS p d j

/-- `S̃_j = L_{j-1} + p_j` (meaningful for `j ≥ 1`). -/
def tildeS (p d : ℕ → ℕ) (j : ℕ) : Set ℕ := tildeOf (p j) (d j) (newS p d (j - 1))

/-- `d_max = max_{j ∈ [n]} d_j`. -/
def dmax (n : ℕ) (d : ℕ → ℕ) : ℕ := (Finset.Icc 1 n).sup d

def claim : Prop :=
  ∀ (n : ℕ) (p d : ℕ → ℕ),
    ∑ j ∈ Finset.Icc 1 n, (tildeS p d j \ newS p d (j - 1)).ncard ≤ dmax n d + 1

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

theorem newS_mono (p d : ℕ → ℕ) {j k : ℕ} (h : j ≤ k) : newS p d j ⊆ newS p d k := by
  induction k, h using Nat.le_induction with
  | base => exact le_refl _
  | succ k _ ih => exact ih.trans (by intro x hx; exact Or.inr hx)

theorem tildeS_sub (p d : ℕ → ℕ) {j : ℕ} (hj : 1 ≤ j) : tildeS p d j ⊆ newS p d j := by
  obtain ⟨m, rfl⟩ : ∃ m, j = m + 1 := ⟨j - 1, by omega⟩
  intro x hx
  exact Or.inl hx

theorem tildeS_le (n : ℕ) (p d : ℕ → ℕ) {j : ℕ} (hj : 1 ≤ j) (hn : j ≤ n) :
    ∀ x ∈ tildeS p d j, x ≤ dmax n d := by
  rintro x ⟨y, _, h1, rfl⟩
  have : d j ≤ dmax n d := Finset.le_sup (f := d) (Finset.mem_Icc.2 ⟨hj, hn⟩)
  omega

theorem sub_one (p d : ℕ → ℕ) (n : ℕ) (x : ℕ) :
    {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ tildeS p d j ∧ x ∉ newS p d (j - 1)}.ncard ≤ 1 := by
  have hfin : {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ tildeS p d j ∧ x ∉ newS p d (j - 1)}.Finite :=
    (Set.finite_Icc 1 n).subset (fun j hj => ⟨hj.1, hj.2.1⟩)
  rw [Set.ncard_le_one_iff hfin]
  rintro a b ⟨ha1, ha2, ha3, ha4⟩ ⟨hb1, hb2, hb3, hb4⟩
  by_contra hne
  rcases Nat.lt_or_gt_of_ne hne with h | h
  · exact hb4 (newS_mono p d (show a ≤ b - 1 by omega) (tildeS_sub p d ha1 ha3))
  · exact ha4 (newS_mono p d (show b ≤ a - 1 by omega) (tildeS_sub p d hb1 hb3))

theorem ncard_eq_sum (s : Finset ℕ) (A : Set ℕ) [DecidablePred (· ∈ A)] (h : A ⊆ ↑s) :
    A.ncard = ∑ x ∈ s, if x ∈ A then 1 else 0 := by
  have : A = ↑(s.filter (· ∈ A)) := by
    ext x; simp only [Finset.coe_filter, Set.mem_setOf_eq]
    exact ⟨fun hx => ⟨h hx, hx⟩, fun hx => hx.2⟩
  rw [Finset.sum_boole, Nat.cast_id]
  conv_lhs => rw [this]
  rw [Set.ncard_coe_finset]

open Classical in
theorem c13 (n : ℕ) (p d : ℕ → ℕ) :
    ∑ j ∈ Finset.Icc 1 n, (tildeS p d j \ newS p d (j - 1)).ncard =
      ∑ x ∈ Finset.range (dmax n d + 1),
        {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ tildeS p d j \ newS p d (j - 1)}.ncard := by
  have h1 : ∀ j ∈ Finset.Icc 1 n, (tildeS p d j \ newS p d (j - 1)).ncard =
      ∑ x ∈ Finset.range (dmax n d + 1), if x ∈ tildeS p d j \ newS p d (j - 1) then 1 else 0 := by
    intro j hj
    rw [Finset.mem_Icc] at hj
    apply ncard_eq_sum
    intro x hx
    have := tildeS_le n p d hj.1 hj.2 x hx.1
    simp only [Finset.coe_range, Set.mem_Iio]
    omega
  have h2 : ∀ x ∈ Finset.range (dmax n d + 1),
      {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ tildeS p d j \ newS p d (j - 1)}.ncard =
      ∑ j ∈ Finset.Icc 1 n, if x ∈ tildeS p d j \ newS p d (j - 1) then 1 else 0 := by
    intro x _
    rw [ncard_eq_sum (Finset.Icc 1 n)]
    · apply Finset.sum_congr rfl
      intro j hj
      rw [Finset.mem_Icc] at hj
      simp only [Set.mem_setOf_eq, hj.1, hj.2, true_and, and_true]
    · intro j hj
      simp only [Finset.coe_Icc, Set.mem_Icc]
      exact ⟨hj.1, hj.2.1⟩
  rw [Finset.sum_congr rfl h1, Finset.sum_congr rfl h2]
  exact Finset.sum_comm

theorem proved : claim := by
  intro n p d
  rw [c13]
  calc _ ≤ ∑ x ∈ Finset.range (dmax n d + 1), 1 :=
        Finset.sum_le_sum (fun x hx => by
          have := sub_one p d n x
          exact this)
    _ = dmax n d + 1 := by simp

end PaperAudit.C14
