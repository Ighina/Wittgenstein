import Mathlib

/-!
Claim C21 — case "|x − a_i|_v > δ_v/2 for all i", §2 (proof of (17)), paper lines 375–379.

Verbatim: "If |x − a_i|_v > δ_v/2 for all i, then
∏_{j=1}^q |x′/(x − a_j)|_{v+} ≤ (2/δ_v)_+^q ≤ (2/δ_v)_+^q |x′/((x − a_1)⋯(x − a_q))|_{v+},"

Translation: the first inequality of the display. r_+ = max{1, r} (l. 332). x′ is an arbitrary
nonzero element of the field: the paper constrains x′ (l. 264, 409) only to lie in K^*, so the
step must hold for every such x′. |·|_v an arbitrary absolute value on a field;
δ_v = min_{i<j}|a_i − a_j|_v by its characterising property.
Deviations from the paper: q ≥ 2 (implicit, δ_v is a min over pairs).
-/

namespace PaperAudit.C21

def claim : Prop :=
  ∀ (K : Type) [Field K] (abv : AbsoluteValue K ℝ) (q : ℕ), 2 ≤ q →
    ∀ (a : Fin q → K), Function.Injective a →
    ∀ δ : ℝ,
      ((∀ i j, i ≠ j → δ ≤ abv (a i - a j)) ∧ ∃ i j, i ≠ j ∧ δ = abv (a i - a j)) →
      ∀ (x x' : K), x' ≠ 0 → (∀ i, δ / 2 < abv (x - a i)) →
        ∏ j, max 1 (abv (x' / (x - a j))) ≤ (max 1 (2 / δ)) ^ q

end PaperAudit.C21

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C21.lean): DO NOT EDIT ====

namespace PaperAudit.C21

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem refuted : ¬ claim := by
  intro h
  have := h ℝ AbsoluteValue.abs 2 le_rfl ![0, 1] (by
      intro i j hij
      fin_cases i <;> fin_cases j <;> simp_all) 1
    ⟨by
      intro i j hij
      fin_cases i <;> fin_cases j <;> simp_all,
     ⟨0, 1, by decide, by simp⟩⟩ 10 1000 (by norm_num) (by
      intro i; fin_cases i <;> simp <;> norm_num [abs_of_pos])
  simp [Fin.prod_univ_two] at this
  norm_num [abs_of_pos] at this

end PaperAudit.C21
