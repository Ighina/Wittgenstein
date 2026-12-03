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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

theorem proved : claim := by
  intro n hn c h0 _
  ext i j
  simp only [Matrix.mul_apply, Matrix.transpose_apply, V, F, Matrix.of_apply]
  have key : ∀ k : Fin (n+1), (c i ^ (k:ℕ) * if (j:ℕ) = (k:ℕ) + 1 then (1:ℝ) else 0)
      = if (k:ℕ) + 1 = j then c i ^ (k:ℕ) else 0 := by
    intro k
    by_cases h : (j:ℕ) = k + 1 <;> simp [h, eq_comm]
  simp only [key]
  rcases Nat.eq_zero_or_pos (j:ℕ) with hj | hj
  · rw [Finset.sum_eq_zero (fun k _ => by simp; omega)]
    by_cases hi : (i:ℕ) = 0
    · simp [hi, hj]
    · simp [hi, hj, h0]
  · have hk : (j:ℕ) - 1 < n + 1 := by omega
    rw [Finset.sum_eq_single (⟨(j:ℕ) - 1, hk⟩ : Fin (n+1))]
    · by_cases hi : (i:ℕ) = 0
      · by_cases h1 : (j:ℕ) = 1
        · simp [hi, h1, h0]
        · have : (j:ℕ) - 1 ≠ 0 := by omega
          simp [hi, h1, h0, this]
      · simp [hi, hj.ne', show (j:ℕ) - 1 + 1 = j by omega]
    · intro b _ hb
      have : (b:ℕ) ≠ (j:ℕ) - 1 := fun h => hb (Fin.ext h)
      simp; omega
    · simp

end PaperAudit.C11
