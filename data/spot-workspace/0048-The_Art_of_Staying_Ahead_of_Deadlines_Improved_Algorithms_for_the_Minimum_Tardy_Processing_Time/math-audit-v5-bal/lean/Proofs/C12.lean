import Mathlib

/-!
Claim C12 — key step of the proof of Lemma 3.2, paper lines 58–61.

Verbatim: "Hence, for any x ∈ [0..d_max], once x ∈ S̃_j \ S_{j-1}, then x ∈ S_j, …, S_n
and, hence, we have |{i ∈ [n] | x ∈ S̃_j \ S_{j-1}}| ≤ 1."

Translation: Sets of the new algorithm (l. 31): S_0 = {0}, S̃_j = (S_{j-1} ∩ [0..d_j − p_j]) + p_j,
S_j = S̃_j ∪ S_{j-1}. Cardinalities are `Set.ncard` (all sets involved are finite).
The index set {i ∈ [n] | x ∈ S̃_j \ S_{j-1}} is read with i = j (printing slip).
Deviations from the paper: none beyond the i/j reading.
-/

namespace PaperAudit.C12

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
  ∀ (n : ℕ) (p d : ℕ → ℕ) (x : ℕ), x ≤ dmax n d →
    {j : ℕ | 1 ≤ j ∧ j ≤ n ∧ x ∈ tildeS p d j ∧ x ∉ newS p d (j - 1)}.ncard ≤ 1

end PaperAudit.C12

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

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

theorem proved : claim := by
  intro n p d x _
  exact sub_one p d n x

end PaperAudit.C12
