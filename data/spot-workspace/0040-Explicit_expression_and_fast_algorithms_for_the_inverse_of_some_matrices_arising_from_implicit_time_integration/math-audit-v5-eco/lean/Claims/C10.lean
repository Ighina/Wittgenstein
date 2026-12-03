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
