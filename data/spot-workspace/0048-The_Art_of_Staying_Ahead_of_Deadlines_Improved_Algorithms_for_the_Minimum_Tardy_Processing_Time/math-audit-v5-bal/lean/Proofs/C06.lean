import Mathlib

/-!
Claim C06 — invariant, §3 "Our Approach", paper line 31.

Verbatim: "First, observe that, by construction, the following invariant holds:
S_{j-1} ⊆ [0..d_{j-1}]."

Translation: for every j ≥ 1, the Lawler–Moore set S_j lies in [0..d_j].
The DP equations (3a)–(3c) are referenced but not printed in the manuscript; they are
reconstructed from l. 29 ("we anyway trim the current set S_j + {0, p_j} by its processing
times greater than d_j") with the standard initialisation S_0 = {0}. Jobs are indexed 1..n,
`p d : ℕ → ℕ` (values at indices outside 1..n are irrelevant).
Deviations from the paper: stated for j ≥ 1 (d_0 is undefined; S_0 = {0}).
-/

namespace PaperAudit.C06

/-- One Lawler–Moore step (Eq. 3b–3c): `(S + {0, p}) ∩ [0..d]`. -/
def lmStep (p d : ℕ) (S : Set ℕ) : Set ℕ :=
  {x | (x ∈ S ∨ ∃ y ∈ S, x = y + p) ∧ x ≤ d}

/-- Lawler–Moore sets `S_0 = {0}`, `S_j = (S_{j-1} + {0, p_j}) ∩ [0..d_j]`; jobs are `1..n`. -/
def lmS (p d : ℕ → ℕ) : ℕ → Set ℕ
  | 0 => {0}
  | j + 1 => lmStep (p (j + 1)) (d (j + 1)) (lmS p d j)

def claim : Prop :=
  ∀ (p d : ℕ → ℕ) (j : ℕ), 1 ≤ j → lmS p d j ⊆ {x | x ≤ d j}

end PaperAudit.C06

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

theorem lmS_le (p d : ℕ → ℕ) (j : ℕ) (hj : 1 ≤ j) : lmS p d j ⊆ {x | x ≤ d j} := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  intro x hx
  exact hx.2


theorem proved : claim := by
  intro p d j hj
  exact lmS_le p d j hj

end PaperAudit.C06
