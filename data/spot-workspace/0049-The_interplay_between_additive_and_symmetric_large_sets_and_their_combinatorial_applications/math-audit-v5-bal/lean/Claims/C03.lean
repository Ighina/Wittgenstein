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
