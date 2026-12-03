import Mathlib

/-!
Claim C10 — Eq. (2.16), paper lines 308-318.

Verbatim: "A = C_n V_n D_n^{-1} V_n^{-1}"

Translation: Nodes c_1..c_n indexed by `Fin n` (index shift); (2.15) stated for k = 1..n as `∑ j, A i j * c j ^ k = c i ^ (k+1) / (k+1)` with `k : Fin n` the 0-based exponent.
Deviations from the paper: Distinctness of nodes (stated l. 9). Index shift by one.
-/

namespace PaperAudit.C10


def claim : Prop :=
  ∀ (n : ℕ) (c : Fin n → ℝ), Function.Injective c →
    ∀ A : Matrix (Fin n) (Fin n) ℝ,
      (∀ (i k : Fin n), ∑ j, A i j * c j ^ (k : ℕ) = c i ^ ((k : ℕ) + 1) / (((k : ℕ) : ℝ) + 1)) →
        A = Matrix.diagonal c * Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ)) *
              (Matrix.diagonal (fun k : Fin n => ((k : ℕ) : ℝ) + 1))⁻¹ *
              (Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ)))⁻¹

end PaperAudit.C10

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C10.lean): DO NOT EDIT ====

namespace PaperAudit.C10

theorem proved : claim := by
  intro n c hc A h
  have hV : Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ)) = Matrix.vandermonde c := rfl
  have hdet : IsUnit (Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ))).det := by
    rw [hV]; exact isUnit_iff_ne_zero.mpr (Matrix.det_vandermonde_ne_zero_iff.mpr hc)
  have hD : (Matrix.diagonal (fun k : Fin n => ((k : ℕ) : ℝ) + 1))⁻¹ =
      Matrix.diagonal (fun k : Fin n => (((k : ℕ) : ℝ) + 1)⁻¹) := by
    apply Matrix.inv_eq_right_inv
    rw [Matrix.diagonal_mul_diagonal]
    have : (fun k : Fin n => (((k : ℕ) : ℝ) + 1) * (((k : ℕ) : ℝ) + 1)⁻¹) = fun _ => 1 := by
      funext k; exact mul_inv_cancel₀ (by positivity)
    rw [this]; exact Matrix.diagonal_one
  have key : A * Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ)) =
      Matrix.diagonal c * Matrix.of (fun (i k : Fin n) => c i ^ (k : ℕ)) *
        (Matrix.diagonal (fun k : Fin n => ((k : ℕ) : ℝ) + 1))⁻¹ := by
    ext i k
    rw [hD, Matrix.mul_diagonal, Matrix.mul_apply]
    simp only [Matrix.of_apply, Matrix.diagonal_mul]
    rw [h i k]
    field_simp
    ring
  rw [← key, Matrix.mul_assoc, Matrix.mul_nonsing_inv _ hdet, Matrix.mul_one]

end PaperAudit.C10
