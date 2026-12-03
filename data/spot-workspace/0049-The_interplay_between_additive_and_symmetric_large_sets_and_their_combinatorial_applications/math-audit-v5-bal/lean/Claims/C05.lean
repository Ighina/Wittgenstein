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
