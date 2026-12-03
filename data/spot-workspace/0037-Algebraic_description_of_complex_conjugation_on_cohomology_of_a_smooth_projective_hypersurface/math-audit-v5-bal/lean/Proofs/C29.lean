import Mathlib

/-!
Claim C29 — (2.16), §2.3, paper lines 357–359, from l. 377–392.

Verbatim: "\int_{\mathbb{P}^n} \left[\frac{h(x)\Omega_x}{\frac{\partial G}{\partial x_0} ...}\right]
= (2\pi \sqrt{-1})^n (e-1)^n r_{h(x)}", derived from
"... = \frac{(2\pi\sqrt{-1})^n}{e-1}\operatorname{Res}_0 \{...\}" (l. 392) and
"\operatorname{Res}_0 \{...\} = (e-1)^{n+1} r_h" (l. 378).

Translation: `I` is the integral, `Res` the Grothendieck residue, `r` = r_h, all complex numbers;
the two cited formulas are hypotheses (they are results of [6]); the claim is that they give (2.16).
Deviations from the paper: `1 < e` (standing assumption l. 178) so that e − 1 ≠ 0.
-/

namespace PaperAudit.C29

def claim : Prop :=
  ∀ (n e : ℕ) (I Res r : ℂ), 1 < e →
    I = (2 * Real.pi * Complex.I) ^ n / ((e : ℂ) - 1) * Res →
    Res = ((e : ℂ) - 1) ^ (n + 1) * r →
    I = (2 * Real.pi * Complex.I) ^ n * ((e : ℂ) - 1) ^ n * r

end PaperAudit.C29

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C29.lean): DO NOT EDIT ====

namespace PaperAudit.C29

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro n e I Res r he h1 h2
  have : ((e:ℂ) - 1) ≠ 0 := by
    have : (1:ℂ) ≠ e := by exact_mod_cast (Nat.ne_of_lt he)
    exact sub_ne_zero.mpr this.symm
  subst h2
  rw [h1]
  field_simp
  ring

end PaperAudit.C29
