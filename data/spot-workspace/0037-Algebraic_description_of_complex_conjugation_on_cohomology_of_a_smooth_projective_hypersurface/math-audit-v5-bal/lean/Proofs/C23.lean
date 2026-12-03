import Mathlib

/-!
Claim C23 — §2.2, paper line 246.

Verbatim: "Note that the same formula would realize the \"complex conjugation\" of
\( y^{n-1-i} \tilde{f}_{j_i} \) to be \( y^i f_{j_i} \) as it should be; the asymmetry in
\( b_{i,j} \) cancels out the skew-symmetricity of \( Q \)."

Translation: n = 2m+2 (the setting of Theorem 2.3), i + j = n − 1 = 2m+1. The asymmetry of b
that cancels the skew-symmetry of Q is b_{j,i} = −b_{i,j}.
Deviations from the paper: the sentence is informal; its mathematical content is taken to be the
antisymmetry b_{j,i} = −b_{i,j} for i + j = n − 1, n even.
-/

namespace PaperAudit.C23

/-- The paper's sign `b_{i,j} = (-1)^{i(i+1)/2 + j(j+1)/2 + j^2}` (2.11). `i*(i+1)` is even, so
the natural-number division is exact. -/
def bsign (i j : ℕ) : ℤ := (-1) ^ (i * (i + 1) / 2 + j * (j + 1) / 2 + j ^ 2)

def claim : Prop :=
  ∀ (m i j : ℕ), i + j = 2 * m + 1 → bsign j i = - bsign i j

end PaperAudit.C23

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C23.lean): DO NOT EDIT ====

namespace PaperAudit.C23

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro m i j h
  unfold bsign
  have hp : (Even (i^2) ∧ Odd (j^2)) ∨ (Odd (i^2) ∧ Even (j^2)) := by
    rcases Nat.even_or_odd i with hi | hi
    · have hj : Odd j := by
        obtain ⟨a, ha⟩ := hi
        exact ⟨m - a, by omega⟩
      exact Or.inl ⟨(Nat.even_pow.mpr ⟨hi, by norm_num⟩), (Odd.pow hj)⟩
    · have hj : Even j := by
        obtain ⟨a, ha⟩ := hi
        exact ⟨m - a, by omega⟩
      exact Or.inr ⟨(Odd.pow hi), (Nat.even_pow.mpr ⟨hj, by norm_num⟩)⟩
  rw [pow_add, pow_add, pow_add, pow_add]
  rcases hp with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h1.neg_one_pow, h2.neg_one_pow]; ring
  · rw [h1.neg_one_pow, h2.neg_one_pow]; ring

end PaperAudit.C23
