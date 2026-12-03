import Mathlib

/-!
Claim C05 — Theorem 2.2 (product form), paper lines 231-238.

Verbatim: "W_{ij} = \frac{1}{c_j - c_i} \prod_{k \neq j} (c_j - c_k) / \prod_{k \neq i} (c_i - c_k), i \neq j; \sum_{k \neq i} \frac{1}{c_i - c_k}, i = j"

Translation: `W = V⁻¹ * H * V` with Mathlib matrix inverse; reals.
Deviations from the paper: `1 ≤ n` not required; real nodes only (paper says real or complex, V real).
-/

namespace PaperAudit.C05

/-- Vandermonde matrix `V_{kj} = c_j ^ k` (paper l. 20-24), rows indexed by the power. -/
def V (n : ℕ) (c : ℕ → ℝ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun k j => c (j : ℕ) ^ (k : ℕ)

/-- The matrix `H` of (1.1): entries `H_{i,i-1} = i`, zero elsewhere. -/
def H (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun i j => if (j : ℕ) + 1 = (i : ℕ) then ((i : ℕ) : ℝ) else 0

def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i j : Fin (n + 1),
      ((V n c)⁻¹ * H n * V n c) i j =
        if i ≠ j then
          (1 / (c j - c i)) * (∏ k ∈ (Finset.range (n + 1)).erase (j : ℕ), (c j - c k)) /
            ∏ k ∈ (Finset.range (n + 1)).erase (i : ℕ), (c i - c k)
        else ∑ k ∈ (Finset.range (n + 1)).erase (i : ℕ), 1 / (c i - c k)

end PaperAudit.C05
