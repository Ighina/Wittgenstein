import Mathlib

/-!
Claim C03 — l. 100-104.

Verbatim: "for l, k ≠ 0: \prod_{j=1}^n (l a_j + k) = l c + k \iff c = \sum_{j=1}^n l^{j-1} k^{n-j} e_j(a_1, \ldots, a_n) + \frac{k^n - k}{l}"

Translation: l, k nonzero integers (Def 2.5), a_j integers, c rational (c ∈ ℤ is the subject of l. 106). Computation in ℚ. Natural-number exponents j-1, n-j with 1 ≤ j ≤ n. Deviations: n ≥ 1 (n counts variables, l. 88).
-/

namespace PaperAudit.C03

/-- The elementary symmetric polynomial `e_j` evaluated at `X` (standard meaning). -/
def esymm {R : Type*} [CommRing R] {n : ℕ} (j : ℕ) (X : Fin n → R) : R :=
  ∑ G ∈ (Finset.univ : Finset (Fin n)).powersetCard j, ∏ s ∈ G, X s

def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (l k : ℤ), l ≠ 0 → k ≠ 0 → ∀ (a : Fin n → ℤ) (c : ℚ),
    (∏ j : Fin n, ((l : ℚ) * a j + k) = l * c + k ↔
      c = (∑ j ∈ Finset.Icc 1 n, (l : ℚ) ^ (j - 1) * (k : ℚ) ^ (n - j) * esymm j (fun i => (a i : ℚ)))
          + ((k : ℚ) ^ n - k) / l)

end PaperAudit.C03

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C03.lean): DO NOT EDIT ====

namespace PaperAudit.C03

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
  intro n hn l k hl hk a c
  set X : Fin n → ℚ := fun i => (a i : ℚ) with hX
  have hp : ∏ j : Fin n, ((l : ℚ) * a j + k)
      = ∑ j ∈ Finset.range (n+1), ((l:ℚ)^j * (k:ℚ)^(n-j)) * esymm j X := by
    rw [← regroup (fun j => (l:ℚ)^j * (k:ℚ)^(n-j)) X]
    rw [Finset.prod_add]
    refine Finset.sum_congr rfl fun t _ => ?_
    rw [Finset.prod_mul_distrib, Finset.prod_const, Finset.prod_const, Finset.card_sdiff_of_subset
      (Finset.subset_univ t)]
    simp [hX, mul_assoc, mul_comm, mul_left_comm]
  rw [hp, Finset.sum_range_succ', sum_Icc_shift]
  have e0 : esymm 0 X = 1 := by simp [esymm]
  have hS : ∑ x ∈ Finset.range n, ((l:ℚ)^(x+1) * (k:ℚ)^(n-(x+1))) * esymm (x+1) X
      = l * ∑ x ∈ Finset.range n, (l:ℚ)^(x+1-1) * (k:ℚ)^(n-(x+1)) * esymm (x+1) X := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun x _ => ?_
    simp [pow_succ]; ring
  rw [hS, e0]
  have hl' : (l:ℚ) ≠ 0 := by exact_mod_cast hl
  simp only [pow_zero, Nat.sub_zero, one_mul, mul_one]
  constructor
  · intro h
    field_simp
    linarith
  · intro h
    rw [h]
    field_simp
    ring

-- Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C03
