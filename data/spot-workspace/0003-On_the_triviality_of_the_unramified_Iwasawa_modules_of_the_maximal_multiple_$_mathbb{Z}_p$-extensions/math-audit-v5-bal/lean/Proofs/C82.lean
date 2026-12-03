import Mathlib

/-!
Claim C82 — Lemma 4.3.3 (i), J identity, §4.3, paper line 1130.

Verbatim: "J(γ) = γ x^{a-b-c} y^{a+b-c} z^{a+b+c} = γ · x^{a-b-c} · (y z^{-1})^{a+b-c} · z^{2(a+b)}
∈ ⟨γ, x, y z^{-1}, z^{a+b}⟩."

Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`.
Deviations from the paper: none.
-/

namespace PaperAudit.C82

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime] (a b c : ℤ_[p]),
    (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) =
        ![1, 0, 0, 0] + (a - b - c) • ![0, 1, 0, 0] + (a + b - c) • ![0, 0, 1, -1] +
          (2 * (a + b)) • ![0, 0, 0, 1] ∧
    (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) ∈
      Submodule.span ℤ_[p]
        ({![1, 0, 0, 0], ![0, 1, 0, 0], ![0, 0, 1, -1], ![0, 0, 0, a + b]} : Set (Fin 4 → ℤ_[p]))

end PaperAudit.C82

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C82.lean): DO NOT EDIT ====

namespace PaperAudit.C82

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C82

namespace PaperAudit.C82
theorem proved : claim := by
  intro p _ a b c
  have h : (![1, a - b - c, a + b - c, a + b + c] : Fin 4 → ℤ_[p]) =
        ![1, 0, 0, 0] + (a - b - c) • ![0, 1, 0, 0] + (a + b - c) • ![0, 0, 1, -1] +
          (2 * (a + b)) • ![0, 0, 0, 1] := by
    funext i; fin_cases i <;> simp <;> ring
  refine ⟨h, ?_⟩
  have h2 : (2 * (a + b)) • (![0, 0, 0, 1] : Fin 4 → ℤ_[p]) = (2 : ℤ_[p]) • ![0, 0, 0, a + b] := by
    funext i; fin_cases i <;> simp <;> ring
  rw [h, h2]
  refine add_mem (add_mem (add_mem (Submodule.subset_span (by simp))
    (Submodule.smul_mem _ _ (Submodule.subset_span (by simp))))
    (Submodule.smul_mem _ _ (Submodule.subset_span (by simp))))
    (Submodule.smul_mem _ _ (Submodule.subset_span (by simp)))
end PaperAudit.C82
