import Mathlib

/-!
Claim C07 — split of S_{j-1}, §3 "Our Approach", paper line 31.

Verbatim: "we first split S_j into two parts w.r.t. to d_j − p_j, i.e., we obtain
L_{j-1} := S_{j-1} ∩ [0..d_j − p_j] and R_{j-1} := S_{j-1} ∩ (d_j − p_j..d_j]."

Translation: S_{j-1} = L_{j-1} ∪ R_{j-1}, disjointly. Integer intervals: x ∈ [0..d − p] iff
x + p ≤ d; x ∈ (d − p..d] iff d < x + p ∧ x ≤ d (no truncated subtraction).
The DP equations (3a)–(3c) are referenced but not printed in the manuscript; they are
reconstructed from l. 29 ("we anyway trim the current set S_j + {0, p_j} by its processing
times greater than d_j") with the standard initialisation S_0 = {0}. Jobs are indexed 1..n,
`p d : ℕ → ℕ` (values at indices outside 1..n are irrelevant).
Deviations from the paper: "split S_j" read as S_{j-1} (the definitions on the same line);
jobs sorted by deadline, d_1 ≤ … ≤ d_n, made explicit (EDF order, l. 19).
-/

namespace PaperAudit.C07

/-- One Lawler–Moore step (Eq. 3b–3c): `(S + {0, p}) ∩ [0..d]`. -/
def lmStep (p d : ℕ) (S : Set ℕ) : Set ℕ :=
  {x | (x ∈ S ∨ ∃ y ∈ S, x = y + p) ∧ x ≤ d}

/-- Lawler–Moore sets `S_0 = {0}`, `S_j = (S_{j-1} + {0, p_j}) ∩ [0..d_j]`; jobs are `1..n`. -/
def lmS (p d : ℕ → ℕ) : ℕ → Set ℕ
  | 0 => {0}
  | j + 1 => lmStep (p (j + 1)) (d (j + 1)) (lmS p d j)

def claim : Prop :=
  ∀ (n : ℕ) (p d : ℕ → ℕ),
    (∀ i k, 1 ≤ i → i ≤ k → k ≤ n → d i ≤ d k) →
    ∀ j, 1 ≤ j → j ≤ n →
      lmS p d (j - 1) =
          {x | x ∈ lmS p d (j - 1) ∧ x + p j ≤ d j} ∪
            {x | x ∈ lmS p d (j - 1) ∧ d j < x + p j ∧ x ≤ d j} ∧
        Disjoint {x | x ∈ lmS p d (j - 1) ∧ x + p j ≤ d j}
          {x | x ∈ lmS p d (j - 1) ∧ d j < x + p j ∧ x ≤ d j}

end PaperAudit.C07

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C07.lean): DO NOT EDIT ====

namespace PaperAudit.C07

theorem lmS_le (p d : ℕ → ℕ) (j : ℕ) (hj : 1 ≤ j) : lmS p d j ⊆ {x | x ≤ d j} := by
  obtain ⟨k, rfl⟩ : ∃ k, j = k + 1 := ⟨j - 1, by omega⟩
  intro x hx
  exact hx.2

theorem lmS_pred_le (n : ℕ) (p d : ℕ → ℕ) (h : ∀ i k, 1 ≤ i → i ≤ k → k ≤ n → d i ≤ d k)
    (j : ℕ) (hj : 1 ≤ j) (hn : j ≤ n) : ∀ x ∈ lmS p d (j - 1), x ≤ d j := by
  intro x hx
  rcases Nat.eq_or_lt_of_le hj with h1 | h1
  · subst h1
    have : x = 0 := hx
    omega
  · have := lmS_le p d (j - 1) (by omega) hx
    have h2 := h (j - 1) j (by omega) (by omega) hn
    simp only [Set.mem_setOf_eq] at this
    omega

theorem proved : claim := by
  intro n p d h j hj hn
  have hle := lmS_pred_le n p d h j hj hn
  constructor
  · ext x
    constructor
    · intro hx
      by_cases hc : x + p j ≤ d j
      · exact Or.inl ⟨hx, hc⟩
      · exact Or.inr ⟨hx, by omega, hle x hx⟩
    · rintro (⟨hx, _⟩ | ⟨hx, _⟩) <;> exact hx
  · rw [Set.disjoint_left]
    rintro x ⟨_, h1⟩ ⟨_, h2, _⟩
    omega

end PaperAudit.C07
