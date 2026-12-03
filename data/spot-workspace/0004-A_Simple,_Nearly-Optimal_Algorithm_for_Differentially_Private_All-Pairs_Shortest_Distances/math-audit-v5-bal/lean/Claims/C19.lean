import Mathlib

/-!
Claim C19 — Theorem 3.1 proof, hitting-set probability, §3, paper line 150 (t defined l. 140).

Verbatim: "the probability that none of the vertices p_j for j ∈ [l] are included in S is
(1-s/n)^l ≤ (1-s/n)^t ≤ 1/n^4 by Proposition E.1."  with  "t := ⌈10 · (n/s) log(n)⌉" (l. 140)
and l ≥ t because (u, v) is not in Case B (the shortest path has more than t edges, l. 150).

Translation: n = |V| a natural number ≥ 2; s a real hitting-set size with 0 < s < n (s is chosen
as n^{1/3}/log^{2/3} n, l. 162, not an integer); `log` is `Real.log`; t is the natural-number
ceiling `⌈·⌉₊`; l is a natural number with t ≤ l.
Deviations from the paper: n ≥ 2 and 0 < s < n are implicit (needed for s/n to be a
probability and log n > 0).
-/

namespace PaperAudit.C19

/-- The hop threshold `t := ⌈10 · (n/s) · log n⌉` of l. 140. -/
noncomputable def hopT (n : ℕ) (s : ℝ) : ℕ := ⌈10 * ((n : ℝ) / s) * Real.log n⌉₊

def claim : Prop :=
  ∀ (n : ℕ) (s : ℝ) (l : ℕ), 2 ≤ n → 0 < s → s < n → hopT n s ≤ l →
    (1 - s / n) ^ l ≤ (1 - s / n) ^ (hopT n s) ∧
    (1 - s / n) ^ (hopT n s) ≤ 1 / (n : ℝ) ^ 4

end PaperAudit.C19
