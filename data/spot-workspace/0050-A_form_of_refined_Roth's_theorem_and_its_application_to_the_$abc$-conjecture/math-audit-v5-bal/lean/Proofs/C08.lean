import Mathlib

/-!
Claim C08 — Theorem 1.6, §1, paper lines 161–168.

Verbatim: "Theorem 1.6. For any nonzero relatively prime integers a, b, c such that a + b = c and
that one of a, b, c only has prime factors of power 1, we have max{|a|, |b|, |c|} ≤ C r(abc),
(13) where C is an absolute constant."

Translation: r(n) = ∏_{p | n} p (l. 141), as `∏ p ∈ n.primeFactors, p` applied to |abc|.
"only has prime factors of power 1" = `Squarefree`. "relatively prime": rendered pairwise
(`IsCoprime`); under a + b = c this is equivalent to gcd(a,b,c) = 1. "absolute constant":
one C for all a, b, c.
Deviations from the paper: none.
-/

namespace PaperAudit.C08

/-- Radical r(n) = product of the distinct primes dividing n (l. 141). -/
def rad (n : ℕ) : ℕ := ∏ p ∈ n.primeFactors, p

def claim : Prop :=
  ∃ C : ℝ, ∀ a b c : ℤ, a ≠ 0 → b ≠ 0 → c ≠ 0 →
    IsCoprime a b → IsCoprime b c → IsCoprime a c → a + b = c →
    (Squarefree a ∨ Squarefree b ∨ Squarefree c) →
      ((max (max |a| |b|) |c| : ℤ) : ℝ) ≤ C * (rad (a * b * c).natAbs : ℝ)

end PaperAudit.C08

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C08.lean): DO NOT EDIT ====

namespace PaperAudit.C08

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...

lemma rad_mul_le (m n : ℕ) (hm : m ≠ 0) (hn : n ≠ 0) : rad (m * n) ≤ rad m * rad n := by
  unfold rad
  rw [Nat.primeFactors_mul hm hn]
  have h := Finset.prod_union_inter (s₁ := m.primeFactors) (s₂ := n.primeFactors) (f := fun p => p)
  have hpos : 0 < ∏ p ∈ m.primeFactors ∩ n.primeFactors, p :=
    Finset.prod_pos (fun p hp => (Nat.prime_of_mem_primeFactors (Finset.mem_inter.1 hp).1).pos)
  calc _ ≤ (∏ p ∈ m.primeFactors ∪ n.primeFactors, p) * ∏ p ∈ m.primeFactors ∩ n.primeFactors, p :=
        Nat.le_mul_of_pos_right _ hpos
    _ = _ := h

lemma rad_pow (p j : ℕ) (hp : p.Prime) (hj : j ≠ 0) : rad (p ^ j) = p := by
  unfold rad
  rw [Nat.primeFactors_prime_pow hj hp]
  simp

lemma pow_form (k : ℕ) : ∃ m : ℕ, 3 ^ (2 ^ k) = 2 ^ (k + 1) * m + 1 := by
  induction k with
  | zero => exact ⟨1, by norm_num⟩
  | succ k ih =>
    obtain ⟨m, hm⟩ := ih
    refine ⟨m * (1 + 2 ^ k * m), ?_⟩
    rw [pow_succ 2 k, pow_mul, hm]
    ring

