import Mathlib

/-!
Claim C27 — Lemma 3.1.3 (orbit computation), §3.1, paper lines 292–293, proof 299–317.

Verbatim: "D_q = <γ x^a y^b> × <y>, D_p̄ = <γ x^{a−b} y^{a+b}> × <x^{−1}>, D_q̄ = <γ x^{−b} y^a> × <y^{−1}>"

Encoding: Gal(k~/k) = <γ, x, y> is a free Z_p-module written multiplicatively in the paper; here
it is `Fin 3 → ℤ_[p]` with basis order (γ, x, y), so `γ x^a y^b` is the vector `![1, a, b]` and
`x^{-1}` is `![0, -1, 0]`. A Z_p-linear endomorphism is given by its values on the basis.
σ|_k acts Z_p-linearly with σ(x) = y (definition of y, l. 299), σ(y) = σ²(x) = x^{-1} (σ² is complex
conjugation acting as −1 on X(k_cyc), l. 299), and σ(γ) = γ x^a y^b (l. 317). The inertia generators
of D_p̄ and D_q̄ are σ²(γ) and σ³(γ) (eq. (3.1)). The claim: σ²(γ) = γ x^{a−b} y^{a+b} and
σ³(γ) = γ x^{−b} y^a.
Deviations from the paper: none (only the algebraic content of the displayed formulas).
-/

namespace PaperAudit.C27

/-- σ|_k on Gal(k~/k) = Z_p^3 (basis γ, x, y). -/
noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, b] + v 1 • ![0, 0, 1] + v 2 • ![0, -1, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b : ℤ_[p]),
    sigma a b (sigma a b ![1, 0, 0]) = ![1, a - b, a + b] ∧
    sigma a b (sigma a b (sigma a b ![1, 0, 0])) = ![1, -b, a]

end PaperAudit.C27

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C27

namespace PaperAudit.C27
theorem proved : claim := by
  intro p _ a b
  constructor <;> (funext i; fin_cases i <;> simp [sigma] <;> ring)
end PaperAudit.C27
