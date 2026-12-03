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
