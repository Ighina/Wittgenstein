import Mathlib

/-!
Claim C35 — Lemma 4.4, §4.2, paper line 256 (parameters l. 216, 222).

Verbatim: "Lemma 4.4. |A_{i}| ≥ (t/4) · n^{1-(i+1)/k} for all i ∈ [k-1] with probability at
least 1 − 1/(2n^{2})"  with  "t := ⌈100 · n^{1/k} log(n)⌉" (l. 216), A_i ⊆ V (l. 216), and the
standing assumption "2 ≤ k ≤ ⌊log(n)/log(2)⌋" (l. 222).

Version 2. REFUTATION-ONLY NECESSARY CONDITION (declared, per the statement audit of v1).
This file does NOT state Lemma 4.4; it states a consequence of it, and only a proof of
`¬ claim` is meaningful (a proof of `claim` would certify nothing about the lemma).

Why it is a consequence: Lemma 4.4 asserts that the event
  E = {∀ i ∈ [k−1], |A_i| ≥ (t/4) · n^{1−(i+1)/k}}
has probability ≥ 1 − 1/(2n²), which is > 0 for n ≥ 1; so E is non-empty, i.e. there is at least
one outcome — a family (A_1, …, A_{k−1}) of subsets of V = Fin n — satisfying every size bound
simultaneously. `claim` states exactly that non-emptiness, for every n, k in the lemma's range.
Hence `¬ claim` (some n, k in range for which no family of subsets satisfies the bounds) implies
that E is empty for that n, k, so P[E] = 0 < 1 − 1/(2n²), and Lemma 4.4 is false as stated —
whatever the sampling distribution of Algorithm 2 is.

`log` is `Real.log` (the paper allows base 2 or e, l. 477; log n / log 2 is base-independent and
base 2 would only make t larger, so a refutation in base e transfers). Real powers are
`Real.rpow`; ⌈·⌉ is `Nat.ceil`, ⌊·⌋ is `Nat.floor`. The family is indexed by `i : ℕ`, only
i ∈ [1, k−1] constrained.
Deviations from the paper: the probability statement is replaced by the non-emptiness of its
event (refutation-only, see above); n ≥ 2 implicit.
-/

namespace PaperAudit.C35

/-- `t := ⌈100 · n^{1/k} · log n⌉` (l. 216). -/
noncomputable def iterT (n k : ℕ) : ℕ := ⌈100 * (n : ℝ) ^ ((1 : ℝ) / k) * Real.log n⌉₊

/-- The event of Lemma 4.4 for one outcome `A` (a family of subsets of `V = Fin n`). -/
def sizeEvent (n k : ℕ) (A : ℕ → Finset (Fin n)) : Prop :=
  ∀ i : ℕ, 1 ≤ i → i ≤ k - 1 →
    ((iterT n k : ℝ) / 4) * (n : ℝ) ^ (1 - ((i : ℝ) + 1) / k) ≤ ((A i).card : ℝ)

def claim : Prop :=
  ∀ (n k : ℕ), 2 ≤ n → 2 ≤ k → k ≤ ⌊Real.log n / Real.log 2⌋₊ →
    ∃ A : ℕ → Finset (Fin n), sizeEvent n k A

end PaperAudit.C35
