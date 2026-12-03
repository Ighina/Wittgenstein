import Mathlib

/-!
Claim C08 — the new update computes the Lawler–Moore sets, §3, paper line 31.

Verbatim: "We then compute S̃_j = L_{j-1} + p_j. … we are left with merging S̃_j with
S_{j-1} to get S_j = S̃_j ∪ S_{j-1}."  (and l. 70: "the sets themselves are after each
iteration the same as in Fischer and Wennmann's algorithm")

Translation: with S'_0 = {0}, S'_j = ((S'_{j-1} ∩ [0..d_j − p_j]) + p_j) ∪ S'_{j-1}, S'_j
equals the Lawler–Moore S_j for every j ≤ n.
The DP equations (3a)–(3c) are referenced but not printed in the manuscript; they are
reconstructed from l. 29 ("we anyway trim the current set S_j + {0, p_j} by its processing
times greater than d_j") with the standard initialisation S_0 = {0}. Jobs are indexed 1..n,
`p d : ℕ → ℕ` (values at indices outside 1..n are irrelevant).
Deviations from the paper: jobs sorted by deadline (EDF order, l. 19) made explicit.
-/

namespace PaperAudit.C08

/-- One Lawler–Moore step (Eq. 3b–3c): `(S + {0, p}) ∩ [0..d]`. -/
def lmStep (p d : ℕ) (S : Set ℕ) : Set ℕ :=
  {x | (x ∈ S ∨ ∃ y ∈ S, x = y + p) ∧ x ≤ d}

/-- Lawler–Moore sets `S_0 = {0}`, `S_j = (S_{j-1} + {0, p_j}) ∩ [0..d_j]`; jobs are `1..n`. -/
def lmS (p d : ℕ → ℕ) : ℕ → Set ℕ
  | 0 => {0}
  | j + 1 => lmStep (p (j + 1)) (d (j + 1)) (lmS p d j)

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
    (∀ i k, 1 ≤ i → i ≤ k → k ≤ n → d i ≤ d k) →
    ∀ j, j ≤ n → newS p d j = lmS p d j

end PaperAudit.C08
