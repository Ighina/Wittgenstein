import Mathlib

/-!
Claim C03 — §2, after Remark 2.2, paper line 206.

Verbatim: "In this paper, besides conditions (a) and (b), one assumes that 𝒮 satisfies an
additional condition: L(x) = 0 if and only if x = o. This condition forces L to be a
univalent function."

Translation: S is an arbitrary noncompact Riemann surface (l. 185): a connected, Hausdorff,
noncompact complex 1-manifold `M` (charted on ℂ, holomorphic transition maps =
`IsManifold 𝓘(ℂ) ⊤ M`). A holomorphic form 𝒮 satisfying (b) (all periods vanish, l. 190)
is exactly the differential of a single-valued holomorphic function, namely
`L(x) = ∫_o^x 𝒮` (l. 201); so (a)+(b) are rendered as: `L : M → ℂ` holomorphic
(`MDifferentiable 𝓘(ℂ) 𝓘(ℂ) L`) with nowhere-vanishing differential
(`mfderiv … L x ≠ 0`, i.e. 𝒮 = dL has no zeros). The extra condition is
`∀ x, L x = 0 ↔ x = o`. "Univalent" is `Function.Injective L`.
Version 2: revised after the statement audit (v1 quantified over planar domains only).
Deviations from the paper: none (T2 is part of "Riemann surface").
-/

namespace PaperAudit.C03

open scoped Manifold

def claim : Prop :=
  ∀ (M : Type) [TopologicalSpace M] [T2Space M] [ChartedSpace ℂ M]
    [IsManifold 𝓘(ℂ) ⊤ M] [ConnectedSpace M] [NoncompactSpace M]
    (L : M → ℂ) (o : M),
    MDifferentiable 𝓘(ℂ) 𝓘(ℂ) L →
    (∀ x, mfderiv 𝓘(ℂ) 𝓘(ℂ) L x ≠ 0) →
    (∀ x, L x = 0 ↔ x = o) →
    Function.Injective L

end PaperAudit.C03
