import Mathlib

/-!
Claim C36 — Theorem 8, proof, paper lines 307–311 (version 2).

Verbatim: "Therefore, f(0) ≠ 0. If 0 < f(0) < 1, then the function h := f / f(0) is in
𝒢_G(Ω) and has ∫_G h(g) dλ_G(g) = (1 / f(0)) ∫_G f(g) dλ_G(Ω) ≥ (D_G(Ω) / f(0)) > D_G(Ω),
contradicting the extremality of D_G(Ω). Therefore, f(0) = 1"

Translation: a = f(0), D = D_G(Ω), I = ∫ f.
* 0 ≤ a: positive definiteness (|f(g)| ≤ f(0), l. 37);
* a ≤ 1: |f| ≤ 1 a.e. (l. 251) and continuity of f (not stated explicitly at l. 307);
* a ≠ 0: "Therefore, f(0) ≠ 0" (l. 307, from f ≢ 0 and |f| ≤ f(0));
* 0 < D (l. 302) and D ≤ I (l. 296–302);
* extremality: if 0 < a < 1 then h = f/a ∈ 𝒢_G(Ω), so ∫ h = (1/a)·I ≤ D.
Conclusion: a = 1.
Deviations from the paper: a ≤ 1 made explicit (implicit in the case split, from l. 251).
-/

namespace PaperAudit.C36

def claim : Prop :=
  ∀ a D I : ℝ, 0 ≤ a → a ≤ 1 → a ≠ 0 → 0 < D → D ≤ I →
    (a < 1 → (1 / a) * I ≤ D) → a = 1

end PaperAudit.C36

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C36.lean): DO NOT EDIT ====

namespace PaperAudit.C36

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro a D I h0 h1 hne hD hDI h
  by_contra hn
  have hlt : a < 1 := lt_of_le_of_ne h1 hn
  have hpos : 0 < a := lt_of_le_of_ne h0 (Ne.symm hne)
  have h2 := h hlt
  have h1a : 1 < 1 / a := by rw [lt_div_iff₀ hpos]; linarith
  have hI : 0 < I := by linarith
  nlinarith

end PaperAudit.C36
