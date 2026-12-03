import Mathlib

/-!
Claim C33 — §3.16–3.17, paper lines 329–338.

Verbatim: "H^2(M_2, V_λ) is either given by the expression in the conjecture, or it contains an
additional summand, which is itself a summand of S_{a-b+2}(-b-1)." (λ even, a + b ≥ 14)

Translation (arithmetic core of the status claim): with the bookkeeping of Theorem 3.13 (C30),
the status claim follows once s_{a+b+4} > 0 for all even λ with a + b ≥ 14: then the Gysin map
on H^0 is nonzero (coker Q(-b-1)^{s-1} when a = b even, matching the conjecture) and the
Eisenstein summand is killed (Watanabe, l. 227). Claim: b ≤ a, 14 ≤ a+b, a+b even ⇒
s_{a+b+4} > 0. s_k is `cuspDim` (classical formula).
Deviations from the paper: only this arithmetic input is formalized.
-/

namespace PaperAudit.C33

/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12

def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → 14 ≤ a + b → Even (a + b) → 0 < cuspDim (a + b + 4)

end PaperAudit.C33
