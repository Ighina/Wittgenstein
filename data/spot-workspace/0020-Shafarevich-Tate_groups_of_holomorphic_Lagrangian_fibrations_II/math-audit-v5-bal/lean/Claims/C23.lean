import Mathlib

/-!
Claim C23 — Theorem 2.2.7, proof step, §2.2.5, paper lines 282–286.

Verbatim: "The image of T_ℚ(X) under the Hodge projection coincides with the image of H²(X,ℚ).
Indeed, the kernel of p: H²(X,ℚ) → H^{0,2}(X) is NS_ℚ(X). Therefore,
p(H²(X,ℚ)) = p(T_ℚ(X)) ⊂ p(W_ℚ)".  (T_ℚ(X) := NS_ℚ(X)^⊥, l. 280.)

Translation: V = H²(X,ℚ) (finite-dimensional ℚ-space) with the BBF form `B` (symmetric,
non-degenerate, Thm 2.1.2); N = NS_ℚ(X); W = H^{0,2}(X) viewed as a ℚ-module; p a ℚ-linear map
with ker p = N (the paper's stated justification). T_ℚ = `B.orthogonal N`. The paper's
domain always has η ∈ NS_ℚ with q(η) = 0, η ≠ 0 (pullback of an ample class of B, l. 260,
used in 4.3.5 / 4.8.3), so these are included as hypotheses.
Claim: p(V) = p(T_ℚ).
Deviations from the paper: W is an abstract ℚ-module (the paper's is ℂ); the hypotheses on η
are facts the paper uses elsewhere (l. 260, 461), added to stay inside its domain.
-/

namespace PaperAudit.C23

def claim : Prop :=
  ∀ (V W : Type) [AddCommGroup V] [Module ℚ V] [FiniteDimensional ℚ V]
    [AddCommGroup W] [Module ℚ W]
    (B : LinearMap.BilinForm ℚ V), B.IsSymm → B.Nondegenerate →
    ∀ (N : Submodule ℚ V) (η : V), η ∈ N → η ≠ 0 → B η η = 0 →
    ∀ (p : V →ₗ[ℚ] W), LinearMap.ker p = N →
      LinearMap.range p = (B.orthogonal N).map p

end PaperAudit.C23
