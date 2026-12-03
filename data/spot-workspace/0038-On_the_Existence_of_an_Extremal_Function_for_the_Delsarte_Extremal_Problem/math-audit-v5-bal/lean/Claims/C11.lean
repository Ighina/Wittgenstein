import Mathlib

/-!
Claim C11 — Theorem 3, proof, paper lines 100–104.

Verbatim: "considering a relatively compact symmetric identity neighbourhood V and observing
that the union \( K := \bigcup_{n=1}^{\infty} nV \) is an open σ-compact subgroup."

Translation: V ∈ 𝓝 0, −V = V, closure V compact. nV is the n-fold sumset V + ⋯ + V,
defined below as `sumPow V n` (sumPow V 1 = V). K = ⋃_{n ≥ 1} nV = ⋃ n, sumPow V (n+1).
"K is an open σ-compact subgroup" = there is an additive subgroup with carrier K, and K is
open and σ-compact.
Deviations from the paper: none.
-/

namespace PaperAudit.C11

/-- `sumPow V n` = V + ⋯ + V (n summands), with `sumPow V 0 = {0}`. -/
def sumPow {G : Type} [AddCommGroup G] (V : Set G) : ℕ → Set G
  | 0 => {0}
  | n + 1 => Set.image2 (· + ·) (sumPow V n) V

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [TopologicalSpace G] [IsTopologicalAddGroup G]
    [LocallyCompactSpace G] [T2Space G] (V : Set G),
    V ∈ nhds (0 : G) → (fun x => -x) '' V = V → IsCompact (closure V) →
      (∃ S : AddSubgroup G, (S : Set G) = ⋃ n : ℕ, sumPow V (n + 1)) ∧
      IsOpen (⋃ n : ℕ, sumPow V (n + 1)) ∧ IsSigmaCompact (⋃ n : ℕ, sumPow V (n + 1))

end PaperAudit.C11
