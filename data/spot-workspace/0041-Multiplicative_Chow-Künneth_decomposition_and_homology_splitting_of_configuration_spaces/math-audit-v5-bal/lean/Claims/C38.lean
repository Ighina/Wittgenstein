import Mathlib

/-!
Claim C38 — §4.3, paper line 356, with Table 4 (l. 410–425).

Verbatim: "However, \(h_\lambda\) is genuinely a rational function for \(|\lambda| \geq 4\).
These rational functions for \(n = 4, 5\) are tabulated in Table 4, placed on a common
denominator."  Table 4 lists N_λ = h_λ · (1 − Lt)(1 + Lt) for every partition λ of 4 and 5.

Translation (version 2): the paper's claim is universal over partitions λ with |λ| ≥ 4, while
h_λ is specified by the paper only on Table 4. We therefore quantify over every assignment
λ ↦ h_λ = N λ / Q λ of a rational function (numerator `N λ`, nonzero denominator `Q λ` in
ℤ[L,t]) that agrees with Table 4 on its twelve rows, i.e. `N λ * D = T_λ * Q λ` with
D = (1 − Lt)(1 + Lt) and T_λ the tabulated numerator. "h_λ is genuinely a rational function"
is "h_λ is not a polynomial", i.e. `¬ (Q λ ∣ N λ)` (Q λ ≠ 0; ℤ[L,t] is a UFD, so for a reduced
or unreduced fraction this agrees with non-membership in ℤ[L,t]). Partitions are
weakly decreasing lists of positive naturals; |λ| is the list sum. ℤ[L,t] is
`MvPolynomial (Fin 2) ℤ` with L = X 0, t = X 1; the twelve numerators are copied from Table 4 in
its row order (4), (3,1), (2²), (2,1²), (1⁴), (5), (4,1), (3,2), (3,1²), (2²,1), (2,1³), (1⁵).
Claim: for every such assignment and every partition λ with |λ| ≥ 4, h_λ is not a polynomial.
Deviations from the paper: h_λ beyond Table 4 is left arbitrary (the paper gives no formula);
"polynomial" is read in ℤ[L][t] (coefficients in the Z-span of powers of L, as in Tables 2–4).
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

/-- The partitions indexing the rows of Table 4, in row order. -/
def rows4 : List (List ℕ) :=
  [[4], [3, 1], [2, 2], [2, 1, 1], [1, 1, 1, 1],
   [5], [4, 1], [3, 2], [3, 1, 1], [2, 2, 1], [2, 1, 1, 1], [1, 1, 1, 1, 1]]

/-- A partition: weakly decreasing list of positive naturals. -/
def IsPartition (l : List ℕ) : Prop := l.Pairwise (· ≥ ·) ∧ ∀ x ∈ l, 0 < x

/-- `h_λ` is genuinely a rational function for every partition `λ` with `|λ| ≥ 4`, for every
assignment of rational functions `h_λ = N λ / Q λ` agreeing with Table 4. -/
def claim : Prop :=
  ∀ (N Q : List ℕ → MvPolynomial (Fin 2) ℤ), (∀ l, Q l ≠ 0) →
    (∀ i : Fin 12, N (rows4.get ⟨i, by simp [rows4]⟩) * ((1 - L * t) * (1 + L * t)) =
        table4.get ⟨i, by simp [table4]⟩ * Q (rows4.get ⟨i, by simp [rows4]⟩)) →
    ∀ l : List ℕ, IsPartition l → 4 ≤ l.sum → ¬ (Q l ∣ N l)

end

end PaperAudit.C38
