import Mathlib

/-!
Claim C30 — consequence of Corollary 3.1.5 used for Theorem 1.1.1, §3.1, paper lines 419–421.

Verbatim: "If A(k) is cyclic, then we can easily check a + b ≢ 0 mod p by Corollary 3.1.5 … in the
case where dim_{F_p} A(k)/pA(k) = 2, we know that a + b ≡ 0 mod p"

Translation: by Cor. 3.1.5, A(k) cyclic ⟺ a ≢ 0, b ≢ 0, a² + b² ≡ 0, and dim = 2 ⟺ a ≡ b ≡ 0
(mod p). Residues mod p are elements of `ZMod p`. The claim: under the first condition a + b ≢ 0,
under the second a + b ≡ 0.
Deviations from the paper: p odd (standing assumption, l. 58).
-/

namespace PaperAudit.C30

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b : ZMod p,
    (a ≠ 0 → b ≠ 0 → a ^ 2 + b ^ 2 = 0 → a + b ≠ 0) ∧
    (a = 0 → b = 0 → a + b = 0)

end PaperAudit.C30
