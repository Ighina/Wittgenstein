import Mathlib

/-!
Claim C03 — §2 remark, paper lines 40–41.

Verbatim: "If additionally G admits a Polish group topology, either G is countable, and so κ ≤ ω,
or G has continuum cardinality, in which case κ = 𝔠."

Translation: the cardinality dichotomy for a Polish group: `Countable G ∨ #G = 𝔠`.
(The consequences κ ≤ ω / κ = 𝔠 follow from #(⊕_κ Z₂) = κ for infinite κ and are not encoded.)
Deviations from the paper: `G : Type`; Booleanness is not needed for the dichotomy and is dropped
(this makes the claim more general, not weaker).
-/

namespace PaperAudit.C03

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G],
    Countable G ∨ Cardinal.mk G = Cardinal.continuum

end PaperAudit.C03
