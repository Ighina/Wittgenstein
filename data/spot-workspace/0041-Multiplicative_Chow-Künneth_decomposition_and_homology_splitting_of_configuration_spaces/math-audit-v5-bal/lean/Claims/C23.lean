import Mathlib

/-!
Claim C23 — Theorem 3.8, §3.7–3.8, paper lines 212–219 (derivation l. 200–212).

Verbatim: "H^1(M_2, V_\lambda) \cong \begin{cases} \mathbb{Q}(-3) & \text{if } \lambda = (2,2) \\
0 & \text{otherwise.} \end{cases}"

Translation (combinatorial core of the derivation): by the Gysin sequence (l. 113) and
H^1(A_2,V_λ) = 0, H^1(M_2,V_λ) is the kernel of the Gysin map on H^0(A_{1,1},V_λ)(-1),
which is Q(-b)(-1) = Q(-1-b) when a = b ≡ 0 (mod 2) (Prop 3.5) and 0 otherwise; the Gysin map
lands in H^2(A_2,V_λ) = Q(-1-b)^{s_{a+b+4}} and is nonzero whenever s_{a+b+4} > 0 (l. 200).
So H^1 ≠ 0 iff a = b, a even, s_{a+b+4} = 0. The claim: for λ = (a,b) ≠ (0,0), b ≤ a,
a+b even, this condition holds iff (a,b) = (2,2), and then the twist -1-b equals -3.
s_k is `cuspDim` (classical formula, see its docstring).
Deviations from the paper: H^1(A_2,V_λ) = 0 (λ ≠ 0) is implicit in the paper and not
formalized; the sheaf-theoretic content is replaced by the case analysis it reduces to.
-/

namespace PaperAudit.C23

/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12

def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → Even (a + b) → (a, b) ≠ (0, 0) →
    ((a = b ∧ Even a ∧ cuspDim (a + b + 4) = 0) ↔ (a = 2 ∧ b = 2)) ∧
    (a = 2 ∧ b = 2 → (-1 : ℤ) - (b : ℤ) = -3)

end PaperAudit.C23
