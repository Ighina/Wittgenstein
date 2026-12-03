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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C05.lean): DO NOT EDIT ====

namespace PaperAudit.C05

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma rowform {N T : ℕ} (hNT : N ≤ T) (h x : Fin N → ℂ) (F : Matrix (Fin T) (Fin T) ℂ) :
    Matrix.vecMul h (diagNT x * F) = ∑ n : Fin N, (h n * x n) • F (Fin.castLE hNT n) := by
  ext j
  simp only [Matrix.vecMul, dotProduct, Finset.sum_apply, Pi.smul_apply, smul_eq_mul]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  have hm : (diagNT x * F : Matrix (Fin N) (Fin T) ℂ) i j = ∑ k, diagNT x i k * F k j := rfl
  rw [hm, mul_assoc]
  congr 1
  rw [Finset.sum_eq_single (Fin.castLE hNT i)]
  · simp [diagNT]
  · intro b _ hb
    have : (i : ℕ) ≠ (b : ℕ) := fun e => hb (Fin.ext (by simpa using e.symm))
    simp [diagNT, this]
  · simp

theorem proved : claim := by
  intro N T hNT h x F
  exact rowform hNT h x F

end PaperAudit.C05
