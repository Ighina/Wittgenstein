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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C06.lean): DO NOT EDIT ====

namespace PaperAudit.C06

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
  intro N T hNT h x F hF m
  rw [rowform hNT h x F]
  have hU : F * star F = 1 := Matrix.mem_unitaryGroup_iff.mp hF
  have key : ∀ n : Fin N, F (Fin.castLE hNT n) ⬝ᵥ star (F (Fin.castLE hNT m)) =
      if n = m then 1 else 0 := by
    intro n
    have := congr_fun (congr_fun hU (Fin.castLE hNT n)) (Fin.castLE hNT m)
    rw [Matrix.mul_apply] at this
    simp only [dotProduct]
    simp only [Matrix.star_apply] at this
    rw [show (∑ t, F (Fin.castLE hNT n) t * star (F (Fin.castLE hNT m)) t) = _ from this]
    simp [Matrix.one_apply, Fin.ext_iff]
  have e : ∀ n : Fin N, ((h n * x n) • F (Fin.castLE hNT n)) ⬝ᵥ star (F (Fin.castLE hNT m)) =
      (h n * x n) * (if n = m then 1 else 0) := by
    intro n
    rw [smul_dotProduct, smul_eq_mul, key n]
  have e2 : (∑ n : Fin N, (h n * x n) • F (Fin.castLE hNT n)) ⬝ᵥ star (F (Fin.castLE hNT m)) =
      ∑ n : Fin N, ((h n * x n) • F (Fin.castLE hNT n)) ⬝ᵥ star (F (Fin.castLE hNT m)) := by
    simp only [dotProduct, Finset.sum_apply, Finset.sum_mul]
    exact Finset.sum_comm
  rw [e2]
  simp [e]

end PaperAudit.C06
