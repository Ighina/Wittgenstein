"""Writes the Lean statement files Claims/<ID>.lean (statements only)."""
from pathlib import Path

OUT = Path(r"C:\Users\Iacopo\Documents\Github\Wittgenstein\MATH_VERIFICATION\Paper\Paper\Audit"
           r"\P0041OrchestrateMathV5Bal\Claims")

CUSP = r'''/-- Dimension `s_k` of the space of cusp forms of weight `k` for `SL(2,ℤ)`, by the classical
dimension formula (not in Mathlib): `0` for odd `k`; for even `k`, `⌊k/12⌋ - 1` if `k ≡ 2 (mod 12)`
and `⌊k/12⌋` otherwise. This gives `0` for `k ∈ {0,2,4,6,8,10,14}`, `1` for `k = 12`, `2` for
`k = 24`. -/
def cuspDim (k : ℕ) : ℕ := if k % 2 = 1 then 0 else if k % 12 = 2 then k / 12 - 1 else k / 12
'''

F = {}

F["C20"] = r'''import Mathlib

/-!
Claim C20 — Proposition 3.5 (H^1 part), §3.5, paper lines 176–186.

Verbatim: "H^1(A_{1,1}, V_\lambda) = S_{a-b+2}(-b) \oplus \mathbb{Q}(-1 - a) & a > b ; 0 & a = b"
(for λ = (a,b) even), derived in §3.4 (l. 164) from the unique summand U_{a-b,0}(-b) and
Eichler–Shimura H^1(M_{1,1},V_ℓ) = S_{ℓ+2} ⊕ Q(-1-ℓ) for ℓ > 0 even (l. 157).

Translation: only the arithmetic content of the derivation is formalized. λ = (a,b) with
a > b; "λ even" is `Even (a + b)`. Eichler–Shimura applies to ℓ = a - b only if ℓ is even and
positive; the Tate twist index of Q(-1-ℓ)(-b) is (-1-ℓ) + (-b), which must equal -1-a.
Deviations from the paper: the cohomological content (branching, Eichler–Shimura) is not
formalized; only the parity/positivity side condition and the twist arithmetic are.
-/

namespace PaperAudit.C20

def claim : Prop :=
  ∀ a b : ℕ, b < a → Even (a + b) →
    (Even (a - b) ∧ 0 < a - b) ∧ ((-1 : ℤ) - ((a : ℤ) - (b : ℤ)) + (-(b : ℤ)) = -1 - (a : ℤ))

end PaperAudit.C20
'''

F["C23"] = r'''import Mathlib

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

''' + CUSP + r'''
def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → Even (a + b) → (a, b) ≠ (0, 0) →
    ((a = b ∧ Even a ∧ cuspDim (a + b + 4) = 0) ↔ (a = 2 ∧ b = 2)) ∧
    (a = 2 ∧ b = 2 → (-1 : ℤ) - (b : ℤ) = -3)

end PaperAudit.C23
'''

F["C28"] = r'''import Mathlib

/-!
Claim C28 — §3.11, paper line 308.

Verbatim: "The smallest (a, b) satisfying both these conditions is (a, b) = (11, 1), which makes
the local system V_{11,1} the unique local system of weight ≤ 12 for which there is an ambiguity."
The conditions are "s_{a-b+2} > 0 and s_{a+b+4} > 0", for λ = (a,b) even with a > b (l. 308).

Translation: the weight of V_{a,b} is a+b; λ even is `Even (a + b)`; s_k is `cuspDim`
(classical formula). The claim: for b < a, a+b ≤ 12, a+b even, both conditions hold iff
(a,b) = (11,1). (This gives both "smallest" and "unique of weight ≤ 12".)
Deviations from the paper: none beyond rendering s_k by its dimension formula.
-/

namespace PaperAudit.C28

''' + CUSP + r'''
def claim : Prop :=
  ∀ a b : ℕ, b < a → a + b ≤ 12 → Even (a + b) →
    ((0 < cuspDim (a - b + 2) ∧ 0 < cuspDim (a + b + 4)) ↔ (a = 11 ∧ b = 1))

end PaperAudit.C28
'''

F["C30"] = r'''import Mathlib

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

''' + CUSP + r'''
def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → a + b ≤ 12 → Even (a + b) →
    ((b < a ∧ 0 < b ∧ cuspDim (a + b + 4) = 0) ↔
        (b < a ∧ 0 < b ∧ a + b ≠ 8 ∧ a + b ≠ 12)) ∧
    ((b < a ∧ 0 < cuspDim (a - b + 2) ∧ cuspDim (a + b + 4) = 0) ↔ (a = 10 ∧ b = 0)) ∧
    (a = 10 ∧ b = 0 → cuspDim (a - b + 2) = 1 ∧ (-1 : ℤ) - (b : ℤ) = -1) ∧
    (a = b ∧ Even a → cuspDim (a + b + 4) - 1 = 0)

end PaperAudit.C30
'''

