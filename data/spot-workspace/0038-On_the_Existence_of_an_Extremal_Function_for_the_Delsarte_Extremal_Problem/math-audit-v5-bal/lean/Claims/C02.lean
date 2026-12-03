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
