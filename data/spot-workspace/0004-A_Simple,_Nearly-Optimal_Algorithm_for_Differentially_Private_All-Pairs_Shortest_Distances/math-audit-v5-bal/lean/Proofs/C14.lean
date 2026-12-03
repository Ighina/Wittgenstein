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

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C14.lean): DO NOT EDIT ====

namespace PaperAudit.C14

theorem proved : claim := by
  intro c h1 hrec
  have key : ∀ n : ℕ, 1 ≤ n → (c n : ℝ) ≤ 2 * Real.logb 2 n := by
    intro n
    induction n using Nat.strong_induction_on with
    | _ n ih =>
      intro hn
      rcases Nat.eq_or_lt_of_le hn with h | h
      · subst h; simp [h1]
      · rcases hrec n h with ⟨m, hm1, hm2, hc⟩ | ⟨m, hm1, hm2, hc⟩
        · have hmn : m < n := by omega
          have ihm := ih m hmn hm1
          have hcr : (c n : ℝ) ≤ c m + 2 := by exact_mod_cast hc
          have hmpos : (0 : ℝ) < m := by exact_mod_cast hm1
          have hle : ((2 * m : ℕ) : ℝ) ≤ n := by exact_mod_cast hm2
          have e : Real.logb 2 ((2 * m : ℕ) : ℝ) = 1 + Real.logb 2 m := by
            push_cast
            rw [Real.logb_mul (by norm_num) hmpos.ne', Real.logb_self_eq_one (by norm_num)]
          have : Real.logb 2 ((2 * m : ℕ) : ℝ) ≤ Real.logb 2 n :=
            Real.logb_le_logb_of_le (by norm_num) (by positivity) hle
          linarith
        · have ihm := ih m hm2 hm1
          have hcr : (c n : ℝ) ≤ c m := by exact_mod_cast hc
          have hmpos : (0 : ℝ) < m := by exact_mod_cast hm1
          have : Real.logb 2 (m : ℝ) ≤ Real.logb 2 n :=
            Real.logb_le_logb_of_le (by norm_num) hmpos (by exact_mod_cast hm2.le)
          linarith
  exact key

end PaperAudit.C14
