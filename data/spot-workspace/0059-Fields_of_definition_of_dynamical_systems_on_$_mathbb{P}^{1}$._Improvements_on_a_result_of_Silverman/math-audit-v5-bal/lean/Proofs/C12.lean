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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C12.lean): DO NOT EDIT ====

namespace PaperAudit.C12

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

theorem proved : claim := by
  intro K _ n hn ζ hζ a h
  have hz : ζ ≠ 0 := hζ.ne_zero hn.ne'
  have h1 : ζ ^ (a - 1) = 1 := by
    rw [zpow_sub₀ hz, h, zpow_one, div_self hz]
  have := (hζ.zpow_eq_one_iff_dvd (a - 1)).mp h1
  exact Int.modEq_iff_dvd.mpr (dvd_sub_comm.mp this)

end PaperAudit.C12
