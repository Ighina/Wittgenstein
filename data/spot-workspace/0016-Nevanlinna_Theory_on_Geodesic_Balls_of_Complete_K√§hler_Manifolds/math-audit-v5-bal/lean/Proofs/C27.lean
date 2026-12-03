import Mathlib

/-!
Claim C27 — proof of Lemma 3.6, §3, paper lines 494–498.

Verbatim: "d/dr(r dA_k/dr) = ∫_{C(r)} k dσ_r ≥ (2πr/‖S‖_{r,sup}) E_k(r). Using Lemma 3.5 twice
(first to rA_k' and then to A_k), we obtain
E_k(r) ≤ ‖S‖_{r,sup} r^δ γ^{2+δ}(r) A_k^{(1+δ)²}(r) / (2π)."

Translation: at a fixed r outside both exceptional sets, write `A = A_k(r)`, `A' = A_k'(r)`,
`D = (r A_k')'(r)`, `E = E_k(r)`, `s = ‖S‖_{r,sup}`, `γ = γ(r)`. Lemma 3.5 applied to rA_k'
gives `D ≤ (r A')^{1+δ} γ`; applied to A_k it gives `A' ≤ A^{1+δ} γ`; the first display gives
`(2πr/s) E ≤ D`. The step asserts the conclusion follows. Positivity: r > 0, s > 0, A > 0
(the paper applies Lemma 3.5 where A_k > 0), A' ≥ 0 (A_k nondecreasing), γ ≥ 0.
Deviations from the paper: only the algebraic step is stated; the positivity hypotheses are
those under which the paper applies Lemma 3.5.
-/

namespace PaperAudit.C27

def claim : Prop :=
  ∀ r s γ δ A A' D E : ℝ,
    0 < r → 0 < s → 0 ≤ γ → 0 < δ → 0 < A → 0 ≤ A' →
    D ≤ (r * A') ^ (1 + δ) * γ →
    A' ≤ A ^ (1 + δ) * γ →
    (2 * Real.pi * r / s) * E ≤ D →
    E ≤ s * r ^ δ * γ ^ (2 + δ) * A ^ ((1 + δ) ^ 2) / (2 * Real.pi)

end PaperAudit.C27

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C27.lean): DO NOT EDIT ====

namespace PaperAudit.C27

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


theorem proved : claim := by
  intro r s γ δ A A' D E hr hs hγ hδ hA hA' h1 h2 h3
  have hpi := Real.pi_pos
  have h1δ : (0:ℝ) ≤ 1 + δ := by linarith
  have step1 : r * A' ≤ r * (A ^ (1 + δ) * γ) := mul_le_mul_of_nonneg_left h2 hr.le
  have step2 : (r * A') ^ (1 + δ) ≤ (r * (A ^ (1 + δ) * γ)) ^ (1 + δ) :=
    Real.rpow_le_rpow (mul_nonneg hr.le hA') step1 h1δ
  have hAn : 0 ≤ A ^ (1 + δ) := (Real.rpow_pos_of_pos hA _).le
  have step3 : (r * (A ^ (1 + δ) * γ)) ^ (1 + δ) = r ^ (1 + δ) * (A ^ ((1 + δ) ^ 2) * γ ^ (1 + δ)) := by
    rw [Real.mul_rpow hr.le (mul_nonneg hAn hγ), Real.mul_rpow hAn hγ, ← Real.rpow_mul hA.le]
    ring_nf
  have hγ' : 0 ≤ γ ^ (1 + δ) := Real.rpow_nonneg hγ _
  have hD : D ≤ r ^ (1 + δ) * (A ^ ((1 + δ) ^ 2) * γ ^ (1 + δ)) * γ := by
    refine h1.trans ?_
    exact mul_le_mul_of_nonneg_right (step2.trans_eq step3) hγ
  have hγ2 : γ ^ (2 + δ) = γ ^ (1 + δ) * γ := by
    rcases hγ.eq_or_lt with h | h
    · subst h
      rw [Real.zero_rpow (by linarith), Real.zero_rpow (by linarith)]; simp
    · rw [show (2 + δ) = (1 + δ) + 1 by ring, Real.rpow_add h, Real.rpow_one]
  have hrδ : r ^ (1 + δ) = r ^ δ * r := by
    rw [add_comm, Real.rpow_add hr, Real.rpow_one]
  have hE : E ≤ D * s / (2 * Real.pi * r) := by
    rw [le_div_iff₀ (by positivity)]
    have := h3
    rw [div_mul_eq_mul_div, div_le_iff₀ hs] at this
    linarith
  refine hE.trans ?_
  rw [div_le_div_iff₀ (by positivity) (by positivity)]
  have : D * s * (2 * Real.pi) ≤ (r ^ (1 + δ) * (A ^ ((1 + δ) ^ 2) * γ ^ (1 + δ)) * γ) * s * (2 * Real.pi) := by
    gcongr
  refine this.trans_eq ?_
  rw [hγ2, hrδ]
  ring

end PaperAudit.C27
