import Mathlib

/-!
Claim C04 — l. 106.

Verbatim: "If k, l ∈ ℕ, then c ∈ ℤ if and only if l ∣ k(k-1)."

Translation: c is the number defined by l. 103, i.e. the unique rational with ∏ (l a_j + k) = l c + k; 'c ∈ ℤ' is rendered as existence of an integer solution. Statement for every number of variables n ≥ 1 and every integer tuple a. Deviations: n ≥ 1.
-/

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (l k : ℕ), 0 < l → 0 < k → ∀ a : Fin n → ℤ,
    ((∃ c : ℤ, ∏ j : Fin n, ((l : ℤ) * a j + k) = (l : ℤ) * c + k) ↔
      (l : ℤ) ∣ (k : ℤ) * ((k : ℤ) - 1))

end PaperAudit.C04

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C04.lean): DO NOT EDIT ====

namespace PaperAudit.C04

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have := h 1 le_rfl 3 2 (by norm_num) (by norm_num) (fun _ => 0)
  have h1 := this.1 ⟨0, by simp⟩
  revert h1
  decide

end PaperAudit.C04
