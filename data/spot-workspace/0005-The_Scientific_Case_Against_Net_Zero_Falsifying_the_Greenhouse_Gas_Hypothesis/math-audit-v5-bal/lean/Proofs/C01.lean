import Mathlib

/-!
Claim C01 — Eq. (2) derived from Eq. (1), Ideal Gas Law section, paper lines 86–100.

Verbatim: "$$ PV = nRT \tag{1} $$  $$ T = PM/pR \tag{2} $$" with T temperature, P pressure,
n moles, M mean molecular weight, R gas constant, V volume, p (rho) density.

Translation: the paper's `p` (rho) is `ρ`. The link between (1) and (2) needs the gas mass `m`
with n = m/M and ρ = m/V; the paper never states these.
Deviations from the paper: implicit hypotheses `n = m / M`, `ρ = m / V`, and positivity of
m, V, M, R (standard physical meaning, not stated in the paper).
-/

namespace PaperAudit.C01

def claim : Prop :=
  ∀ (P V n R T M ρ m : ℝ), 0 < m → 0 < V → 0 < M → 0 < R →
    n = m / M → ρ = m / V → P * V = n * R * T → T = P * M / (ρ * R)

end PaperAudit.C01

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C01.lean): DO NOT EDIT ====

namespace PaperAudit.C01

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro P V n R T M ρ m hm hV hM hR hn hρ h
  subst hn hρ
  have hm' : m ≠ 0 := hm.ne'
  have hV' : V ≠ 0 := hV.ne'
  have hM' : M ≠ 0 := hM.ne'
  have hR' : R ≠ 0 := hR.ne'
  field_simp
  field_simp at h
  linarith

end PaperAudit.C01
