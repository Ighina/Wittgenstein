import Mathlib

/-!
Claim C09 — Remark 1 diagonal identity, paper lines 286-290.

Verbatim: "\sum_{k=0, k \neq i}^n \frac{1}{i - k} = \sum_{p=1}^i \frac{1}{p} - \sum_{p=1}^{n-i} \frac{1}{p}"

Translation: Direct, over ℝ.
Deviations from the paper: none.
-/

namespace PaperAudit.C09


def claim : Prop :=
  ∀ (n i : ℕ), i ≤ n →
    ∑ k ∈ (Finset.range (n + 1)).erase i, (1 : ℝ) / ((i : ℝ) - (k : ℝ))
      = (∑ p ∈ Finset.Icc 1 i, (1 : ℝ) / p) - ∑ p ∈ Finset.Icc 1 (n - i), (1 : ℝ) / p

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

open Finset in
lemma base (i : ℕ) : ∑ k ∈ range i, (1:ℝ) / ((i:ℝ) - k) = ∑ p ∈ Icc 1 i, (1:ℝ) / p := by
  apply Finset.sum_nbij' (fun k => i - k) (fun p => i - p)
  · intro k hk; simp at hk ⊢; omega
  · intro k hk; simp at hk ⊢; omega
  · intro k hk; simp at hk; omega
  · intro k hk; simp at hk; omega
  · intro k hk; simp at hk; rw [Nat.cast_sub (by omega)]

open Finset in
lemma main (i m : ℕ) : ∑ k ∈ (range (i + m + 1)).erase i, (1:ℝ) / ((i:ℝ) - k) =
    (∑ p ∈ Icc 1 i, (1:ℝ) / p) - ∑ p ∈ Icc 1 m, (1:ℝ) / p := by
  induction m with
  | zero =>
    have : (range (i + 0 + 1)).erase i = range i := by ext x; simp; omega
    rw [this, base]; simp
  | succ m ih =>
    have : (range (i + (m+1) + 1)).erase i = insert (i+m+1) ((range (i + m + 1)).erase i) := by
      ext x; simp; omega
    rw [this, Finset.sum_insert (by simp), ih, Finset.sum_Icc_succ_top (by omega)]
    push_cast
    have : (i:ℝ) - (i + m + 1) = -(m+1) := by ring
    rw [this]
    field_simp
    ring

theorem proved : claim := by
  intro n i hi
  obtain ⟨m, rfl⟩ := Nat.exists_eq_add_of_le hi
  have := main i m
  rw [show i + m - i = m by omega]
  exact this

end PaperAudit.C09
