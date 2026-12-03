import Mathlib

/-!
Claim C04 — solvability and non-uniqueness of Hv = w over ℝ, Method, paper line 31.

Verbatim: "Therefore, for any given w ∈ ℝ^{n−k}, the equation Hv = w has solution in ℝ^n
though it is not unique for k > 0."

Translation: H is a real (n−k) × n matrix whose rows are linearly independent over ℝ (the
conclusion of the preceding sentence, C03, which is what "Therefore" draws on). Then every
w ∈ ℝ^{n−k} has a preimage v with H v = w, and if k > 0 there are two distinct preimages.
Deviations from the paper: `k ≤ n` made explicit (H has n − k rows, l. 29–31; [n,k,d] code).
The full-row-rank premise is a hypothesis because the paper derives this sentence from it
("Therefore").
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (n k : ℕ), k ≤ n → ∀ (H : Matrix (Fin (n - k)) (Fin n) ℝ),
    LinearIndependent ℝ (fun i : Fin (n - k) => H i) →
    (∀ w : Fin (n - k) → ℝ, ∃ v : Fin n → ℝ, Matrix.mulVec H v = w) ∧
    (0 < k → ∀ w : Fin (n - k) → ℝ,
      ∃ v₁ v₂ : Fin n → ℝ, v₁ ≠ v₂ ∧ Matrix.mulVec H v₁ = w ∧ Matrix.mulVec H v₂ = w)

end PaperAudit.C04
