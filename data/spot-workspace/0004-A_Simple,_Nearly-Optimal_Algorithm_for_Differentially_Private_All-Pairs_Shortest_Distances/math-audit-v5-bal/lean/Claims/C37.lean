import Mathlib

/-!
Claim C37 — Lemma 4.4 proof, size condition, §4.2, paper line 300 (also l. 292).

Verbatim: "where the first inequality follows from Bernoulli's inequality, and the last
inequality follows from |A^r_i| · t ≤ n."  with |A^r_i| = n^{1-(i+1)/k} (l. 247, 270),
t := ⌈100 · n^{1/k} log(n)⌉ (l. 216), i ∈ [k-1] (Lemma 4.4, l. 256) and the standing
assumption 2 ≤ k ≤ ⌊log(n)/log(2)⌋ (l. 222).

Translation: the asserted inequality n^{1−(i+1)/k} · t ≤ n for all n ≥ 2 and k, i in those
ranges. `log` is `Real.log`; real powers `Real.rpow`; ceilings/floors `Nat.ceil`/`Nat.floor`.
Deviations from the paper: n ≥ 2 implicit.
-/

namespace PaperAudit.C37

/-- `t := ⌈100 · n^{1/k} · log n⌉` (l. 216). -/
noncomputable def iterT (n k : ℕ) : ℕ := ⌈100 * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n⌉₊

def claim : Prop :=
  ∀ (n k i : ℕ), 2 ≤ n → 2 ≤ k → k ≤ ⌊Real.log n / Real.log 2⌋₊ → 1 ≤ i → i ≤ k - 1 →
    (n : ℝ) ^ (1 - ((i : ℝ) + 1) / k) * (iterT n k : ℝ) ≤ n

end PaperAudit.C37
