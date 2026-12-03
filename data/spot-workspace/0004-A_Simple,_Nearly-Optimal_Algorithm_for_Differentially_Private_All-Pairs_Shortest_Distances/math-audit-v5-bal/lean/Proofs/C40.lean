import Mathlib

/-!
Claim C40 — Lemma 4.5 proof, sum–integral bound, §4.2, paper lines 260–270.

Verbatim: "= ∑_{j=1}^{n} (1 - j/n)^{|A^r_i|-1} (1/n) ≥ ∫_{1/n}^1 (1 - x)^{|A^r_i|-1} dx
= (1 - 1/n)^{|A^r_i|} / |A^r_i| ≥ (1 - (|A^r_i| / n)) / |A^r_i| ≥ 1 / (2|A^r_i|)
where the last inequality follows from |A^r_i|/n ≤ n^{-2/k} ≤ n^{-1/k} ≤ 1/2."

Translation: with m = |A^r_i| a positive integer and m/n ≤ 1/2 (the stated condition), the chain
asserts (1/n) · ∑_{j=1}^{n} (1 − j/n)^{m−1} ≥ 1/(2m). The intermediate integral is not part of the
statement (it is the proof route). `m - 1` is natural subtraction, harmless since m ≥ 1.
Deviations from the paper: none.
-/

namespace PaperAudit.C40

def claim : Prop :=
  ∀ (n m : ℕ), 1 ≤ m → 2 * m ≤ n →
    1 / (2 * (m : ℝ)) ≤ (∑ j ∈ Finset.Icc 1 n, (1 - (j : ℝ) / n) ^ (m - 1)) * (1 / (n : ℝ))

end PaperAudit.C40

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C40.lean): DO NOT EDIT ====

namespace PaperAudit.C40

theorem proved : claim := by
  intro n m hm hnm
  obtain ⟨p, rfl⟩ : ∃ p, m = p + 1 := ⟨m - 1, by omega⟩
  have hn2 : (2:ℝ) ≤ n := by
    have : 2 ≤ n := by omega
    exact_mod_cast this
  have hn0 : (0:ℝ) < n := by linarith
  have hmr : (0:ℝ) < ((p+1:ℕ):ℝ) := by positivity
  have hnmr : 2 * ((p+1:ℕ):ℝ) ≤ n := by exact_mod_cast hnm
  simp only [Nat.add_sub_cancel]
  set g : ℕ → ℝ := fun j => (1 - (j:ℝ)/n) ^ (p+1) with hg
  have key : ∀ N, N + 1 ≤ n →
      (g 1 - g (N+1)) / ((p+1:ℕ):ℝ) ≤
        (∑ j ∈ Finset.Icc 1 N, (1 - (j:ℝ)/n) ^ p) * (1 / (n:ℝ)) := by
    intro N
    induction N with
    | zero => intro _; simp
    | succ N ih =>
      intro hN
      have ih' := ih (by omega)
      rw [Finset.sum_Icc_succ_top (by omega), add_mul]
      have hj : (N+1 : ℕ) < n := by omega
      have hjr : ((N+1:ℕ):ℝ) + 1 ≤ n := by exact_mod_cast hj
      set a : ℝ := 1 - ((N+1:ℕ):ℝ)/n with ha
      have ha0 : 0 < a := by
        rw [ha, sub_pos, div_lt_one hn0]; push_cast at hjr ⊢; linarith
      have hna : (1:ℝ) ≤ n * a := by
        rw [ha]; field_simp; push_cast at hjr ⊢; linarith
      have hx : (-2:ℝ) ≤ -1 / (n * a) := by
        have : (-1:ℝ) ≤ -1 / (n * a) := by
          rw [le_div_iff₀ (by positivity)]
          linarith
        linarith
      have bern := one_add_mul_le_pow hx (p+1)
      have hb0 : (1 - ((N+1+1:ℕ):ℝ)/n) = a * (1 + -1/(n*a)) := by
        have h : a * (-1/(n*a)) = -1/n := by field_simp
        rw [mul_add, mul_one, h, ha]; push_cast; ring
      have hb : g (N+1+1) = a ^ (p+1) * (1 + -1 / (n * a)) ^ (p+1) := by
        rw [← mul_pow, ← hb0]
      have hga : g (N+1) = a ^ (p+1) := rfl
      have hlow : g (N+1+1) ≥ a ^ (p+1) + ((p+1:ℕ):ℝ) * (-1/(n*a)) * a ^ (p+1) := by
        rw [hb]
        nlinarith [pow_pos ha0 (p+1)]
      have e : ((p+1:ℕ):ℝ) * (-1/(n*a)) * a ^ (p+1) = - ((p+1:ℕ):ℝ) * a ^ p * (1/n) := by
        rw [pow_succ]; field_simp
      have h3 : (g (N+1) - g (N+1+1)) / ((p+1:ℕ):ℝ) ≤ a ^ p * (1 / (n:ℝ)) := by
        rw [div_le_iff₀ hmr]
        rw [hga]
        nlinarith
      have e2 : (g 1 - g (N+1+1)) / ((p+1:ℕ):ℝ) = (g 1 - g (N+1)) / ((p+1:ℕ):ℝ) + (g (N+1) - g (N+1+1)) / ((p+1:ℕ):ℝ) := by ring
      rw [e2]
      linarith
  have h1 := key (n-1) (by omega)
  have hgn : g (n - 1 + 1) = 0 := by
    have : n - 1 + 1 = n := by omega
    rw [this, hg]; simp [div_self hn0.ne']
  rw [hgn, sub_zero] at h1
  have hsum : (∑ j ∈ Finset.Icc 1 (n-1), (1 - (j:ℝ)/n) ^ p) ≤ ∑ j ∈ Finset.Icc 1 n, (1 - (j:ℝ)/n) ^ p := by
    apply Finset.sum_le_sum_of_subset_of_nonneg
    · intro x; simp only [Finset.mem_Icc]; omega
    · intro j hj _
      simp only [Finset.mem_Icc] at hj
      have : (j:ℝ) ≤ n := by exact_mod_cast hj.2
      apply pow_nonneg
      rw [sub_nonneg, div_le_one hn0]; exact this
  have hg1 : 1 / 2 ≤ g 1 := by
    have := one_add_mul_le_pow (show (-2:ℝ) ≤ -1/n by
      rw [le_div_iff₀ hn0]; linarith) (p+1)
    have h' : g 1 = (1 + -1/(n:ℝ)) ^ (p+1) := by
      rw [hg]; simp; ring_nf
    rw [h']
    have : ((p+1:ℕ):ℝ) * (-1/(n:ℝ)) ≥ -1/2 := by
      have : ((p+1:ℕ):ℝ) / n ≤ 1/2 := by
        rw [div_le_iff₀ hn0]; linarith
      have e : ((p+1:ℕ):ℝ) * (-1/(n:ℝ)) = -(((p+1:ℕ):ℝ) / n) := by ring
      rw [e]; linarith
    linarith
  have hmul : 1 / (2 * ((p+1:ℕ):ℝ)) ≤ g 1 / ((p+1:ℕ):ℝ) := by
    rw [div_le_div_iff₀ (by positivity) hmr]
    nlinarith
  have hmono : (∑ j ∈ Finset.Icc 1 (n-1), (1 - (j:ℝ)/n) ^ p) * (1 / (n:ℝ)) ≤ (∑ j ∈ Finset.Icc 1 n, (1 - (j:ℝ)/n) ^ p) * (1 / (n:ℝ)) :=
    mul_le_mul_of_nonneg_right hsum (by positivity)
  linarith

end PaperAudit.C40
