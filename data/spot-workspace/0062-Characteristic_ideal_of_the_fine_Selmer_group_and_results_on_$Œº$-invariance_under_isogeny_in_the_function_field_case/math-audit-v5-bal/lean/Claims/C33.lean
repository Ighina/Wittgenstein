import Mathlib

/-!
Claim C33 — proof of Theorem 5.1, paper lines 586–588.

Verbatim: "As S(E_i/K_∞)^∨ is torsion Λ-module for i = 1, 2, we get by Proposition 2.18 that
μ(ker(f_1)^∨ ) - μ(coker(f_1)^∨ ) = μ (S(E_1/K_∞)^∨ ) - μ (S(E_2/K_∞)^∨ )"

Translation: f_1 : S(E_1/K_∞) → S(E_2/K_∞) gives 0 → ker → S_1 → im → 0 and
0 → im → S_2 → coker → 0; dualising and using additivity of μ on torsion modules
(Prop 2.18, equality case) gives μ(S_1^∨) = μ(ker^∨) + μ(im^∨) and
μ(S_2^∨) = μ(im^∨) + μ(coker^∨).
Deviations from the paper: additivity of μ on the two short exact sequences enters as
hypotheses.
-/

namespace PaperAudit.C33

def claim : Prop :=
  ∀ (μS1 μS2 μker μcoker μim : ℤ),
    μS1 = μker + μim → μS2 = μim + μcoker →
    μker - μcoker = μS1 - μS2

end PaperAudit.C33
