import Mathlib

/-!
Claim C62 — Proposition 4.8.3, proof step, §4.8, paper lines 606–610.

Verbatim: "Define β := β′ + kη for k ≫ 0. Then q(β) = q(β′) + 2kq(β′, η), which is positive for
sufficiently big k."

Translation: q a symmetric real bilinear form (BBF form on H²(X,ℝ)), q(η) = 0 (η pulled back
from B). Claim, as written: for every k, q(β′+kη) = q(β′) + 2k q(β′,η), and q(β′+kη) > 0 for all
sufficiently large k.
Deviations from the paper: q(η) = 0 is made explicit (standard, l. 461). The hypothesis
q(β′, η) > 0 is added: the paper states it nowhere, but "positive for sufficiently big k" needs it.
It holds because q(β′, η) = q(β″, η), β″ is Kähler on X_t, and η is nef, isotropic and non-zero.
-/

namespace PaperAudit.C62

def claim : Prop :=
  ∀ (V : Type) [AddCommGroup V] [Module ℝ V] (q : LinearMap.BilinForm ℝ V), q.IsSymm →
    ∀ (β' η : V), q η η = 0 → 0 < q β' η →
      (∀ k : ℝ, q (β' + k • η) (β' + k • η) = q β' β' + 2 * k * q β' η) ∧
      (∃ k₀ : ℝ, ∀ k : ℝ, k₀ ≤ k → 0 < q (β' + k • η) (β' + k • η))

end PaperAudit.C62
