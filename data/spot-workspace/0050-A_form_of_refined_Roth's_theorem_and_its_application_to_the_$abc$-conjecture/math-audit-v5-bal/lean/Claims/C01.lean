import Mathlib

/-!
Claim C01 — chordal-distance comparison, §1, paper lines 44–47 (archimedean case).

Verbatim: "Fix a, x ∈ κ. Obviously, there exists a constant C depending only on |a|_v, such that
max{1, 1/|x − a|_v} ≤ 1/χ_v(x, a) ≤ C max{1, 1/|x − a|_v}."

Translation: an archimedean place v is a real or complex embedding σ, and |x|_v = |σ(x)|; so it
suffices to treat the images σ(x), σ(a) ∈ ℂ (real places land in ℝ ⊂ ℂ). χ_v(x,a) is the
archimedean formula of l. 30: |x − a| / ((1+|x|²)^{1/2} (1+|a|²)^{1/2}).
"C depending only on |a|_v" is rendered as: C is chosen after a and before x.
Deviations from the paper: x ≠ a (implicit: 1/|x − a| and 1/χ are undefined at x = a);
only the archimedean case is formalised (the non-archimedean formula, l. 18, uses the
undefined binary symbol |x|_v ∨ |a|_v).
-/

namespace PaperAudit.C01

/-- Archimedean chordal distance, paper l. 30. -/
noncomputable def chi (x a : ℂ) : ℝ :=
  ‖x - a‖ / (Real.sqrt (1 + ‖x‖ ^ 2) * Real.sqrt (1 + ‖a‖ ^ 2))

def claim : Prop :=
  ∀ a : ℂ, ∃ C : ℝ, ∀ x : ℂ, x ≠ a →
    max 1 (1 / ‖x - a‖) ≤ 1 / chi x a ∧ 1 / chi x a ≤ C * max 1 (1 / ‖x - a‖)

end PaperAudit.C01
