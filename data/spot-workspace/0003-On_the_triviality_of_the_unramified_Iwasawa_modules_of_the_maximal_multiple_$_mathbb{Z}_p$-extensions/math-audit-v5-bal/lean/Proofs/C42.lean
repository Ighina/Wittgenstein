import Mathlib

/-!
Claim C42 — Lemma 3.2.1 (computation), §3.2, paper lines 564–576.

Verbatim: "σ(γ) = γ x^a y^c, τ(γ) = γ x^b y^d. Since both σ² and τ² are the identity map, we have
γ = σ²(γ) = γ x^{a+c} y^{a+c} and γ = τ²(γ) = γ x^{b−d} y^{d−b}, which yield c = −a and d = b."
and the resulting D_p̄ = <γ x^{a+b} y^{b−a}> × <x^{−1}> (inertia generator στ(γ)).

Encoding: Gal(k~/k) = <γ, x, y> is a free Z_p-module written multiplicatively in the paper; here
it is `Fin 3 → ℤ_[p]` with basis order (γ, x, y), so `γ x^a y^b` is the vector `![1, a, b]` and
`x^{-1}` is `![0, -1, 0]`. A Z_p-linear endomorphism is given by its values on the basis.
σ(x) = y (definition), σ(y) = σ²(x) = x, τ(x) = y^{-1}, τ(y) = τ(σ(x)) = στ(x) = x^{-1}
(στ = J acts as −1, l. 564), σ(γ) = γ x^a y^c, τ(γ) = γ x^b y^d.
The claim: σ ∘ σ = id forces c = −a; τ ∘ τ = id forces d = b; and then σ(τ(γ)) = γ x^{a+b} y^{b−a}.
Deviations from the paper: none.
-/

namespace PaperAudit.C42

noncomputable def sigma {p : ℕ} [Fact p.Prime] (a c : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, a, c] + v 1 • ![0, 0, 1] + v 2 • ![0, 1, 0]

noncomputable def tau {p : ℕ} [Fact p.Prime] (b d : ℤ_[p]) (v : Fin 3 → ℤ_[p]) : Fin 3 → ℤ_[p] :=
  v 0 • ![1, b, d] + v 1 • ![0, 0, -1] + v 2 • ![0, -1, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c d : ℤ_[p]),
    ((∀ v, sigma a c (sigma a c v) = v) → c = -a) ∧
    ((∀ v, tau b d (tau b d v) = v) → d = b) ∧
    (c = -a → d = b → sigma a c (tau b d ![1, 0, 0]) = ![1, a + b, b - a])

end PaperAudit.C42

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C42.lean): DO NOT EDIT ====

namespace PaperAudit.C42

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C42

namespace PaperAudit.C42
theorem proved : claim := by
  intro p _ a b c d
  refine ⟨?_, ?_, ?_⟩
  · intro h
    have := congrFun (h ![1, 0, 0]) 2
    simp [sigma] at this
    linear_combination this
  · intro h
    have := congrFun (h ![1, 0, 0]) 2
    simp [tau] at this
    linear_combination this
  · intro hc hd
    subst hc hd
    funext i; fin_cases i <;> simp [sigma, tau] <;> ring
end PaperAudit.C42
