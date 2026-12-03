import Mathlib

/-!
Claim C14 — Lemma 3.2 proof, number of released distances, Appendix A, paper line 414
(recursion structure l. 402–410).

Verbatim: "We will prove by induction on the number of vertices that the number of released
distances used to calculate d(z, u) is bounded above by 2 log(n). Firstly, the base case of
n = 1 is vacuously true. Suppose n > 1. In the first iteration of the algorithm, the vertex sets
V₀, V₁, ..., Vₜ are a partition of V. Hence, u ∈ Vᵢ for some i ∈ [t]. By the induction
hypothesis, we can release the distance from zᵢ to u by the composition of at most
2 log(n/2) = 2 log(n) − 2 noisy distances. Then, we have that d(z, zᵢ) = d(z, z*) + d(z*, zᵢ),
giving a total of 2 log(n) noisy distances."

Version 2 (revised after the statement audit: v1 omitted the branch u ∈ V₀).

Translation: the tree structure is abstracted to its recursion on the number of vertices
(partial formalisation). `c n` is the maximum, over vertices u of a rooted tree with n vertices,
of the number of noisy distances composed to compute d(z, u). One level of the algorithm
(l. 404–408) splits V into V₀ (the part containing the root z, l. 406, recursed on with root z,
no released distance added) and the subtrees V₁..Vₜ of z*'s children (each with at most n/2
vertices, l. 404–406; reaching zᵢ costs the two released distances z→z*, z*→zᵢ). So for every
n > 1 the maximum c n is bounded by one of the two branches:
  * u ∈ Vᵢ, i ≥ 1:  c n ≤ c m + 2 with 1 ≤ m, 2m ≤ n;
  * u ∈ V₀:         c n ≤ c m with 1 ≤ m < n (V₀ is a proper subset since z* ∉ V₀... and the
    children's subtrees are non-empty; only m < n is used).
The identity 2 log(n/2) = 2 log(n) − 2 fixes the base 2: `Real.logb 2`.
Deviations from the paper: the tree is abstracted to the size recursion above.
-/

namespace PaperAudit.C14

def claim : Prop :=
  ∀ c : ℕ → ℕ, c 1 = 0 →
    (∀ n : ℕ, 1 < n →
      (∃ m : ℕ, 1 ≤ m ∧ 2 * m ≤ n ∧ c n ≤ c m + 2) ∨
      (∃ m : ℕ, 1 ≤ m ∧ m < n ∧ c n ≤ c m)) →
    ∀ n : ℕ, 1 ≤ n → (c n : ℝ) ≤ 2 * Real.logb 2 n

end PaperAudit.C14
