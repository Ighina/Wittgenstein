import Mathlib

/-!
Claim C50 — Lemma 4.1.4 (orbit computation), §4.1, paper lines 660–663, proof 667–678.

Verbatim: "D̃₁ = ⟨γx^{a-b-c}y^{a+b-c}z^{a+b+c}⟩ × ⟨x^{-1}⟩, D₂ = ⟨γx^{-b-c}y^{a-c}z^{a+b}⟩ × ⟨y^{-1}⟩,
D̃₂ = ⟨γx^a y^b z^c⟩ × ⟨y⟩, D₃ = ⟨γx^{a-c}y^{a+b}z^{b+c}⟩ × ⟨z⟩, D̃₃ = ⟨γx^{-b}y^{-c}z^a⟩ × ⟨z^{-1}⟩"

Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`.
σ|_k acts with σ(x) = y, σ(y) = z (definitions, l. 667), σ(z) = σ³(x) = x^{-1} (σ³ is complex
conjugation, acting as −1, l. 667) and σ(γ) = γ x^a y^b z^c (l. 678). By l. 669–670 the inertia
generators are σ(γ) [D̃₂], σ²(γ) [D₃], σ³(γ) [D̃₁], σ⁴(γ) [D₂], σ⁵(γ) [D̃₃].
The claim: σ^k(γ) for k = 2,…,5 are the displayed vectors.
Deviations from the paper: none.
-/

namespace PaperAudit.C50

noncomputable def sigma {p : ℕ} [Fact p.Prime] (a b c : ℤ_[p]) (v : Fin 4 → ℤ_[p]) : Fin 4 → ℤ_[p] :=
  v 0 • ![1, a, b, c] + v 1 • ![0, 0, 1, 0] + v 2 • ![0, 0, 0, 1] + v 3 • ![0, -1, 0, 0]

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    let s := sigma a b c
    let γ : Fin 4 → ℤ_[p] := ![1, 0, 0, 0]
    s (s γ) = ![1, a - c, a + b, b + c] ∧
    s (s (s γ)) = ![1, a - b - c, a + b - c, a + b + c] ∧
    s (s (s (s γ))) = ![1, -b - c, a - c, a + b] ∧
    s (s (s (s (s γ)))) = ![1, -b, -c, a]

end PaperAudit.C50

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C50.lean): DO NOT EDIT ====

namespace PaperAudit.C50

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C50

namespace PaperAudit.C50
theorem proved : claim := by
  intro p _ a b c
  intro s γ
  refine ⟨?_, ?_, ?_, ?_⟩ <;> (funext i; fin_cases i <;> simp [s, γ, sigma] <;> ring)
end PaperAudit.C50
