import Mathlib

/-!
Claim C09 — |A| ≥ deg(a) ≥ x, Analysis, paper line 76.

Verbatim: "Let A = N+({a, b, c}) (recall (1)). Then clearly |A| ≥ deg(a) ≥ x."

Translation: context (l. 74, l. 92): T = {a,b,c} is a triangle none of whose vertices has
low degree, i.e. deg > x. N⁺(U) = U ∪ N(U) (eq. (1), l. 46) is
`U ∪ U.biUnion G.neighborFinset`.
Deviations from the paper: the high-degree hypothesis (deg > x for a, b, c) is the paper's
context at this point (l. 74, l. 92), stated as binders.
-/

namespace PaperAudit.C09

def claim : Prop :=
  ∀ (V : Type) [Fintype V] [DecidableEq V] (G : SimpleGraph V) [DecidableRel G.Adj]
    (x : ℕ) (a b c : V),
    G.Adj a b → G.Adj a c → G.Adj b c →
    x < G.degree a → x < G.degree b → x < G.degree c →
    G.degree a ≤ (({a, b, c} : Finset V) ∪ ({a, b, c} : Finset V).biUnion (fun v => G.neighborFinset v)).card ∧
      x ≤ G.degree a

end PaperAudit.C09