F["C33"] = r'''import Mathlib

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

''' + CUSP + r'''
def claim : Prop :=
  ∀ a b : ℕ, b ≤ a → 14 ≤ a + b → Even (a + b) → 0 < cuspDim (a + b + 4)

end PaperAudit.C33
'''

F["C35"] = r'''import Mathlib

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

''' + CUSP + r'''
def claim : Prop :=
  cuspDim 24 = 2 ∧ (∀ k : ℕ, k < 24 → cuspDim k ≤ 1) ∧
    (∀ a : ℕ, Even a → 2 ≤ cuspDim (2 * a + 4) → 10 ≤ a) ∧
    cuspDim (10 + 10 + 4) - 1 = 1 ∧ (-(10 : ℤ)) - 1 = -11

end PaperAudit.C35
'''

F["C38"] = r'''import Mathlib

/-!
Claim C38 — §4.3, paper line 356, with Table 4 (l. 410–425).

Verbatim: "However, \(h_\lambda\) is genuinely a rational function for \(|\lambda| \geq 4\).
These rational functions for \(n = 4, 5\) are tabulated in Table 4, placed on a common
denominator."  Table 4 lists N_λ = h_λ · (1 − Lt)(1 + Lt) for every partition λ of 4 and 5.

Translation: on Table 4, h_λ = N_λ / D with D = (1 − Lt)(1 + Lt), and h_λ is a polynomial iff
D ∣ N_λ in ℤ[L, t] (D is primitive, so divisibility over ℚ(L)[t] and over ℤ[L,t] agree for
these N_λ). ℤ[L,t] is `MvPolynomial (Fin 2) ℤ` with L = X 0, t = X 1; the twelve numerators of
Table 4 are listed in the table's row order (4), (3,1), (2²), (2,1²), (1⁴), (5), (4,1), (3,2),
(3,1²), (2²,1), (2,1³), (1⁵), copied from the table. Claim: no numerator in Table 4 is
divisible by D.
Deviations from the paper: the paper's claim is for all |λ| ≥ 4; this statement covers the
tabulated |λ| ∈ {4, 5} only (a weakening: a refutation transfers, a proof does not).
-/

namespace PaperAudit.C38

open MvPolynomial

noncomputable section

/-- Lefschetz class `L`. -/
def L : MvPolynomial (Fin 2) ℤ := X 0
/-- Grading variable `t`. -/
def t : MvPolynomial (Fin 2) ℤ := X 1

/-- Table 4 numerators `h_λ · (1 − Lt)(1 + Lt)`, in the table's row order. -/
def table4 : List (MvPolynomial (Fin 2) ℤ) :=
  [ 1 - L * t + (L ^ 2 + L) * t ^ 2 - L ^ 3 * t ^ 3 + L ^ 3 * t ^ 5 - (L ^ 5 + L ^ 4) * t ^ 6
      + L ^ 5 * t ^ 7,
    L * t ^ 2 - (L ^ 5 - L ^ 4) * t ^ 6,
    L ^ 3 * t ^ 4 - (L ^ 4 - L ^ 3) * t ^ 5 + (L ^ 5 - L ^ 4) * t ^ 6 - (L ^ 6 - L ^ 5) * t ^ 7,
    0,
    0,
    1 - L * t + (L ^ 2 + L) * t ^ 2 - L ^ 3 * t ^ 3 + L ^ 3 * t ^ 5 - (L ^ 5 + L ^ 4) * t ^ 6
      + 2 * L ^ 5 * t ^ 7,
    L * t ^ 2 + L ^ 3 * t ^ 5 - (L ^ 5 - L ^ 4) * t ^ 6 + L ^ 5 * t ^ 7 + L ^ 6 * t ^ 8,
    L ^ 2 * t ^ 3 + L ^ 3 * t ^ 5 + L ^ 4 * t ^ 6 - (L ^ 6 - L ^ 5) * t ^ 7 + L ^ 6 * t ^ 8,
    L ^ 4 * t ^ 5 - (L ^ 5 - 2 * L ^ 4) * t ^ 6 + (L ^ 6 - L ^ 5) * t ^ 7
      - (L ^ 7 - L ^ 6) * t ^ 8,
    L ^ 3 * t ^ 4 - (L ^ 4 - L ^ 3) * t ^ 5 + (L ^ 5 - L ^ 4) * t ^ 6
      - (L ^ 6 - 2 * L ^ 5) * t ^ 7,
    0,
    0 ]

/-- `h_λ` is "genuinely a rational function" for every row of Table 4. -/
def claim : Prop :=
  ∀ N ∈ table4, ¬ ((1 - L * t) * (1 + L * t) ∣ N)

end

end PaperAudit.C38
'''

for k, v in F.items():
    (OUT / f"{k}.lean").write_text(v, encoding="utf-8", newline="\n")
    print("wrote", k)
