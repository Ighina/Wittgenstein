import Mathlib

/-!
Claim C87 — equation (4.5), §4.3, paper lines 1167–1169.

Verbatim: "k_∞ ↔ ⟨γ x^{a−c}, xy^{−1}z, xy⟩ = ⟨J(γ)γ, xy^{−1}z, xy⟩."

Encoding: Gal(k~/k) = <γ, x, y, z> is a free Z_p-module written multiplicatively in the paper;
here it is `Fin 4 → ℤ_[p]` with basis order (γ, x, y, z), so `γ x^a y^b z^c` is `![1, a, b, c]`.
J(γ) = γ x^{a−b−c} y^{a+b−c} z^{a+b+c} (Lemma 4.1.4, D̄₁; l. 1130), so J(γ)γ = γ² x^{a−b−c} y^{a+b−c}
z^{a+b+c} = ![2, a−b−c, a+b−c, a+b+c]. ⟨…⟩ is the Z_p-submodule generated (l. 56).
Hypotheses of §4.3 on the parameters: a + b ≡ 0 (mod p) with m = ord_p(a+b) finite (so a + b ≠ 0
and ‖a+b‖ < 1), a − c and b + c units (l. 1110).
Deviations from the paper: the other hypotheses of §4.3 (dim A(k)/p ≤ 1, Cor. 4.1.6(ii)) constrain
which (a, b, c) occur; they are not included — the asserted equality of submodules involves a, b, c
only.
-/

namespace PaperAudit.C87

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ℤ_[p],
    a + b ≠ 0 → ‖a + b‖ < 1 → ‖a - c‖ = 1 → ‖b + c‖ = 1 →
    Submodule.span ℤ_[p]
        ({![1, a - c, 0, 0], ![0, 1, -1, 1], ![0, 1, 1, 0]} : Set (Fin 4 → ℤ_[p])) =
      Submodule.span ℤ_[p]
        ({![2, a - b - c, a + b - c, a + b + c], ![0, 1, -1, 1], ![0, 1, 1, 0]} :
          Set (Fin 4 → ℤ_[p]))

end PaperAudit.C87
