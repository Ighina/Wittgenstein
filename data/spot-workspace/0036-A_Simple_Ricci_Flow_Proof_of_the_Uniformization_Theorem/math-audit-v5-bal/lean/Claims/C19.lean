import Mathlib

/-!
Claim C19 — B ≥ 2, §3 proof of Theorem 3.2, line 99.

Verbatim: "Since B = (A² + (4π − A)²)/(A(4π − A)) ≥ 2"

Translation: for A ∈ (0,4π) (l. 25, l. 87).
-/

namespace PaperAudit.C19

open Real

def claim : Prop :=
  ∀ A : ℝ, 0 < A → A < 4 * π → (A ^ 2 + (4 * π - A) ^ 2) / (A * (4 * π - A)) ≥ 2

end PaperAudit.C19
