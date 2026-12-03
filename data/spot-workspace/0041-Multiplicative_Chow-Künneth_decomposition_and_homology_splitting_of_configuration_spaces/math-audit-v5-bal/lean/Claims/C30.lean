import Mathlib

/-!
Claim C30 — Theorem 3.13, §3.13, paper lines 312–321 (derivation l. 221–310).

Verbatim: "Let λ = (a,b) be even, and suppose that a + b ≤ 12. Then H^2(M_2, V_λ) ≅
Q(-a-2) if a > b > 0 and a + b ∉ {8, 12}; S_{12}(-1) if (a,b) = (10,0); 0 otherwise."

Translation (combinatorial core of the derivation): from the Gysin sequence (l. 113),
H^2(M_2,V_λ) ≅ coker(H^0(A_{1,1})(-1) → H^2(A_2)) ⊕ ker(H^1(A_{1,1})(-1) → H^3(A_2)).
* coker: H^2(A_2) = Q(-1-b)^{s_{a+b+4}} only if a = b even (l. 195); the Gysin map from the
  1-dimensional source is nonzero when s_{a+b+4} > 0 (l. 200); the coker has dimension
  s_{a+b+4} - 1 (truncated) and must vanish in the range;
* Eisenstein summand Q(-2-a) of H^1(A_{1,1})(-1) (a > b): killed iff s_{a+b+4} > 0
  (Watanabe, l. 227) or b = 0 (§3.10); survives iff b > 0 and s_{a+b+4} = 0;
* cusp summand S_{a-b+2}(-1-b) (a > b): exists iff s_{a-b+2} > 0; killed when s_{a+b+4} > 0
  (needed only at (11,1), §3.12); survives iff s_{a-b+2} > 0 and s_{a+b+4} = 0.
The claim: for b ≤ a, a+b ≤ 12, a+b even, the survival conditions are equivalent to the
theorem's cases: Eisenstein ⇔ a > b > 0 ∧ a+b ∉ {8,12}; cusp ⇔ (a,b) = (10,0), where it is
one copy of S_12 with twist -1-b = -1; coker = 0. s_k is `cuspDim` (classical formula).
Deviations from the paper: the cohomological inputs (3.7, 3.9, 3.10, 3.12) are encoded as the
case conditions above, not formalized; the Gysin map on the cusp summand for s_{a+b+4} > 0 is
taken as nonzero, which the paper establishes only at (11,1), the only such case in range (C28).
-/

namespace PaperAudit.C30

/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12

def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → a + b ≤ 12 → Even (a + b) →
    ((b < a ∧ 0 < b ∧ cuspDim (a + b + 4) = 0) ↔
        (b < a ∧ 0 < b ∧ a + b ≠ 8 ∧ a + b ≠ 12)) ∧
    ((b < a ∧ 0 < cuspDim (a - b + 2) ∧ cuspDim (a + b + 4) = 0) ↔ (a = 10 ∧ b = 0)) ∧
    (a = 10 ∧ b = 0 → cuspDim (a - b + 2) = 1 ∧ (-1 : ℤ) - (b : ℤ) = -1) ∧
    (a = b ∧ Even a → cuspDim (a + b + 4) - 1 = 0)

end PaperAudit.C30
