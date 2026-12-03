import Mathlib

/-!
Claim C35 — Remark 3.19, paper line 342.

Verbatim: "the first case where such a class occurs is when λ = (10, 10), since 24 is the smallest
weight for which the space of cusp forms of SL(2, Z) is of dimension > 1. The fact that
H^2(M_2, V_{10,10}) ≅ Q(-11) ..."

Translation: pure classes in H^2(M_2,V_{a,b}) are the coker summand Q(-b-1)^{s_{a+b+4}-1} with
a = b even (l. 333, 3.17); it is nonzero iff s_{2a+4} ≥ 2. Claim: (i) s_24 = 2; (ii) s_k ≤ 1 for
every k < 24; (iii) every even a with s_{2a+4} ≥ 2 has a ≥ 10; (iv) at λ = (10,10) the
multiplicity s_24 - 1 is 1 and the twist -b-1 is -11. s_k is `cuspDim` (classical formula).
Deviations from the paper: only the arithmetic is formalized.
-/

namespace PaperAudit.C35

/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12

def claim : Prop :=
  cuspDim 24 = 2 ∧ (∀ k : ℕ, k < 24 → cuspDim k ≤ 1) ∧
    (∀ a : ℕ, Even a → 2 ≤ cuspDim (2 * a + 4) → 10 ≤ a) ∧
    cuspDim (10 + 10 + 4) - 1 = 1 ∧ (-(10 : ℤ)) - 1 = -11

end PaperAudit.C35
