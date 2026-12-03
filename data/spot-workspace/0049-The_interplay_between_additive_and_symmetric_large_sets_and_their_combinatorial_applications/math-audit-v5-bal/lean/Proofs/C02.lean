import Mathlib

/-!
Claim C02 — l. 94.

Verbatim: "For all a_1, …, a_n, \prod_{j=1}^n (a_j + 1) = \sum_{j=1}^n e_j(a_1, \ldots, a_n) + 1"

Translation: e_j is the standard elementary symmetric polynomial (see C01 for the paper's inconsistent display). a_j integers. Deviations: none.
-/

namespace PaperAudit.C02

/-- The elementary symmetric polynomial `e_j` evaluated at `X` (standard meaning). -/
def esymm {R : Type*} [CommRing R] {n : ℕ} (j : ℕ) (X : Fin n → R) : R :=
  ∑ G ∈ (Finset.univ : Finset (Fin n)).powersetCard j, ∏ s ∈ G, X s

def claim : Prop :=
  ∀ (n : ℕ) (a : Fin n → ℤ),
    ∏ j : Fin n, (a j + 1) = (∑ j ∈ Finset.Icc 1 n, esymm j a) + 1

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

theorem proved : claim := by
  intro n a
  have h1 : ∏ j : Fin n, (1 + a j) = ∑ t ∈ (Finset.univ : Finset (Fin n)).powerset, ∏ i ∈ t, a i :=
    Finset.prod_one_add _
  have h2 : ∑ t ∈ (Finset.univ : Finset (Fin n)).powerset, ∏ i ∈ t, a i
      = ∑ j ∈ Finset.range (n + 1), esymm j a := by
    rw [Finset.powerset_card_disjiUnion]
    simp [esymm]
    exact Finset.sum_biUnion (fun i _ j _ hij => Finset.pairwise_disjoint_powersetCard _ hij)
  have h3 : ∑ j ∈ Finset.range (n + 1), esymm j a = (∑ j ∈ Finset.Icc 1 n, esymm j a) + 1 := by
    rw [Finset.range_eq_Ico, Finset.sum_eq_sum_Ico_succ_bot (by omega)]
    have : esymm 0 a = 1 := by simp [esymm]
    rw [this, add_comm]
    rfl
  simp only [add_comm _ (1:ℤ)] at *
  rw [h1, h2, h3]
-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C02
