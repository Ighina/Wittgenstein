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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro m g h hs hsum
  have e : 2 * m + 2 = (m + 1) + (m + 1) := by ring
  rw [e, Finset.sum_range_add] at hsum
  have h2 : ∑ x ∈ Finset.range (m + 1), h (m + 1 + x) = ∑ x ∈ Finset.range (m + 1), h x := by
    rw [← Finset.sum_range_reflect h (m + 1)]
    apply Finset.sum_congr rfl
    intro x hx
    have hx' := Finset.mem_range.mp hx
    rw [hs (m + 1 + x) (by omega)]
    congr 1
    omega
  omega

end PaperAudit.C15
