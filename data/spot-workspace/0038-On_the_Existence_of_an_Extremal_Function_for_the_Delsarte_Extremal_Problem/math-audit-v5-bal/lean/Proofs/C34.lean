import Mathlib

/-!
Claim C34 — Theorem 8, proof, paper lines 284–297 (version 2).

Verbatim: "Now, subtracting (8) from (7) we have
\int_G f(g)\,d\lambda_G(g) \geq \lim_{n\to\infty} \int_G (f_n)_+(g)\,d\lambda_G(g)
- \liminf_{n\to\infty} \int_G (f_n)_-(g)\,d\lambda_G(g)
= \limsup_{n\to\infty} \int_G \big((f_n)_+(g) - (f_n)_-(g)\big)\,d\lambda_G(g)
= \lim_{n\to\infty} \int_G f_n(g)\,d\lambda_G(g) = D_G(\Omega)."

Translation: a n = ∫ (f_n)_+ → A; P = ∫ f_+ = A (eq. (7)); b n = ∫ (f_n)_- (bounded:
0 ≤ b n ≤ λ(Ω), l. 262); M = ∫ f_- ≤ liminf b (eq. (8)); I = ∫ f = P − M (f ∈ L¹, l. 273).
a n − b n = ∫ f_n → D = D_G(Ω) (extremality). Claim: A − liminf b ≤ I,
A − liminf b = limsup (a − b), limsup (a − b) = D, and D ≤ I.
Real liminf/limsup are Mathlib's `Filter.liminf/limsup` on `atTop`.
Deviations from the paper: boundedness of (b n) made explicit (l. 262 gives 0 ≤ b n ≤ λ(Ω)).
-/

namespace PaperAudit.C34

open Filter Topology

def claim : Prop :=
  ∀ (a b : ℕ → ℝ) (A P M I D : ℝ),
    Tendsto a atTop (𝓝 A) → BddAbove (Set.range b) → BddBelow (Set.range b) →
    P = A → M ≤ liminf b atTop → I = P - M →
    Tendsto (fun n => a n - b n) atTop (𝓝 D) →
      A - liminf b atTop ≤ I ∧
      A - liminf b atTop = limsup (fun n => a n - b n) atTop ∧
      limsup (fun n => a n - b n) atTop = D ∧
      D ≤ I

end PaperAudit.C34

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C34.lean): DO NOT EDIT ====

namespace PaperAudit.C34

open Filter Topology

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro a b A P M I D ha hbA hbB hP hM hI hab
  have hb : Tendsto b atTop (𝓝 (A - D)) := by
    have := ha.sub hab
    simpa using this
  have h1 : liminf b atTop = A - D := hb.liminf_eq
  have h2 : limsup (fun n => a n - b n) atTop = D := hab.limsup_eq
  rw [h1] at hM
  rw [h1, h2]
  refine ⟨?_, ?_, rfl, ?_⟩ <;> linarith

end PaperAudit.C34
