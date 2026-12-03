import Mathlib

/-!
Claim C41 — Lemma 4.5 proof, high-probability bound, §4.2, paper lines 272–278.

Verbatim: "P[d(u, p_{i+1}(u)) ≤ d(u, A^r_i - {w})] ≥ 1 - (1 - 1/(2|A^r_i|))^{|A_{i+1}|}
≥ 1 - (1 - 1/(2|A^r_i|))^{(t/4)·n^{1-(i+2)/k}} ≥ 1 - n^{-7}
where the last inequality follows from Proposition E.1."  with |A^r_i| = n^{1-(i+1)/k}
(l. 270), t := ⌈100 · n^{1/k} log(n)⌉ (l. 216), i ∈ [k-2] (Lemma 4.5, l. 290), and the standing
assumption 2 ≤ k with n^{1/k} ≥ 2 (l. 222).

Translation: the last inequality of the chain, with m = n^{1−(i+1)/k} (a real number, as the
paper treats it) and real exponent (t/4) · n^{1−(i+2)/k}. `log` is `Real.log`; real powers
`Real.rpow`; ⌈·⌉ is `Nat.ceil`.
Deviations from the paper: n ≥ 2 implicit.
-/

namespace PaperAudit.C41

/-- `t := ⌈100 · n^{1/k} · log n⌉` (l. 216). -/
noncomputable def iterT (n k : ℕ) : ℕ := ⌈100 * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n⌉₊

def claim : Prop :=
  ∀ (n k i : ℕ), 2 ≤ n → 2 ≤ k → 2 ≤ (n : ℝ) ^ ((1 : ℝ) / k) → 1 ≤ i → i ≤ k - 2 →
    1 - (n : ℝ) ^ (-(7 : ℝ)) ≤
      1 - (1 - 1 / (2 * (n : ℝ) ^ (1 - ((i : ℝ) + 1) / k))) ^
            (((iterT n k : ℝ) / 4) * (n : ℝ) ^ (1 - ((i : ℝ) + 2) / k))

end PaperAudit.C41

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C41.lean): DO NOT EDIT ====

namespace PaperAudit.C41

theorem proved : claim := by
  intro n k i hn hk hN hi hik
  have hn1 : (1:ℝ) < n := by exact_mod_cast hn
  have hn0 : (0:ℝ) < n := by linarith
  have hk0 : (0:ℝ) < k := by exact_mod_cast (by omega : 0 < k)
  have hL : 0 ≤ Real.log n := Real.log_nonneg hn1.le
  set N := (n:ℝ) ^ ((1:ℝ)/k) with hNdef
  set m := (n:ℝ) ^ (1 - ((i : ℝ) + 1) / k) with hm
  set s := (n:ℝ) ^ (1 - ((i : ℝ) + 2) / k) with hs
  have hms : m = s * N := by
    rw [hm, hs, hNdef, ← Real.rpow_add hn0]; congr 1; ring
  have hik' : ((i:ℝ) + 2) ≤ k := by
    have : i + 2 ≤ k := by omega
    exact_mod_cast this
  have hm1 : 1 ≤ m := by
    apply Real.one_le_rpow hn1.le
    rw [sub_nonneg, div_le_one hk0]; linarith
  have hs1 : 1 ≤ s := by
    apply Real.one_le_rpow hn1.le
    rw [sub_nonneg, div_le_one hk0]; linarith
  have hm0 : 0 < m := by linarith
  have hs0 : 0 < s := by linarith
  set E := ((iterT n k : ℝ) / 4) * s with hE
  have ht : 100 * N * Real.log n ≤ (iterT n k : ℝ) := Nat.le_ceil _
  have hE1 : 25 * m * Real.log n ≤ E := by
    rw [hE, hms]
    nlinarith [mul_nonneg hs0.le (sub_nonneg.mpr ht)]
  have hE0 : 0 ≤ E := by nlinarith [mul_nonneg hm0.le hL]
  have hb0 : 0 ≤ 1 - 1 / (2 * m) := by
    have : 1 / (2 * m) ≤ 1 := by
      rw [div_le_one (by positivity)]; linarith
    linarith
  have hb1 : 1 - 1 / (2 * m) ≤ Real.exp (-(1 / (2 * m))) := by
    have := Real.add_one_le_exp (-(1 / (2 * m)))
    linarith
  have step1 : (1 - 1 / (2 * m)) ^ E ≤ Real.exp (-(1 / (2 * m)) * E) := by
    rw [Real.exp_mul]
    exact Real.rpow_le_rpow hb0 hb1 hE0
  have step2 : -(1 / (2 * m)) * E ≤ -7 * Real.log n := by
    have : 7 * Real.log n ≤ E / (2 * m) := by
      rw [le_div_iff₀ (by positivity)]
      nlinarith [mul_nonneg hm0.le hL]
    have e : -(1 / (2 * m)) * E = -(E / (2 * m)) := by ring
    rw [e]; linarith
  have step3 : Real.exp (-7 * Real.log n) = (n:ℝ) ^ (-(7:ℝ)) := by
    rw [Real.rpow_def_of_pos hn0]; congr 1; ring
  have := step1.trans ((Real.exp_le_exp.mpr step2).trans step3.le)
  linarith

end PaperAudit.C41
