import Mathlib

/-!
Claim C04 — §2 remark, paper line 41.

Verbatim: "In the former case, G is discrete" (the former case: G countable with a Polish group
topology).

Translation: a countable Polish group carries the discrete topology.
Deviations from the paper: `G : Type`; Booleanness (context) is dropped, which generalises.
-/

namespace PaperAudit.C04

def claim : Prop :=
  ∀ (G : Type) [Group G] [TopologicalSpace G] [IsTopologicalGroup G] [PolishSpace G]
    [Countable G], DiscreteTopology G

end PaperAudit.C04