theorem refuted : ¬ claim := by
  rintro ⟨C, hC⟩
  obtain ⟨k, hk⟩ := pow_unbounded_of_one_lt (6 * max C 0) (by norm_num : (1:ℝ) < 2)
  obtain ⟨m, hm⟩ := pow_form k
  have hN : 2 ^ k ≠ 0 := by positivity
  have h3 : 3 ^ (2 ^ k) ≥ 3 := by
    calc 3 ^ (2 ^ k) ≥ 3 ^ 1 := Nat.pow_le_pow_right (by norm_num) (Nat.one_le_two_pow)
      _ = 3 := by norm_num
  have hmpos : 1 ≤ m := by
    rcases Nat.eq_zero_or_pos m with h | h
    · subst h; simp at hm; try omega
    · exact h
  set B : ℕ := 2 ^ (k + 1) * m with hB
  have hc : 3 ^ (2 ^ k) = B + 1 := hm
  have hBpos : 0 < B := by positivity
  have hrad : rad (B * (B + 1)) ≤ 6 * m := by
    have h1 : rad (B * (B + 1)) ≤ rad B * rad (B + 1) := rad_mul_le _ _ hBpos.ne' (by omega)
    have h2 : rad B ≤ 2 * m := by
      have := rad_mul_le (2 ^ (k + 1)) m (by positivity) (by omega)
      rw [rad_pow 2 (k + 1) Nat.prime_two (by omega)] at this
      have h4 : rad m ≤ m := Nat.le_of_dvd (by omega) (Nat.prod_primeFactors_dvd m)
      calc rad B ≤ 2 * rad m := this
        _ ≤ 2 * m := by omega
    have h3' : rad (B + 1) = 3 := by
      rw [← hc]; exact rad_pow 3 _ Nat.prime_three hN
    rw [h3'] at h1
    omega
  have key := hC 1 (B : ℤ) ((B + 1 : ℕ) : ℤ) one_ne_zero (by exact_mod_cast hBpos.ne')
    (by exact_mod_cast (Nat.succ_ne_zero B)) isCoprime_one_left
    (by
      refine ⟨-1, 1, ?_⟩
      push_cast; ring)
    isCoprime_one_left (by push_cast; ring) (Or.inl squarefree_one)
  have hcast : ((1 * (B : ℤ) * ((B + 1 : ℕ) : ℤ)).natAbs) = B * (B + 1) := by
    rw [one_mul, ← Int.natAbs_natCast (B * (B + 1)) ]
    push_cast; rfl
  rw [hcast] at key
  have hmax : ((max (max |(1:ℤ)| |(B:ℤ)|) |((B + 1 : ℕ) : ℤ)| : ℤ) : ℝ) = (B : ℝ) + 1 := by
    have : max (max |(1:ℤ)| |(B:ℤ)|) |((B + 1 : ℕ) : ℤ)| = (B : ℤ) + 1 := by
      have hB1 : (1:ℤ) ≤ B := by exact_mod_cast hBpos
      simp only [abs_of_nonneg (by positivity : (0:ℤ) ≤ B), Nat.cast_add, Nat.cast_one,
        abs_one, abs_of_nonneg (by positivity : (0:ℤ) ≤ (B:ℤ) + 1)]
      omega
    rw [this]; push_cast; ring
  rw [hmax] at key
  have hr : (rad (B * (B + 1)) : ℝ) ≤ 6 * m := by exact_mod_cast hrad
  have hBr : (B : ℝ) = 2 ^ (k + 1) * m := by rw [hB]; push_cast; ring
  have hmr : (1 : ℝ) ≤ m := by exact_mod_cast hmpos
  have hCm : C ≤ max C 0 := le_max_left _ _
  have hC0 : 0 ≤ max C 0 := le_max_right _ _
  have hk2 : (6 * max C 0 : ℝ) < 2 ^ (k + 1) := by
    calc (6 * max C 0 : ℝ) < 2 ^ k := hk
      _ ≤ 2 ^ (k + 1) := pow_le_pow_right₀ (by norm_num) (by omega)
  have : C * (rad (B * (B + 1)) : ℝ) ≤ max C 0 * (6 * m) :=
    calc C * (rad (B * (B + 1)) : ℝ) ≤ max C 0 * (rad (B * (B + 1)) : ℝ) :=
          mul_le_mul_of_nonneg_right hCm (Nat.cast_nonneg _)
      _ ≤ max C 0 * (6 * m) := mul_le_mul_of_nonneg_left hr hC0
  nlinarith

end PaperAudit.C08
