import Mathlib

/-!
Claim C11 — distance bound for x ∈ E_vj, §2 (proof of Thm 2.1), paper lines 212–229.

Verbatim: "When i ≠ j, x ∈ E_vj, we have
|x − a_i|_v ≥ |a_i − a_j|_v − |x − a_j|_v ≥ δ_v (1 − 1/(2ϰ_v)) ≥ δ_v/(2ϰ_v)."
with ρ_v = min_j |A_j|_v, σ_v = max_j |A_j|_v, δ_v = min_{i<j} |a_i − a_j|_v,
E_vj = {x : |x − a_j|_v < δ_v/(2ϰ_v)}, ϰ_v = 1/2 + (q−1)σ_v/ρ_v (l. 212–223).

Translation: |·|_v is an arbitrary absolute value `abv : AbsoluteValue K ℝ` on a field K
(archimedean or not; only the triangle inequality is used). The minima/maxima are given by
their characterising properties (a bound that is attained). A_j as in l. 199.
Deviations from the paper: q ≥ 2 (implicit: δ_v is a minimum over pairs i < j, l. 213).
-/

namespace PaperAudit.C11

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (abv : AbsoluteValue K ℝ) (q : ℕ), 2 ≤ q →
    ∀ (a : Fin q → K), Function.Injective a →
    ∀ (δ ρ σ : ℝ),
      ((∀ i j, i ≠ j → δ ≤ abv (a i - a j)) ∧ ∃ i j, i ≠ j ∧ δ = abv (a i - a j)) →
      ((∀ j, ρ ≤ abv (A a j)) ∧ ∃ j, ρ = abv (A a j)) →
      ((∀ j, abv (A a j) ≤ σ) ∧ ∃ j, σ = abv (A a j)) →
      ∀ (i j : Fin q), i ≠ j → ∀ x : K,
        abv (x - a j) < δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) →
        abv (a i - a j) - abv (x - a j) ≤ abv (x - a i) ∧
        δ * (1 - 1 / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ))) ≤ abv (a i - a j) - abv (x - a j) ∧
        δ / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)) ≤
          δ * (1 - 1 / (2 * (1 / 2 + ((q : ℝ) - 1) * σ / ρ)))

end PaperAudit.C11
