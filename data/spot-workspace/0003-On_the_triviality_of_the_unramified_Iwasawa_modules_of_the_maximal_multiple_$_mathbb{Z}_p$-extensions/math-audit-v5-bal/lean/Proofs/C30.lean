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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C30.lean): DO NOT EDIT ====

namespace PaperAudit.C30

theorem two_ne (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) : (2 : ZMod p) ≠ 0 := by
  intro h
  have h2 : ((2:ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h2
  exact hp ((Nat.prime_dvd_prime_iff_eq (Fact.out) Nat.prime_two).1 h2)

theorem proved : claim := by
  intro p _ hp a b
  refine ⟨fun ha hb h hab => ?_, fun _ _ => by simp_all⟩
  have hb' : b = -a := by linear_combination hab
  subst hb'
  have : 2 * a ^ 2 = 0 := by linear_combination h
  rcases mul_eq_zero.1 this with h2 | h2
  · exact two_ne p hp h2
  · exact ha (pow_eq_zero_iff (by norm_num) |>.1 h2)

end PaperAudit.C30
