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
