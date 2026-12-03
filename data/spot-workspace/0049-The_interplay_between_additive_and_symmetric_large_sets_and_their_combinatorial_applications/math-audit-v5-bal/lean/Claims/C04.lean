import Mathlib

/-!
Claim C04 — l. 106.

Verbatim: "If k, l ∈ ℕ, then c ∈ ℤ if and only if l ∣ k(k-1)."

Translation: c is the number defined by l. 103, i.e. the unique rational with ∏ (l a_j + k) = l c + k; 'c ∈ ℤ' is rendered as existence of an integer solution. Statement for every number of variables n ≥ 1 and every integer tuple a. Deviations: n ≥ 1.
-/

namespace PaperAudit.C04


def claim : Prop :=
  ∀ (n : ℕ), 1 ≤ n → ∀ (l k : ℕ), 0 < l → 0 < k → ∀ a : Fin n → ℤ,
    ((∃ c : ℤ, ∏ j : Fin n, ((l : ℤ) * a j + k) = (l : ℤ) * c + k) ↔
      (l : ℤ) ∣ (k : ℤ) * ((k : ℤ) - 1))

end PaperAudit.C04
