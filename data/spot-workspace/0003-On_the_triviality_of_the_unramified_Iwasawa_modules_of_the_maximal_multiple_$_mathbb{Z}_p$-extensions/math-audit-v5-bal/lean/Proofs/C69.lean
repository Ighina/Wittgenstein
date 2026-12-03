import Mathlib

/-!
Claim C69 — Lemma 4.2.3 (i), identities, §4.2.1, paper lines 926–937.

Verbatim: "x^{-b-c}y^{a-c}z^{a+b} = (xy)^{a-c}(xz^{-1})^{-a-b}", "x^{a-c}y^{a+b}z^{b+c} =
(xy)^{a+b}(xz^{-1})^{-b-c}", "(x^{a-c}y^{a+b}z^{b+c})^{a+b} = (xy)^{(a^2+bc)+(b^2-ac)+(c^2+ab)}
(x^{-b-c}y^{a-c}z^{a+b})^{b+c}"

Translation: X(k_cyc) = <x, y, z> ≅ Z_p^3 written additively as `Fin 3 → ℤ_[p]` with basis order
(x, y, z); xy = ![1,1,0], xz^{-1} = ![1,0,-1].
Deviations from the paper: none.
-/

namespace PaperAudit.C69

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (![-b - c, a - c, a + b] : Fin 3 → ℤ_[p]) =
        (a - c) • ![1, 1, 0] + (-a - b) • ![1, 0, -1] ∧
    (![a - c, a + b, b + c] : Fin 3 → ℤ_[p]) =
        (a + b) • ![1, 1, 0] + (-b - c) • ![1, 0, -1] ∧
    (a + b) • (![a - c, a + b, b + c] : Fin 3 → ℤ_[p]) =
        ((a ^ 2 + b * c) + (b ^ 2 - a * c) + (c ^ 2 + a * b)) • ![1, 1, 0] +
          (b + c) • ![-b - c, a - c, a + b]

end PaperAudit.C69

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C69.lean): DO NOT EDIT ====

namespace PaperAudit.C69

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C69

namespace PaperAudit.C69
theorem proved : claim := by
  intro p _ a b c
  refine ⟨?_, ?_, ?_⟩ <;> (funext i; fin_cases i <;> simp <;> ring)
end PaperAudit.C69
