import Mathlib

/-!
Claim C15 — Theorem 1.1, paper line 11.

Verbatim: "Every Polish group with more than two elements admits a non-trivial topological
automorphism."

Translation: Polish group = group with a Polish topology making it a topological group (l. 1);
topological automorphism = `G ≃ₜ* G`; non-trivial = `≠ refl`; more than two elements = `2 < #G`.
Deviations from the paper: `G : Type`.
-/

namespace PaperAudit.C15

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    2 < Cardinal.mk G → ∃ φ : G ≃ₜ* G, φ ≠ ContinuousMulEquiv.refl G

end PaperAudit.C15

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C15.lean): DO NOT EDIT ====

namespace PaperAudit.C15

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

end PaperAudit.C15
