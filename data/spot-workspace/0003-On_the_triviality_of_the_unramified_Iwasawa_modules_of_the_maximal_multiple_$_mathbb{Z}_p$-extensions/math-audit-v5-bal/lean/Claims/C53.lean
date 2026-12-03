import Mathlib

/-!
Claim C53 — Corollary 4.1.6, rank characterisation of A' (as printed), §4.1, lines 716–739.

Verbatim: "there is a linear map ⟨γ, x, y, z⟩ → ⟨γ, x, y, z⟩ whose cokernel is A(k) and whose
representation matrix is A'. So, it suffices to consider the rank of A'‾ := A' mod p:
A(k) = 0 ⟺ rank A'‾ = 3; A(k) is cyclic ⟺ rank A'‾ = 2; dim_{F_p} A(k)/pA(k) = 2 ⟺ rank A'‾ = 1."

Translation: A' = [[1,0,0,0],[0,a,b,c],[0,−c,a,b],[0,−b,−c,a]] (l. 723–728). A(k) is the cokernel of
A' : Z_p^4 → Z_p^4, so A(k)/pA(k) is the cokernel of A'‾ over F_p and
dim_{F_p} A(k)/pA(k) = 4 − rank A'‾. Hence (A(k) finite):
  A(k) = 0 ⟺ dim A(k)/p = 0;  A(k) (non-trivial) cyclic ⟺ dim A(k)/p = 1;  dim A(k)/p = 2 as printed.
Residues a, b, c ∈ ZMod p range over all values. The claim formalises all three printed lines with
d := 4 − rank A'‾.
Version 2: revised after the statement audit (v1 formalised only the first line).
Deviations from the paper: "A(k) is cyclic" read as non-trivial cyclic (dim A(k)/p = 1), as in the
rest of the paper; A(k) encoded through dim_{F_p} A(k)/p = 4 − rank A'‾ (Nakayama).
-/

namespace PaperAudit.C53

/-- The presentation matrix A' of l. 723–728, reduced mod p. -/
def Aprime {p : ℕ} (a b c : ZMod p) : Matrix (Fin 4) (Fin 4) (ZMod p) :=
  !![1, 0, 0, 0; 0, a, b, c; 0, -c, a, b; 0, -b, -c, a]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    (4 - (Aprime a b c).rank = 0 ↔ (Aprime a b c).rank = 3) ∧
    (4 - (Aprime a b c).rank = 1 ↔ (Aprime a b c).rank = 2) ∧
    (4 - (Aprime a b c).rank = 2 ↔ (Aprime a b c).rank = 1)

end PaperAudit.C53
