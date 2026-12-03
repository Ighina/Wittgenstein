import Mathlib

/-!
Claim C13 — lower bound for |Q(x)|_v on E_vj, §2 (proof of Thm 2.1), paper lines 237–241.

Verbatim: "we deduce that |Q(x)|_v > |A_j|_v/|x − a_j|_v {1 − (q−1) (δ_v/(2q))/(δ_v(1 − 1/(2q)))}
≥ ρ_v/(2|x − a_j|_v)"

Translation (version 2, after statement audit): both links of the displayed chain, with the
paper's middle expression B = |A_j|/|x − a_j| · (1 − (q−1)(δ_v/(2q))/(δ_v(1 − 1/(2q)))):
|Q(x)|_v > B and B ≥ ρ_v/(2|x − a_j|_v), for x ∈ E_vj. Q(x) = ∑_i A_i/(x − a_i) (l. 193). |·|_v an arbitrary
absolute value on a field; ρ_v, σ_v, δ_v, ϰ_v, E_vj as in l. 212–223, minima/maxima given by
their characterising properties. Deviations from the paper: q ≥ 2 (implicit, δ_v is a min over pairs); x ≠ a_j (implicit:
the bound divides by |x − a_j|_v).
-/

namespace PaperAudit.C13

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

/-- Q(x) in partial-fraction form, l. 193. -/
def Q {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (x : K) : K :=
  ∑ i, A a i / (x - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (abv : AbsoluteValue K ℝ) (q : ℕ), 2 ≤ q →
    ∀ (a : Fin q → K), Function.Injective a →
    ∀ (δ ρ σ : ℝ),
      ((∀ i j, i ≠ j → δ ≤ abv (a i - a j)) ∧ ∃ i j, i ≠ j ∧ δ = abv (a i - a j)) →
      ((∀ j, ρ ≤ abv (A a j)) ∧ ∃ j, ρ = abv (A a j)) →
      ((∀ j, abv (A a j) ≤ σ) ∧ ∃ j, σ = abv (A a j)) →
      ∀ (j : Fin q) (x : K), x ≠ a j →
        abv (x - a j) < δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) →
        abv (A a j) / abv (x - a j) *
            (1 - ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q)))) < abv (Q a x) ∧
        ρ / (2 * abv (x - a j)) ≤
          abv (A a j) / abv (x - a j) *
            (1 - ((q : ℝ) - 1) * (δ / (2 * q)) / (δ * (1 - 1 / (2 * q))))

end PaperAudit.C13
