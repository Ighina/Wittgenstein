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
