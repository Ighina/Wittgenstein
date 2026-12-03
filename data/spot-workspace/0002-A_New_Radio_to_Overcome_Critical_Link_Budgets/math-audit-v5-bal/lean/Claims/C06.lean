import Mathlib

/-!
Claim C06 — §III.A, paper line 68.

Verbatim: "If the matrix F_b is unitary, the data symbols x_{b,n} can be recovered without crosstalk by the matched filters f_{b,n}†."

Translation: Matched filter of row m applied to the received row r: `r ⬝ᵥ star (f_m)` = Σ_t r_t conj(f_{m,t}). 'Without crosstalk' = the output is h_m x_{b,m}, independent of the other symbols.
Deviations from the paper: `N ≤ T` implicit. The T-fold SINR improvement in the same sentence is not part of this statement (claim C07).
-/

open scoped Matrix

namespace PaperAudit.C06

/-- The paper's `diag(x)` (l. 60): the `N × T` matrix with `x n` at position `(n, n)`
and zeros elsewhere. -/
def diagNT {N T : ℕ} (x : Fin N → ℂ) : Matrix (Fin N) (Fin T) ℂ :=
  fun i j => if (i : ℕ) = (j : ℕ) then x i else 0

def claim : Prop :=
  ∀ (N T : ℕ) (hNT : N ≤ T) (h x : Fin N → ℂ) (F : Matrix (Fin T) (Fin T) ℂ),
    F ∈ Matrix.unitaryGroup (Fin T) ℂ → ∀ m : Fin N,
      Matrix.vecMul h (diagNT x * F) ⬝ᵥ star (F (Fin.castLE hNT m)) = h m * x m

end PaperAudit.C06
