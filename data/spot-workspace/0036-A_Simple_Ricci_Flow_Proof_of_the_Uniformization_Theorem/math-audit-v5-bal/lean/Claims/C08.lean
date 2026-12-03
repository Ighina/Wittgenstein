import Mathlib

/-!
Claim C08 — Remark 2.2, §2, paper line 47.

Verbatim: "The first order expansion L = √(4πA − κA²) = √(4πA − κA³/(4√π)) + o(A²) as A → 0 of (2.3)"

Translation: for the curvature maximum κ (κ ≥ 1 on a sphere of area 4π, by Gauss–Bonnet, l. 45),
  √(4πA − κA²) − √(4πA − κA³/(4√π)) = o(A²) as A → 0⁺,
rendered with `Asymptotics.IsLittleO` along `𝓝[>] 0`.
Deviations from the paper: κ ≥ 1 (l. 45).
-/

namespace PaperAudit.C08

open Real Filter Asymptotics

def claim : Prop :=
  ∀ κ : ℝ, 1 ≤ κ →
    (fun A : ℝ => Real.sqrt (4 * π * A - κ * A ^ 2)
        - Real.sqrt (4 * π * A - κ * A ^ 3 / (4 * Real.sqrt π)))
      =o[nhdsWithin 0 (Set.Ioi 0)] (fun A : ℝ => A ^ 2)

end PaperAudit.C08
