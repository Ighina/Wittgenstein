import Mathlib

/-!
Claim C25 — balancing for TRIANGLE-DETECTION-2, paper line 154.

Verbatim: "Phase I takes O(mx) time (see above) and Phase II takes O(mn/x) time as explained
earlier. With the setting x ∼ n^{1/2}, the run-time is O(m√n) for each phase"

Translation: for reals m, n with n > 0 and x = √n: m·x + m·n/x = 2·m·√n.
Deviations from the paper: x taken exactly √n ("∼").
-/

namespace PaperAudit.C25

def claim : Prop :=
  ∀ m n : ℝ, 0 < n → m * Real.sqrt n + m * n / Real.sqrt n = 2 * m * Real.sqrt n

end PaperAudit.C25

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C25.lean): DO NOT EDIT ====

namespace PaperAudit.C25

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro m n hn
  have h : Real.sqrt n * Real.sqrt n = n := Real.mul_self_sqrt hn.le
  have hs : 0 < Real.sqrt n := Real.sqrt_pos.2 hn
  have : m * n / Real.sqrt n = m * Real.sqrt n := by
    rw [div_eq_iff hs.ne']
    linear_combination (-m) * h
  rw [this]; ring

end PaperAudit.C25
