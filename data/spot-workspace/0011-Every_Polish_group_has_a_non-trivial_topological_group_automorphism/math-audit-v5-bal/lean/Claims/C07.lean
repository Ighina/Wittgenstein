import Mathlib

/-!
Claim C07 — §2 remark, paper lines 44–46.

Verbatim: "When κ = ω, the automorphism group Aut(G) carries a non-discrete Polish group topology
under the pointwise-convergence topology, and thus its cardinality is 𝔠."

Translation: only the cardinality conclusion is formalised: for a countably infinite Boolean group
G (G ≅ ⊕_ω Z₂), `#(G ≃+ G) = 𝔠`.
Deviations from the paper: `G : Type`; the Polish-topology part of the sentence is not encoded
(formalizable PARTIALLY).
-/

namespace PaperAudit.C07

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] [Module (ZMod 2) G] [Countable G] [Infinite G],
    Cardinal.mk (G ≃+ G) = Cardinal.continuum

end PaperAudit.C07
