import Mathlib

/-!
Claim C35 — Lemma 3.1.8 (action of J), §3.1, paper line 431.

Verbatim: "J(γ x^a) = γ x^a · x^{-a-b} y^{a+b} ∈ ⟨γ x^a, x y^{-1}⟩."

Encoding: Gal(k~/k) = <γ, x, y> is a free Z_p-module written multiplicatively in the paper; here
it is `Fin 3 → ℤ_[p]` with basis order (γ, x, y), so `γ x^a y^b` is the vector `![1, a, b]` and
`x^{-1}` is `![0, -1, 0]`. A Z_p-linear endomorphism is given by its values on the basis.
J = (σ|_k)² is the Z_p-linear map with J(x) = x^{-1}, J(y) = y^{-1}, J(γ) = σ²(γ) = γ x^{a−b} y^{a+b}
(Lemma 3.1.3); here J is defined directly as σ ∘ σ with σ as in C27. The claim: the displayed equality
holds, and J(γ x^a) lies in the Z_p-span of γ x^a and x y^{-1}.
Deviations from the paper: none.
-/

namespace PaperAudit.C35

noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, b] + v 1 • ![0, 0, 1] + v 2 • ![0, -1, 0]

/-- Complex conjugation J = σ². -/
noncomputable def J {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  sigma a b (sigma a b v)

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b : ℤ_[p]),
    J a b ![1, a, 0] = ![1, a, 0] + ![0, -a - b, a + b] ∧
    J a b ![1, a, 0] ∈ Submodule.span ℤ_[p] ({![1, a, 0], ![0, 1, -1]} : Set (Fin 3 → ℤ_[p]))

end PaperAudit.C35

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C35.lean): DO NOT EDIT ====

namespace PaperAudit.C35

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C35

namespace PaperAudit.C35
theorem proved : claim := by
  intro p _ a b
  have h : J a b ![1, a, 0] = ![1, a, 0] + ![0, -a - b, a + b] := by
    unfold J; funext i; fin_cases i <;> simp [sigma] <;> ring
  refine ⟨h, ?_⟩
  have h2 : J a b ![1, a, 0] = (1 : ℤ_[p]) • ![1, a, 0] + (-(a + b)) • ![0, 1, -1] := by
    rw [h]; funext i; fin_cases i <;> simp <;> ring
  rw [h2]
  exact add_mem (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
    (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
end PaperAudit.C35
