import Mathlib

/-!
Claim C08 — Footnote 1 (degree inequality behind it), §2.1, paper line 160.

Verbatim: "If $r \geq n$, then the $wt\ r$ homogeneous part belongs to the Jacobian ideal, i.e.,
$A_{c_X,(r)} \subset Jac(S) \cap A_{c_X,(r)}$."

Translation: an element y^r f of A_{c_X} has deg f = c_X + r e = e(r+1) − (n+1) (l. 192 logic).
The footnote rests on this degree exceeding the socle degree (n+1)(e−2) of k[x]/Jac(G) (l. 270).
The claim is the arithmetic inequality, over ℤ (no truncated subtraction).
Deviations from the paper: `1 ≤ e` (e is a degree; e > 1 is assumed at l. 178), `1 ≤ n`
(X ⊂ P^n has dimension n − 1 ≥ 0). This is a PROOF_STEP supporting the footnote, not the
footnote's ideal-membership statement itself.
-/

namespace PaperAudit.C08

def claim : Prop :=
  ∀ (e n r : ℤ), 1 ≤ e → 1 ≤ n → n ≤ r → (n + 1) * (e - 2) < e * (r + 1) - (n + 1)

end PaperAudit.C08
