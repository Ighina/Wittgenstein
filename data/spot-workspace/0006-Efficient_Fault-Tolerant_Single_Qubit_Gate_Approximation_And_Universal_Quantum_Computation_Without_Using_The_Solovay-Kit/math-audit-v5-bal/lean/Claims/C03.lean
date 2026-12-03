import Mathlib

/-!
Claim C03 — full row rank over F_2 implies full row rank over ℝ, Method, paper line 31.

Verbatim: "Surely, H is of full row rank over F_2, the finite field of two elements; and hence it
must also be of full row rank over ℝ."

Translation: H is an r × n parity-check matrix with entries in {0,1}, stored as an integer
matrix. "Full row rank over F_2" = its rows, reduced into `ZMod 2`, are linearly independent
over `ZMod 2`; "full row rank over ℝ" = its rows, cast into ℝ, are linearly independent over ℝ.
Deviations from the paper: none (r and n arbitrary; the 0/1 entry condition is the paper's
setting, a parity-check matrix of a binary code, l. 29).
-/

namespace PaperAudit.C03

def claim : Prop :=
  ∀ (r n : ℕ) (H : Matrix (Fin r) (Fin n) ℤ),
    (∀ i j, H i j = 0 ∨ H i j = 1) →
    LinearIndependent (ZMod 2) (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ZMod 2)) →
    LinearIndependent ℝ (fun i : Fin r => fun j : Fin n => ((H i j : ℤ) : ℝ))

end PaperAudit.C03
