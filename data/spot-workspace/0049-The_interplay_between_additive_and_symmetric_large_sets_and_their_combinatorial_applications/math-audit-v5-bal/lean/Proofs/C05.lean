import Mathlib

/-!
Claim C05 — Def 2.5, l. 109-117.

Verbatim: "G_{l,k} = \sum_{j=1}^n l^{j-1} k^{n-j} e_j + \frac{k^n - k}{l} = \sum_{\emptyset \ne G} l^{|G|-1} k^{n-|G|} \prod_{s \in G} X_s + \frac{k^n - k}{l}"

Translation: Equality of the two displayed forms, l, k nonzero integers, X rational. Deviations: none.
-/

namespace PaperAudit.C05

/-- The elementary symmetric polynomial `e_j` evaluated at `X` (standard meaning). -/
def esymm {R : Type*} [CommRing R] {n : ℕ} (j : ℕ) (X : Fin n → R) : R :=
  ∑ G ∈ (Finset.univ : Finset (Fin n)).powersetCard j, ∏ s ∈ G, X s

def claim : Prop :=
  ∀ (n : ℕ) (l k : ℤ), l ≠ 0 → k ≠ 0 → ∀ X : Fin n → ℚ,
    (∑ j ∈ Finset.Icc 1 n, (l : ℚ) ^ (j - 1) * (k : ℚ) ^ (n - j) * esymm j X) + ((k : ℚ) ^ n - k) / l =
      (∑ G ∈ (Finset.univ : Finset (Fin n)).powerset.filter (fun G => G.Nonempty),
          (l : ℚ) ^ (G.card - 1) * (k : ℚ) ^ (n - G.card) * ∏ s ∈ G, X s) + ((k : ℚ) ^ n - k) / l

end PaperAudit.C05

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

-- Helper lemmas may go here.
theorem regroup {n : ℕ} (f : ℕ → ℚ) (X : Fin n → ℚ) :
    ∑ G ∈ (Finset.univ : Finset (Fin n)).powerset, f G.card * ∏ s ∈ G, X s
      = ∑ j ∈ Finset.range (n+1), f j * esymm j X := by
  rw [← Finset.sum_fiberwise_of_maps_to (g := Finset.card) (t := Finset.range (n+1))]
  · refine Finset.sum_congr rfl fun j _ => ?_
    unfold esymm
    rw [Finset.mul_sum, Finset.powersetCard_eq_filter]
    refine Finset.sum_congr rfl fun G hG => ?_
    rw [(Finset.mem_filter.mp hG).2]
  · intro G hG
    have := Finset.card_le_univ G
    simp at this ⊢; omega

theorem sum_Icc_shift (m : ℕ) (g : ℕ → ℚ) :
    ∑ j ∈ Finset.Icc 1 m, g j = ∑ x ∈ Finset.range m, g (x+1) := by
  induction m with
  | zero => simp
  | succ m ih => rw [Finset.sum_Icc_succ_top (by omega), ih, Finset.sum_range_succ]

theorem proved : claim := by
  intro n l k hl hk X
  congr 1
  have h := regroup (fun j => if j = 0 then 0 else (l:ℚ)^(j-1) * (k:ℚ)^(n-j)) X
  rw [Finset.sum_range_succ'] at h
  rw [Finset.sum_filter]
  have h2 : ∑ G ∈ (Finset.univ : Finset (Fin n)).powerset,
      (if G.Nonempty then (l:ℚ)^(G.card-1) * (k:ℚ)^(n-G.card) * ∏ s ∈ G, X s else 0)
      = ∑ G ∈ (Finset.univ : Finset (Fin n)).powerset,
        (fun j => if j = 0 then (0:ℚ) else (l:ℚ)^(j-1) * (k:ℚ)^(n-j)) G.card * ∏ s ∈ G, X s := by
    refine Finset.sum_congr rfl fun G _ => ?_
    by_cases hG : G.Nonempty
    · have : G.card ≠ 0 := (Finset.card_pos.mpr hG).ne'
      simp [hG, this]
    · have : G.card = 0 := Finset.card_eq_zero.mpr (Finset.not_nonempty_iff_eq_empty.mp hG)
      simp [hG, this]
  rw [h2, h, Finset.range_eq_Ico]
  simp only [if_pos, Nat.add_eq_zero_iff, one_ne_zero, and_false, if_false, zero_mul, add_zero]
  rw [← Finset.range_eq_Ico, sum_Icc_shift]
-- Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C05
