import Mathlib

/-!
Claim C16 — §2.2, paper lines 189–193.

Verbatim: "Then by (2.5) we can choose \(g\) elements of the form \(y^i f_{j_i}(x) \in A_c^X\) ...
Note that one has to have \deg f_{j_i} = c_X + i e = e - (n+1) + i e = e(i+1) - (n+1)"

Translation: over ℤ, d = deg f. Membership y^i f ∈ A_{c_X} means ch(y^i f) = −i e + d = c_X
(ch y = −e, ch x_k = 1, l. 76), with c_X = e − (n+1) (l. 84). Claim: then d = c_X + i e,
written out as d = e − (n+1) + i e, and e − (n+1) + i e = e(i+1) − (n+1).
Version 2: revised after the statement audit (v1 omitted the charge premise).
Deviations from the paper: none.
-/

namespace PaperAudit.C16

def claim : Prop :=
  ∀ (e n i d : ℤ), d - i * e = e - (n + 1) →
    d = e - (n + 1) + i * e ∧ e - (n + 1) + i * e = e * (i + 1) - (n + 1)

end PaperAudit.C16

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C16.lean): DO NOT EDIT ====

namespace PaperAudit.C16

theorem proved : claim := by
  intro e n i d h
  constructor <;> linarith [h]

end PaperAudit.C16
