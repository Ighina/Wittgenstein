import Mathlib

/-!
Claim C20 — letting A → 0 in (3.3), §3 proof of Theorem 3.2, lines 99–103.

Verbatim: "Since B = … ≥ 2 and κ(T) − 1 > (κ(0) − 1)e^{−2T}, let A → 0 in (3.3) we get
e^{−2T} ≥ e^{−BT}·1 ≥ (κ(T) − 1)/(κ(0) − 1) > e^{−2T}"

Translation: the derivation "(3.3) for all sufficiently small A ⇒ (κT − 1)/(κ0 − 1) ≤ e^{−2T}",
with B = B(A) (l. 71) depending on A. Combined with the contradiction hypothesis this gives the
contradiction of l. 101–103.
Deviations from the paper: κ0 > 1 (implicit, l. 87); T > 0 (l. 85).
-/

namespace PaperAudit.C20

open Real Filter

/-- B(A), paper line 71. -/
noncomputable def B (A : ℝ) : ℝ := (A ^ 2 + (4 * π - A) ^ 2) / (A * (4 * π - A))

def claim : Prop :=
  ∀ (κ0 κT T : ℝ), 1 < κ0 → 0 < T →
    (∀ᶠ A in nhdsWithin (0 : ℝ) (Set.Ioi 0),
      Real.exp (-B A * T) * ((4 * π * A - κT * A ^ 2) / (4 * π * A - κ0 * A ^ 2))
        ≥ (κT - 1) / (κ0 - 1)) →
    (κT - 1) / (κ0 - 1) ≤ Real.exp (-2 * T)

end PaperAudit.C20
