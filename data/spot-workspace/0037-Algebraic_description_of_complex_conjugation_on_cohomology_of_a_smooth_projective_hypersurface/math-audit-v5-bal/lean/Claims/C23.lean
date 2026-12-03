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
