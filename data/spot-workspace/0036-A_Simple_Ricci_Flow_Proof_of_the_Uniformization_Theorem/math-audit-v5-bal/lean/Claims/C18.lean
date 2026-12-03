import Mathlib

/-!
Claim C18 — rearrangement to (3.3), §3 proof of Theorem 3.2, lines 95–98.

Verbatim: "putting e^{−C} = (κ(0) − 1)A²/(4πA − κ(0)A²) back into the above inequality and
rearranging the terms yield e^{−BT} · (4πA − κ(T)A²)/(4πA − κ(0)A²) ≥ (κ(T) − 1)/(κ(0) − 1)."

Translation: an implication between real inequalities for arbitrary real B, T; e^{−BT−C} is
e^{−BT}·E with E the prescribed value of e^{−C}.
Deviations from the paper: κ0 > 1 (implicit, l. 87); 0 < κT (κ ≥ 1 by Gauss–Bonnet, l. 45) so that
4π/κT is meaningful; A ∈ (0, min{4π/κ0, 4π/κT}) (l. 87).
-/

namespace PaperAudit.C18

open Real

def claim : Prop :=
  ∀ (κ0 κT A B T : ℝ), 1 < κ0 → 0 < κT → 0 < A → A < 4 * π / κ0 → A < 4 * π / κT →
    (4 * π * A - κT * A ^ 2) / (4 * π * A - A ^ 2)
        ≥ 1 / (1 + Real.exp (-B * T) * ((κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2))) →
    Real.exp (-B * T) * ((4 * π * A - κT * A ^ 2) / (4 * π * A - κ0 * A ^ 2))
        ≥ (κT - 1) / (κ0 - 1)

end PaperAudit.C18
