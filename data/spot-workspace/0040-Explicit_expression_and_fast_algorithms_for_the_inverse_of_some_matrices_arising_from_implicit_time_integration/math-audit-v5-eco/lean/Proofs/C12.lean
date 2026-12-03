import Mathlib

/-!
Claim C12 — Eq. (2.18), second identity H^T, paper lines 376-380.

Verbatim: "H^T = F \begin{pmatrix} 0 & c_0^T \\ c_0 & C_n \end{pmatrix}"

Translation: Block matrix `[[0, c_0^T],[c_0, C_n]]` entrywise: top row `c_0^j`, first column `c_0^i`, lower-right `diag(c_1..c_n)`.
Deviations from the paper: `c_0 = 0`, `c_i ≠ 0` for `1 ≤ i ≤ n` (Theorem 2.4, l. 345), `1 ≤ n`.
-/

namespace PaperAudit.C12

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
    (∀ i, 1 ≤ i → i ≤ n → c i ≠ 0) →
    (H n).transpose = F n *
      Matrix.of fun (i j : Fin (n + 1)) =>
        if (i : ℕ) = 0 then c 0 ^ (j : ℕ)
        else if (j : ℕ) = 0 then c 0 ^ (i : ℕ)
        else if i = j then c i else 0

end PaperAudit.C12

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

theorem refuted : ¬ claim := by
  intro h
  have h1 := h 1 le_rfl (fun k => if k = 0 then 0 else 2) (by simp)
    (by intro a ha b hb hab; interval_cases a <;> interval_cases b <;> simp at hab ⊢)
    (by intro i hi1 hi2; have : i = 1 := by omega
        subst this; simp)
  have h2 := congrFun (congrFun h1 0) 1
  simp [H, F, Matrix.mul_apply, Fin.sum_univ_two] at h2

end PaperAudit.C12
