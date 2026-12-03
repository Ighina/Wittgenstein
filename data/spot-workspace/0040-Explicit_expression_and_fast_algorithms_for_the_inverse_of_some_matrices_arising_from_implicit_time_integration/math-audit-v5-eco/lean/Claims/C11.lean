import Mathlib

/-!
Claim C11 — Eq. (2.18), first identity V^T F, paper lines 376-380.

Verbatim: "V^T F = \begin{pmatrix} 0 & e_1^T \\ c_0 & V_n \end{pmatrix}"

Translation: Block matrix `[[0, e_1^T],[c_0, V_n]]` written entrywise: top-left 0; top row `e_1^T`; first column the vector `(c_0, c_0^2, ..., c_0^n)`; lower-right `V_n` with entries `c_i^(j-1)`.
Deviations from the paper: `c_0 = 0` (Theorem 2.4, l. 345), `1 ≤ n`.
-/

namespace PaperAudit.C11

/-- Vandermonde matrix `V_{kj} = c_j ^ k` (paper l. 20-24), rows indexed by the power. -/
def V (n : ℕ) (c : ℕ → ℝ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun k j => c (j : ℕ) ^ (k : ℕ)

/-- The matrix `H` of (1.1): entries `H_{i,i-1} = i`, zero elsewhere. -/
def H (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun i j => if (j : ℕ) + 1 = (i : ℕ) then ((i : ℕ) : ℝ) else 0

/-- The nilpotent shift `F` of l. 368-373: ones on the superdiagonal. -/
def F (n : ℕ) : Matrix (Fin (n + 1)) (Fin (n + 1)) ℝ :=
  Matrix.of fun a b => if (b : ℕ) = (a : ℕ) + 1 then 1 else 0

def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (c : ℕ → ℝ), c 0 = 0 → (∀ a ≤ n, ∀ b ≤ n, c a = c b → a = b) →
    (V n c).transpose * F n =
      Matrix.of fun (i j : Fin (n + 1)) =>
        if (i : ℕ) = 0 then (if (j : ℕ) = 1 then 1 else 0)
        else if (j : ℕ) = 0 then c 0 ^ (i : ℕ)
        else c i ^ ((j : ℕ) - 1)

end PaperAudit.C11
