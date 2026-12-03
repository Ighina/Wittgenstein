import Mathlib

/-!
Claim C20 — Proposition 3.5 (H^1 part), §3.5, paper lines 176–186.

Verbatim: "H^1(A_{1,1}, V_\lambda) = S_{a-b+2}(-b) \oplus \mathbb{Q}(-1 - a) & a > b ; 0 & a = b"
(for λ = (a,b) even), derived in §3.4 (l. 164) from the unique summand U_{a-b,0}(-b) and
Eichler–Shimura H^1(M_{1,1},V_ℓ) = S_{ℓ+2} ⊕ Q(-1-ℓ) for ℓ > 0 even (l. 157).

Translation: only the arithmetic content of the derivation is formalized. λ = (a,b) with
a > b; "λ even" is `Even (a + b)`. Eichler–Shimura applies to ℓ = a - b only if ℓ is even and
positive; the Tate twist index of Q(-1-ℓ)(-b) is (-1-ℓ) + (-b), which must equal -1-a.
Deviations from the paper: the cohomological content (branching, Eichler–Shimura) is not
formalized; only the parity/positivity side condition and the twist arithmetic are.
-/

namespace PaperAudit.C20

def claim : Prop :=
  ∀ a b : ℕ, b < a → Even (a + b) →
    (Even (a - b) ∧ 0 < a - b) ∧ ((-1 : ℤ) - ((a : ℤ) - (b : ℤ)) + (-(b : ℤ)) = -1 - (a : ℤ))

end PaperAudit.C20
