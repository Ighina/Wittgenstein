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
