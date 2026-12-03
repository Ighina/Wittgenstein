import Mathlib

/-!
Claim C09 — partial-fraction identity, §2, paper lines 190–200.

Verbatim: "Q(X) = 1/((X−a_1)⋯(X−a_q)) = ∑_{j=1}^q A_j/(X−a_j), where
A_j = 1/((a_j−a_1)⋯(a_j−a_{j−1})·(a_j−a_{j+1})⋯(a_j−a_q))."

Translation: indices `Fin q`; A_j = 1 / ∏_{i ≠ j} (a_j − a_i); the identity at every point X of
an arbitrary field distinct from all a_i (the paper's a_j lie in a number field κ).
Version 2 (after statement audit): q ≥ 1 added — at q = 0 both sides are junk (empty product
vs empty sum); the paper's Q has at least one factor, and Theorem 2.1 uses q ≥ 2 (l. 213).
Deviations from the paper: 1 ≤ q (implicit); X ≠ a_i for all i (implicit: Q has poles there; Lean's x/0 = 0
would otherwise change the meaning). Distinctness of the a_j is stated at l. 204.
-/

namespace PaperAudit.C09

/-- A_j, paper l. 199. -/
def A {K : Type} [Field K] {q : ℕ} (a : Fin q → K) (j : Fin q) : K :=
  1 / ∏ i ∈ Finset.univ.erase j, (a j - a i)

def claim : Prop :=
  ∀ (K : Type) [Field K] (q : ℕ), 1 ≤ q → ∀ (a : Fin q → K), Function.Injective a →
    ∀ X : K, (∀ i, X ≠ a i) →
      1 / ∏ i, (X - a i) = ∑ j, A a j / (X - a j)

end PaperAudit.C09

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C09.lean): DO NOT EDIT ====

namespace PaperAudit.C09

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...

theorem proved : claim := by
  intro K _ q hq a ha X hX
  have hne : (Finset.univ : Finset (Fin q)).Nonempty := ⟨⟨0, hq⟩, Finset.mem_univ _⟩
  have h1 := Lagrange.sum_basis (s := Finset.univ) (v := a) (ha.injOn) hne
  have h2 := congrArg (Polynomial.eval X) h1
  simp only [Polynomial.eval_finsetSum, Lagrange.basis, Lagrange.basisDivisor,
    Polynomial.eval_prod, Polynomial.eval_mul, Polynomial.eval_C, Polynomial.eval_sub,
    Polynomial.eval_X, Polynomial.eval_one] at h2
  have hP : ∏ i, (X - a i) ≠ 0 := Finset.prod_ne_zero_iff.mpr (fun i _ => sub_ne_zero.mpr (hX i))
  rw [div_eq_iff hP, eq_comm]
  rw [Finset.sum_mul]
  rw [← h2]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [← Finset.mul_prod_erase Finset.univ (fun i => X - a i) (Finset.mem_univ j)]
  unfold A
  have hj : X - a j ≠ 0 := sub_ne_zero.mpr (hX j)
  rw [Finset.prod_mul_distrib, Finset.prod_inv_distrib]
  field_simp

end PaperAudit.C09
