import Mathlib

/-!
Claim C04 — Eq. (2.8) first equality, paper lines 198-212.

Verbatim: "\frac{\prod_{k=0}^{n-1} (c_n - c_k)}{\prod_{k=0}^{i-1} (c_i - c_k) \prod_{k=0}^{n-i-1} (c_{n-k} - c_i)} = \frac{\prod_{k=0}^{n-1} (c_n - c_k)}{(-1)^{n-i} \prod_{k \neq i}^n (c_i - c_k)}"

Translation: Direct, ℕ-indexed nodes.
Deviations from the paper: `0 < i < n` stated at l. 198.
-/

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i, 0 < i → i < n →
      (∏ k ∈ Finset.range n, (c n - c k)) /
          ((∏ k ∈ Finset.range i, (c i - c k)) *
            ∏ k ∈ Finset.range (n - i), (c (n - k) - c i))
        = (∏ k ∈ Finset.range n, (c n - c k)) /
          ((-1 : ℝ) ^ (n - i) * ∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k))

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

open Finset in
theorem proved : claim := by
  intro n c _ i hi hin
  congr 1
  have h1 : ∏ k ∈ range (n - i), (c (n - k) - c i) =
      ∏ m ∈ Ico (i + 1) (n + 1), (c m - c i) := by
    apply Finset.prod_nbij' (fun k => n - k) (fun m => n - m)
    · intro k hk; simp at hk ⊢; omega
    · intro k hk; simp at hk ⊢; omega
    · intro k hk; simp at hk; omega
    · intro k hk; simp at hk; omega
    · intro k hk; rfl
  have h2 : ∏ m ∈ Ico (i + 1) (n + 1), (c m - c i) =
      (-1 : ℝ) ^ (n - i) * ∏ m ∈ Ico (i + 1) (n + 1), (c i - c m) := by
    have : ∀ m, c m - c i = (-1 : ℝ) * (c i - c m) := fun m => by ring
    simp_rw [this]
    rw [Finset.prod_mul_distrib, Finset.prod_const]
    simp
  have h3 : (range (n + 1)).erase i = range i ∪ Ico (i + 1) (n + 1) := by
    ext x; simp; omega
  have h4 : Disjoint (range i) (Ico (i + 1) (n + 1)) := by
    rw [Finset.disjoint_left]; intro x hx hx'; simp at hx hx'; omega
  rw [h1, h2, h3, Finset.prod_union h4]
  ring

end PaperAudit.C04
