import Mathlib

/-!
Claim C14 — Notations, §3, paper lines 323–327.

Verbatim: "By integration by part, it yields that
T_f(r) = ∫_{D(r)} log(r/|x̂|) dd^c log(|f0|²+|f1|²) − ∫_{D(r0)} log(r0/|x̂|) dd^c log(...)",
starting from T_f(r) = ∫_{r0}^r dt/t ∫_{D(t)} f^*ω_FS (l. 314).

Translation: by Fubini–Tonelli the two sides agree for every (positive) measure iff the
kernels agree pointwise. A point x with s = |x̂| > 0 lies in D(t) iff s < t, so its weight
on the left is `∫_{r0}^r (1/t)·1[s<t] dt`, and on the right
`log(r/s)·1[s<r] − log(r0/s)·1[s<r0]`. The point o (s = 0) is one point, carrying no
mass of the smooth form f^*ω_FS, and is excluded.
Deviations from the paper: only the pointwise kernel identity is stated.
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ r0 r s : ℝ, 0 < r0 → r0 < r → 0 < s →
    (∫ t in r0..r, (if s < t then 1 / t else 0)) =
      (if s < r then Real.log (r / s) else 0) - (if s < r0 then Real.log (r0 / s) else 0)

end PaperAudit.C14
