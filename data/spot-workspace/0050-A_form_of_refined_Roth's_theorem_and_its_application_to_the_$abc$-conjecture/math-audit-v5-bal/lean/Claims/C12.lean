import Mathlib

/-!
Claim C12 — factored form of Q(x), §2 (proof of Thm 2.1), paper lines 231–235.

Verbatim: "Q(x) = A_j/(x − a_j) {1 + ∑_{i≠j} (A_i/A_j) · (x − a_j)/(x − a_i)},"

Translation: Q is taken in its partial-fraction form Q(x) = ∑_i A_i/(x − a_i) (the second
expression of l. 193; its equality with 1/∏(x − a_i) is claim C09). Arbitrary field, `Fin q`.
Deviations from the paper: x ≠ a_i for all i (implicit: poles of Q).
-/

namespace PaperAudit.C12

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (q : ℕ) (a : Fin q → K), Function.Injective a →
    ∀ x : K, (∀ i, x ≠ a i) → ∀ j : Fin q,
      ∑ i, A a i / (x - a i) =
        A a j / (x - a j) *
          (1 + ∑ i ∈ Finset.univ.erase j, (A a i / A a j) * ((x - a j) / (x - a i)))

end PaperAudit.C12
