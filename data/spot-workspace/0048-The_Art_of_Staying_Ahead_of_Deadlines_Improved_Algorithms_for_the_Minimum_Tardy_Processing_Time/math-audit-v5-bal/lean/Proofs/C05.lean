import Mathlib

/-!
Claim C05 — Lawler–Moore DP correctness, §2, paper lines 21–25.

Verbatim: "one recursively defines the sets S0, . . . , Sn ⊆ [0..P] as in the following: …
The optimal value can be then read off as max S_n." (with l. 19: the problem is to compute
J* ⊆ [n] maximising ∑_{j∈J*} p_j subject to ∑_{i∈J*:i≤j} p_i ≤ d_j for all j ∈ J*).

Translation: S_n is exactly the set of totals of index-order-feasible subsets, which is
what "the optimal value can be read off as max S_n" rests on.
The DP equations (3a)–(3c) are referenced but not printed in the manuscript; they are
reconstructed from l. 29 ("we anyway trim the current set S_j + {0, p_j} by its processing
times greater than d_j") with the standard initialisation S_0 = {0}. Jobs are indexed 1..n,
`p d : ℕ → ℕ` (values at indices outside 1..n are irrelevant).
Deviations from the paper: DP reconstructed (above); "for all j ∈ J" (l. 19) read as J*;
jobs sorted by deadline, d_1 ≤ … ≤ d_n, made explicit (EDF order, standing assumption l. 19).
-/

namespace PaperAudit.C05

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
    lmS p d n =
      {t | ∃ J : Finset ℕ, J ⊆ Finset.Icc 1 n ∧
        (∀ j ∈ J, ∑ i ∈ J.filter (· ≤ j), p i ≤ d j) ∧ t = ∑ j ∈ J, p j}

end PaperAudit.C05

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

theorem lemA (p d : ℕ → ℕ) (m : ℕ) (hs : ∀ i k, 1 ≤ i → i ≤ k → k ≤ m → d i ≤ d k)
    (J : Finset ℕ) (hJ : J ⊆ Finset.Icc 1 m)
    (hf : ∀ j ∈ J, ∑ i ∈ J.filter (· ≤ j), p i ≤ d j) : ∑ j ∈ J, p j ≤ d m := by
  rcases J.eq_empty_or_nonempty with rfl | hne
  · simp
  · have hk := J.max'_mem hne
    have h1 := hf _ hk
    have h2 : J.filter (· ≤ J.max' hne) = J := by
      apply Finset.filter_true_of_mem
      intro x hx
      exact J.le_max' x hx
    rw [h2] at h1
    have hk' := Finset.mem_Icc.mp (hJ hk)
    exact h1.trans (hs _ _ hk'.1 hk'.2 le_rfl)

theorem main (p d : ℕ → ℕ) : ∀ n : ℕ, (∀ i k, 1 ≤ i → i ≤ k → k ≤ n → d i ≤ d k) →
    lmS p d n =
      {t | ∃ J : Finset ℕ, J ⊆ Finset.Icc 1 n ∧
        (∀ j ∈ J, ∑ i ∈ J.filter (· ≤ j), p i ≤ d j) ∧ t = ∑ j ∈ J, p j} := by
  intro n
  induction n with
  | zero =>
    intro _
    ext t
    simp only [lmS, Set.mem_singleton_iff, Set.mem_setOf_eq]
    constructor
    · rintro rfl
      exact ⟨∅, by simp⟩
    · rintro ⟨J, hJ, _, rfl⟩
      have : J = ∅ := by simpa using hJ
      simp [this]
  | succ n ih =>
    intro hs
    have ih' := ih (fun i k h1 h2 h3 => hs i k h1 h2 (by omega))
    ext t
    simp only [lmS, lmStep, Set.mem_setOf_eq]
    rw [ih']
    simp only [Set.mem_setOf_eq]
    constructor
    · rintro ⟨h | ⟨y, ⟨J, hJ, hf, rfl⟩, rfl⟩, hle⟩
      · obtain ⟨J, hJ, hf, rfl⟩ := h
        exact ⟨J, hJ.trans (Finset.Icc_subset_Icc le_rfl (by omega)), hf, rfl⟩
      · have hn : (n+1) ∉ J := fun h => by
          have := Finset.mem_Icc.mp (hJ h); omega
        refine ⟨insert (n+1) J, ?_, ?_, ?_⟩
        · intro x hx
          rcases Finset.mem_insert.mp hx with rfl | hx
          · simp
          · exact Finset.Icc_subset_Icc le_rfl (by omega) (hJ hx)
        · intro j hj
          rcases Finset.mem_insert.mp hj with hj0 | hj
          · subst hj0
            have : (insert (n+1) J).filter (· ≤ n+1) = insert (n+1) J := by
              apply Finset.filter_true_of_mem
              intro x hx
              rcases Finset.mem_insert.mp hx with rfl | hx
              · exact le_rfl
              · have := Finset.mem_Icc.mp (hJ hx); omega
            rw [this, Finset.sum_insert hn]
            omega
          · have hjn := Finset.mem_Icc.mp (hJ hj)
            have : (insert (n+1) J).filter (· ≤ j) = J.filter (· ≤ j) := by
              ext x
              simp only [Finset.mem_filter, Finset.mem_insert]
              constructor
              · rintro ⟨h | h, h2⟩
                · omega
                · exact ⟨h, h2⟩
              · rintro ⟨h, h2⟩
                exact ⟨Or.inr h, h2⟩
            rw [this]
            exact hf j hj
        · rw [Finset.sum_insert hn]; omega
    · rintro ⟨J, hJ, hf, rfl⟩
      have hle := lemA p d (n+1) hs J hJ hf
      by_cases hn : (n+1) ∈ J
      · refine ⟨Or.inr ⟨∑ j ∈ J.erase (n+1), p j, ⟨J.erase (n+1), ?_, ?_, rfl⟩, ?_⟩, hle⟩
        · intro x hx
          have h1 := Finset.mem_erase.mp hx
          have h2 := Finset.mem_Icc.mp (hJ h1.2)
          exact Finset.mem_Icc.mpr ⟨h2.1, by omega⟩
        · intro j hj
          have h1 := Finset.mem_erase.mp hj
          have h2 := Finset.mem_Icc.mp (hJ h1.2)
          have : (J.erase (n+1)).filter (· ≤ j) = J.filter (· ≤ j) := by
            ext x
            simp only [Finset.mem_filter, Finset.mem_erase]
            constructor
            · rintro ⟨⟨_, h⟩, h2⟩; exact ⟨h, h2⟩
            · rintro ⟨h, h3⟩
              exact ⟨⟨by omega, h⟩, h3⟩
          rw [this]; exact hf j h1.2
        · rw [← Finset.add_sum_erase J p hn]; ring
      · refine ⟨Or.inl ⟨J, ?_, hf, rfl⟩, hle⟩
        intro x hx
        have h2 := Finset.mem_Icc.mp (hJ hx)
        exact Finset.mem_Icc.mpr ⟨h2.1, by
          rcases Nat.lt_or_ge x (n+1) with h | h
          · omega
          · exact absurd (by have : x = n+1 := by omega
                             rw [← this]; exact hx) hn⟩

theorem proved : claim := fun n p d hs => main p d n hs

end PaperAudit.C05
