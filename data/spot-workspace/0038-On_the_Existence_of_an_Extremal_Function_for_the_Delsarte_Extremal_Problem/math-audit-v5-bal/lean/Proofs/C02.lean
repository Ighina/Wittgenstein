import Mathlib

/-!
Claim C02 — Introduction, paper line 37 (used again at l. 307).

Verbatim: "if \( f \) is positive definite, then \( |f(g)| \leq f(0) \) for all \( g \in G \)"

Translation: G an additive commutative group; positive definite as defined at l. 58–62:
for all n, c : Fin n → ℂ, g : Fin n → G, Σ_i Σ_j c_i conj(c_j) f(g_i − g_j) ≥ 0, where
"≥ 0" is ℂ's partial order (real and nonnegative). "|f(g)| ≤ f(0)" is rendered as
f(0) being real and ‖f g‖ ≤ Re f(0).
Deviations from the paper: no topology/measure is assumed (the inequality is algebraic).
-/

namespace PaperAudit.C02

open ComplexOrder in
/-- Positive definiteness, paper l. 58–62 (ℂ ordered by `ComplexOrder`). -/
def PosDef {G : Type} [AddCommGroup G] (f : G → ℂ) : Prop :=
  ∀ (n : ℕ) (c : Fin n → ℂ) (x : Fin n → G),
    (0 : ℂ) ≤ ∑ i, ∑ j, c i * (starRingEnd ℂ) (c j) * f (x i - x j)

def claim : Prop :=
  ∀ (G : Type) [AddCommGroup G] (f : G → ℂ), PosDef f →
    (f 0).im = 0 ∧ ∀ g : G, ‖f g‖ ≤ (f 0).re

end PaperAudit.C02

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C02.lean): DO NOT EDIT ====

namespace PaperAudit.C02

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

open ComplexOrder in
theorem two_pt {G : Type} [AddCommGroup G] (f : G → ℂ) (hf : PosDef f) (g : G) (u v : ℂ) :
    (0 : ℂ) ≤ u * (starRingEnd ℂ) u * f 0 + u * (starRingEnd ℂ) v * f (-g)
      + v * (starRingEnd ℂ) u * f g + v * (starRingEnd ℂ) v * f 0 := by
  have h := hf 2 ![u, v] ![0, g]
  simpa [Fin.sum_univ_two, add_assoc] using h

open ComplexOrder in
theorem proved : claim := by
  intro G _ f hf
  have h1 := hf 1 ![1] ![0]
  simp at h1
  have him : (f 0).im = 0 := by
    have := (Complex.le_def.mp h1).2
    simpa using this.symm
  refine ⟨him, fun g => ?_⟩
  have hp : 0 ≤ (f 0).re := (Complex.le_def.mp h1).1
  have t1 := Complex.le_def.mp (two_pt f hf g 1 1)
  have t2 := Complex.le_def.mp (two_pt f hf g 1 Complex.I)
  simp [him] at t1 t2
  have e1 : (f (-g)).im = - (f g).im := by linarith [t1.2]
  have e2 : (f (-g)).re = (f g).re := by linarith [t2.2]
  have t3 := (Complex.le_def.mp (two_pt f hf g (‖f g‖ : ℂ) (-(starRingEnd ℂ) (f g)))).1
  simp [him, Complex.mul_re, Complex.mul_im, e1, e2] at t3
  have hs : ‖f g‖ ^ 2 = (f g).re ^ 2 + (f g).im ^ 2 := by
    rw [Complex.sq_norm, Complex.normSq_apply]; ring
  have hs0 : 0 ≤ ‖f g‖ := norm_nonneg _
  rcases hs0.eq_or_lt with h0 | h0
  · rw [← h0]; exact hp
  · by_contra hc
    push_neg at hc
    nlinarith [mul_pos h0 h0, mul_pos (mul_pos h0 h0) (sub_pos.2 hc)]

end PaperAudit.C02
