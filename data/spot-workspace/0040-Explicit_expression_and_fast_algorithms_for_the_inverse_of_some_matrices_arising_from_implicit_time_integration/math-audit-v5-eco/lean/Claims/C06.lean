import Mathlib

/-!
Claim C06 — Theorem 2.2 (binomial form with (2.8),(2.9)), paper lines 214-244.

Verbatim: "\frac{(-1)^{j-i} \binom{c_n}{c_i}}{c_j - c_i} \binom{c_n}{c_j}^{-1}, i \neq j"

Translation: Generalized binomial `gb` per (2.8), (2.9); `(-1)^{j-i}` is an integer power.
Deviations from the paper: `1 ≤ n` implicit (so that i = n and i = 0 differ).
-/

namespace PaperAudit.C06

/-- Vandermonde matrix `V_{kj} = c_j ^ k` (paper l. 20-24), rows indexed by the power. -/
def V (n : ℕ) (c : ℕ → ℝ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun k j => c (j : ℕ) ^ (k : ℕ)

/-- The matrix `H` of (1.1): entries `H_{i,i-1} = i`, zero elsewhere. -/
def H (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun i j => if (j : ℕ) + 1 = (i : ℕ) then ((i : ℕ) : ℝ) else 0

/-- Generalized binomial `binom(c_n, c_i)`: (2.8) for `0 < i < n`, (2.9) for `i = n` and `i = 0`.
Case `i = n` is tested first. -/
noncomputable def gb (n : ℕ) (c : ℕ → ℝ) (i : ℕ) : ℝ :=
  if i = n then 1
  else if i = 0 then
    (-1 : ℝ) ^ n * (∏ k ∈ Finset.range n, (c n - c k)) / ∏ k ∈ Finset.range n, (c (n - k) - c 0)
  else
    (∏ k ∈ Finset.range n, (c n - c k)) /
      ((-1 : ℝ) ^ (n - i) * ∏ k ∈ (Finset.range (n + 1)).erase i, (c i - c k))

def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (c : ℕ → ℝ), (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    ∀ i j : Fin (n + 1), i ≠ j →
      ((V n c)⁻¹ * H n * V n c) i j =
        (-1 : ℝ) ^ ((j : ℤ) - (i : ℤ)) * gb n c i / (c j - c i) * (gb n c j)⁻¹

end PaperAudit.C06
