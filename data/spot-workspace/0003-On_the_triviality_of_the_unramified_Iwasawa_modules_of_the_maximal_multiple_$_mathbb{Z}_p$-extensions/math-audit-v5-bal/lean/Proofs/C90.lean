import Mathlib

/-!
Claim C90 — Lemma 4.4.2, §4.4, paper lines 1181–1203.

Verbatim: "(i) All of a, b, c are not congruent to 0. (ii) a + b + c ≢ 0, a + b − c ≢ 0."
under "one of a, b, c is not congruent to 0 and a^2 + bc ≡ b^2 − ac ≡ c^2 + ab ≡ 0" (l. 1181–1183).

Translation: residues in `ZMod p`, p odd prime. "All of a, b, c are not congruent to 0" is read as
"none of a, b, c is ≡ 0" (as the proof shows).
Deviations from the paper: none.
-/

namespace PaperAudit.C90

def claim : Prop :=
  ∀ (p : ℕ) [Fact p.Prime], p ≠ 2 → ∀ a b c : ZMod p,
    ¬ (a = 0 ∧ b = 0 ∧ c = 0) →
    a ^ 2 + b * c = 0 → b ^ 2 - a * c = 0 → c ^ 2 + a * b = 0 →
    (a ≠ 0 ∧ b ≠ 0 ∧ c ≠ 0) ∧ (a + b + c ≠ 0 ∧ a + b - c ≠ 0)

end PaperAudit.C90

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C90.lean): DO NOT EDIT ====

namespace PaperAudit.C90

theorem two_ne (p : ℕ) [Fact p.Prime] (hp : p ≠ 2) : (2 : ZMod p) ≠ 0 := by
  intro h
  have h2 : ((2:ℕ) : ZMod p) = 0 := by exact_mod_cast h
  rw [ZMod.natCast_eq_zero_iff] at h2
  exact hp ((Nat.prime_dvd_prime_iff_eq (Fact.out) Nat.prime_two).1 h2)

theorem sq0 {p : ℕ} [Fact p.Prime] {x : ZMod p} (h : x ^ 2 = 0) : x = 0 :=
  pow_eq_zero_iff (by norm_num) |>.1 h

theorem proved : claim := by
  intro p _ hp a b c hne h1 h2 h3
  have h2' := two_ne p hp
  have ha : a ≠ 0 := by
    intro ha; subst ha
    have hb : b = 0 := sq0 (by linear_combination h2)
    have hc : c = 0 := sq0 (by linear_combination h3)
    exact hne ⟨rfl, hb, hc⟩
  have hb : b ≠ 0 := by
    intro hb; subst hb
    exact ha (sq0 (by linear_combination h1))
  have hc : c ≠ 0 := by
    intro hc; subst hc
    exact ha (sq0 (by linear_combination h1))
  refine ⟨⟨ha, hb, hc⟩, ?_, ?_⟩
  · intro hs
    have hc' : c = -a - b := by linear_combination hs
    subst hc'
    have : 2 * a ^ 2 = 0 := by linear_combination h1 + h2
    exact ha (sq0 ((mul_eq_zero.1 this).resolve_left h2'))
  · intro hs
    have hc' : c = a + b := by linear_combination -hs
    subst hc'
    have : 2 * b ^ 2 = 0 := by linear_combination h1 + h2
    exact hb (sq0 ((mul_eq_zero.1 this).resolve_left h2'))

end PaperAudit.C90
