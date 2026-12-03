import Mathlib

/-!
Claim C08 — Corollary 2.3, paper lines 276-284.

Verbatim: "W_{ij} = \sum_{p=1}^i \frac{1}{p} - \sum_{p=1}^{n-i} \frac{1}{p}, i = j; \frac{(-1)^{j-i} \binom{n}{i}}{j-i} \binom{n}{j}^{-1}, i \neq j"

Translation: c_i = i; V, H as in (1.1).
Deviations from the paper: `1 ≤ n` not required.
-/

namespace PaperAudit.C08

/-- Vandermonde matrix `V_{kj} = c_j ^ k` (paper l. 20-24), rows indexed by the power. -/
def V (n : ℕ) (c : ℕ → ℝ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun k j => c (j : ℕ) ^ (k : ℕ)

/-- The matrix `H` of (1.1): entries `H_{i,i-1} = i`, zero elsewhere. -/
def H (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun i j => if (j : ℕ) + 1 = (i : ℕ) then ((i : ℕ) : ℝ) else 0

def claim : Prop :=
  ∀ (n : ℕ) (i j : Fin (n + 1)),
      ((V n (fun k => (k : ℝ)))⁻¹ * H n * V n (fun k => (k : ℝ))) i j =
        if i = j then
          (∑ p ∈ Finset.Icc 1 (i : ℕ), (1 : ℝ) / p) - ∑ p ∈ Finset.Icc 1 (n - (i : ℕ)), (1 : ℝ) / p
        else
          (-1 : ℝ) ^ ((j : ℤ) - (i : ℤ)) * (n.choose i : ℝ) / (((j : ℕ) : ℝ) - ((i : ℕ) : ℝ)) *
            ((n.choose j : ℝ))⁻¹

end PaperAudit.C08
