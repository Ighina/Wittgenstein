import Mathlib

/-!
Claim C02 — proof of Theorem 1, paper line 11.

Verbatim: "Let \( X := I_s \cup I_t \) and note that \( |X| \leq 2k \)."

Translation: I_s, I_t are finite vertex sets of size k; X is their union.
Deviations from the paper: none (independence of I_s, I_t is not needed and omitted, which only
weakens the hypotheses).
-/

namespace PaperAudit.C02

def claim : Prop :=
  ∀ {V : Type} [DecidableEq V] (Is It : Finset V) (k : ℕ),
    Is.card = k → It.card = k → (Is ∪ It).card ≤ 2 * k

end PaperAudit.C02
