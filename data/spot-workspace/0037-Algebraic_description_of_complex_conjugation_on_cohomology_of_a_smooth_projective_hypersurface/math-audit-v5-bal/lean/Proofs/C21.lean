import Mathlib

/-!
Claim C21 — Theorem 2.3, §2.2, paper line 250.

Verbatim: "Let us choose any polynomial \( y^{n-1-i} g_{j_i}(x) \in A_{cX} \) such that
\( f_{j_i}(x) \cdot g_{j_i}(x) \) does not belong to the Jacobian ideal ... a homogeneous
polynomial \( \tilde{f}_{j_i}(x) \) ... of degree \( e(n-i)-(n+1) \)"

Translation: over ℤ. Membership y^{n−1−i} g ∈ A_{c_X} means ch = deg g − (n−1−i)e = c_X =
e − (n+1) (l. 76, 84). Claim: then deg g = e(n−i) − (n+1) (the degree given for f̃, a scalar
multiple of g), and deg f + deg g = (n+1)(e−2) when deg f = e(i+1) − (n+1) (l. 192), so f·g has
the degree on which r_h of (2.9) is defined (l. 270).
Deviations from the paper: none.
-/

namespace PaperAudit.C21

def claim : Prop :=
  ∀ (e n i d : ℤ), d - (n - 1 - i) * e = e - (n + 1) →
    d = e * (n - i) - (n + 1) ∧ (e * (i + 1) - (n + 1)) + d = (n + 1) * (e - 2)

end PaperAudit.C21

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C21.lean): DO NOT EDIT ====

namespace PaperAudit.C21

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro e n i d h
  constructor <;> nlinarith [h]

end PaperAudit.C21
