import Mathlib

/-!
Claim C15 — choice of e^{−C} at t = 0, §3 proof of Theorem 3.2, lines 87–89.

Verbatim: "take e^{−C} := (κ(0) − 1)A² / (4πA − κ(0)A²), then at t = 0:
I_A² ≥ (4πA − κ(0)A²)/(4πA − A²) = 1/(1 + e^{−C})"

Translation: the asserted content is (a) the prescribed value E of e^{−C} is a legitimate value of
an exponential (E > 0) and (b) the identity (4πA − κ0A²)/(4πA − A²) = 1/(1 + E).
The inequality I_A² ≥ … is (2.4), claim C05.
Deviations from the paper: κ0 = κ(0) > 1 is implicit (non-standard metric, l. 45);
A ∈ (0, 4π/κ0) from l. 87 (the min with 4π/κ(T) is irrelevant here).
-/

namespace PaperAudit.C15

open Real

def claim : Prop :=
  ∀ (κ0 A : ℝ), 1 < κ0 → 0 < A → A < 4 * π / κ0 →
    0 < (κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2) ∧
    (4 * π * A - κ0 * A ^ 2) / (4 * π * A - A ^ 2)
      = 1 / (1 + (κ0 - 1) * A ^ 2 / (4 * π * A - κ0 * A ^ 2))

end PaperAudit.C15
