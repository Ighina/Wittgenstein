import Mathlib

/-!
Claim C34 — Theorem 4 exponent arithmetic, paper lines 180–182.

Verbatim: "running in O(n^(7ℓ/3)) = O(n^(7k/9)) = O(n^(0.778k)) time ... If k = 3ℓ + 1, the
runtime is O(n · n^(7ℓ/3)), whereas if k = 3ℓ + 2, the runtime is O(n^2 · n^(7ℓ/3)). For
example, if k = 100, the algorithm runs in O(n^78) time", and Theorem 4 (l. 182):
"If k = 3ℓ + 1, the runtime is O(n^((7k+2)/9)), whereas if k = 3ℓ + 2, the runtime is
O(n^((7k+4)/9))."

Translation: exponents over ℚ: 7ℓ/3 = 7(3ℓ)/9; 1 + 7ℓ/3 = (7(3ℓ+1)+2)/9;
2 + 7ℓ/3 = (7(3ℓ+2)+4)/9; 100 = 3·33+1 and 1 + 7·33/3 = 78; 7/9 ≤ 0.778.
Deviations from the paper: arithmetic only.
-/

namespace PaperAudit.C34

def claim : Prop :=
  (∀ ℓ : ℚ, 7 * ℓ / 3 = 7 * (3 * ℓ) / 9) ∧
  (∀ ℓ : ℚ, 1 + 7 * ℓ / 3 = (7 * (3 * ℓ + 1) + 2) / 9) ∧
  (∀ ℓ : ℚ, 2 + 7 * ℓ / 3 = (7 * (3 * ℓ + 2) + 4) / 9) ∧
  ((100 : ℕ) = 3 * 33 + 1 ∧ (1 : ℚ) + 7 * 33 / 3 = 78) ∧
  ((7 : ℚ) / 9 ≤ 778 / 1000)

end PaperAudit.C34
