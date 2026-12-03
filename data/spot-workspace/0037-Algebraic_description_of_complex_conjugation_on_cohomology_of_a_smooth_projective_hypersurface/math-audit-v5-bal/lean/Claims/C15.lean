import Mathlib

/-!
Claim C15 — §2.2, paper line 189.

Verbatim: "given \(I = I_0 \sqcup \cdots \sqcup I_{2m+1}\), Hodge symmetry implies that the
cardinality of \(I_0 \sqcup \cdots \sqcup I_m\) is \(g\)."

Translation: `h q = |I_q|` for q = 0..2m+1 (0-based `Finset.range (2m+2)`); Hodge symmetry
h^{p,q} = h^{q,p} with p + q = 2m+1 reads `h q = h (2m+1−q)` for q ≤ 2m+1 (no truncation issue
there); |I| = μ = 2g (l. 168, 180). Claim: ∑_{q ≤ m} h q = g.
Deviations from the paper: none.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (m g : ℕ) (h : ℕ → ℕ),
    (∀ q, q ≤ 2 * m + 1 → h q = h (2 * m + 1 - q)) →
    ∑ q ∈ Finset.range (2 * m + 2), h q = 2 * g →
    ∑ q ∈ Finset.range (m + 1), h q = g

end PaperAudit.C15
