import Mathlib

/-!
Claim C14 — x/n ≤ 1/2 for n ≥ 4, Analysis, paper line 100.

Verbatim: "Indeed, we have x/n ≤ 1/2 for n ≥ 4."

Translation: x = ⌊m^{1/3}⌋ (l. 88) with m = |E| of a finite simple graph on n = |V|
vertices: `⌊(m : ℝ) ^ (1/3 : ℝ)⌋₊`.
Deviations from the paper: none (simple graph is the standing convention).
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj],
    4 ≤ Fintype.card V →
    (⌊((G.edgeFinset.card : ℕ) : ℝ) ^ ((1 : ℝ) / 3)⌋₊ : ℝ) / (Fintype.card V : ℝ) ≤ 1 / 2

end PaperAudit.C14

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro V _ _ G _ h4
  set n := Fintype.card V with hn
  set m := G.edgeFinset.card with hm
  have hmc : m ≤ n.choose 2 := G.card_edgeFinset_le_card_choose_two
  rw [Nat.choose_two_right] at hmc
  have h2 : 2 * m ≤ n * (n - 1) := by
    have := Nat.div_mul_le_self (n * (n - 1)) 2
    nlinarith
  set x := ⌊((m : ℕ) : ℝ) ^ ((1 : ℝ) / 3)⌋₊ with hx
  have hxle : (x : ℝ) ≤ (m : ℝ) ^ ((1 : ℝ) / 3) :=
    Nat.floor_le (Real.rpow_nonneg (Nat.cast_nonneg _) _)
  have hx3R : (x : ℝ) ^ 3 ≤ m := by
    have h0 : (0:ℝ) ≤ x := Nat.cast_nonneg _
    calc (x : ℝ) ^ 3 ≤ ((m : ℝ) ^ ((1 : ℝ) / 3)) ^ 3 := pow_le_pow_left₀ h0 hxle 3
      _ = m := by
        rw [← Real.rpow_natCast, ← Real.rpow_mul (Nat.cast_nonneg _)]
        norm_num
  have hx3 : x ^ 3 ≤ m := by exact_mod_cast hx3R
  have h2x : 2 * x ≤ n := by
    by_contra hc
    push_neg at hc
    have : n + 1 ≤ 2 * x := hc
    have h8 : (n + 1) ^ 3 ≤ (2 * x) ^ 3 := Nat.pow_le_pow_left this 3
    have : (2 * x) ^ 3 = 8 * x ^ 3 := by ring
    have hn1 : n * (n - 1) ≤ n * n := Nat.mul_le_mul_left _ (Nat.sub_le _ _)
    nlinarith [Nat.zero_le n]
  have hnpos : (0:ℝ) < n := by exact_mod_cast (by omega : 0 < n)
  rw [div_le_iff₀ hnpos]
  have : (2 * x : ℝ) ≤ n := by exact_mod_cast h2x
  linarith

end PaperAudit.C14
