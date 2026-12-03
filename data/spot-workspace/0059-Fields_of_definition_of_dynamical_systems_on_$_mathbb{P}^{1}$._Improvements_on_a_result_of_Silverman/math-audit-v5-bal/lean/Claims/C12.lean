import Mathlib

/-!
Claim C12 — proof of Theorem 2, §2, paper lines 139–145.

Verbatim: "ζ_n = ζ_n^a, i.e. a ≡ 1 (mod n)."

Translation: ζ_n is a primitive n-th root of unity in a field K (`IsPrimitiveRoot ζ n`),
a ∈ ℤ (l. 137), and ζ_n^a is the integer power `ζ ^ a` (zpow).
Deviations from the paper: `hn : 0 < n` — n is the order of the finite group 𝒜_φ (l. 131),
hence ≥ 1; this is implicit in the paper.
-/

namespace PaperAudit.C12

def claim : Prop :=
  ∀ (K : Type) [Field K] (n : ℕ) (_hn : 0 < n) (ζ : K) (_hζ : IsPrimitiveRoot ζ n) (a : ℤ),
    ζ ^ a = ζ → a ≡ 1 [ZMOD (n : ℤ)]

end PaperAudit.C12
