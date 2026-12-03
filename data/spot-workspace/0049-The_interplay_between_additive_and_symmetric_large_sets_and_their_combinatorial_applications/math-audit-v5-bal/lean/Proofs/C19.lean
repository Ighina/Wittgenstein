import Mathlib

/-!
Claim C19 — l. 171.

Verbatim: "A = n ⊙t B = {t(t + 1) − tn + nx − tx : x ∈ B} = {t(t + 1) − tn + (n − t)x : x ∈ B}"

Translation: Pointwise identity behind the set identity. Deviations: none.
-/

namespace PaperAudit.C19

/-- `a ⊙_{l,k} b = l a b + k(a+b) + (k²−k)/l` (Def. 2.6, l. 128). Integer division is exact
under the standing hypothesis `l ∣ k(k−1)`. -/
def odot (l k a b : ℤ) : ℤ := l * a * b + k * (a + b) + (k ^ 2 - k) / l

/-- `a ⊙_t b = a ⊙_{1,−t} b` (l. 137). -/
def odotT (t a b : ℤ) : ℤ := odot 1 (-t) a b

def claim : Prop :=
  ∀ t n x : ℤ, odotT t n x = t * (t + 1) - t * n + (n - t) * x

end PaperAudit.C19

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C19.lean): DO NOT EDIT ====

namespace PaperAudit.C19

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro t n x
  unfold odotT odot
  simp only [Int.ediv_one]
  ring

end PaperAudit.C19
