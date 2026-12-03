import Mathlib

/-!
Claim C05 — Eq. (4), §III.A, paper lines 54–68.

Verbatim: "h T_b = Σ_{n=0}^{N-1} h_n x_{b,n} f_{b,n}, with f_{b,n} the n-th row of F_b ∈ ℂ^{T×T}, T_b = diag(x_b) F_b."

Translation: diag is `diagNT` (N × T); the n-th row of F is `F (Fin.castLE hNT n)`.
Deviations from the paper: `N ≤ T` is implicit (needed for the N × T diagonal and for rows n < N to exist).
-/

open scoped Matrix

namespace PaperAudit.C05

/-- The paper's `diag(x)` (l. 60): the `N × T` matrix with `x n` at position `(n, n)`
and zeros elsewhere. -/
def diagNT {N T : ℕ} (x : Fin N → ℂ) : Matrix (Fin N) (Fin T) ℂ :=
  fun i j => if (i : ℕ) = (j : ℕ) then x i else 0

def claim : Prop :=
  ∀ (N T : ℕ) (hNT : N ≤ T) (h x : Fin N → ℂ) (F : Matrix (Fin T) (Fin T) ℂ),
    Matrix.vecMul h (diagNT x * F) = ∑ n : Fin N, (h n * x n) • F (Fin.castLE hNT n)

end PaperAudit.C05
