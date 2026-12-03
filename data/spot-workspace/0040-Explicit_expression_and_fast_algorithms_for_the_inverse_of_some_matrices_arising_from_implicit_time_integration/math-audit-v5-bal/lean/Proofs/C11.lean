import Mathlib

/-!
Claim C11 — Theorem 2.2, second equality (binomial form, off-diagonal case), §2.1,
paper lines 239–244 (with the definitions (2.8), l. 198–212, and (2.9), l. 214–219).

Verbatim (Theorem 2.2): "Let c_i (0 ≤ i ≤ n) be distinct real or complex numbers, the elements
of W in (1.1) are given by
  W_ij = (1/(c_j − c_i)) ∏_{k≠j} (c_j − c_k) / ∏_{k≠i} (c_i − c_k)          (i ≠ j)
       = (−1)^{j−i} binom(c_n, c_i) / (c_j − c_i) · binom(c_n, c_j)^{−1}      (i ≠ j)."

Definitions used by the theorem:
  (2.8), 0 < i < n:  binom(c_n, c_i) = ∏_{k=0}^{n−1} (c_n − c_k) / ((−1)^{n−i} ∏_{k≠i} (c_i − c_k))
  (2.9):             binom(c_n, c_n) = 1,
                     binom(c_n, c_0) = (−1)^n ∏_{k=0}^{n−1} (c_n − c_k) / ∏_{k=0}^{n−1} (c_{n−k} − c_0).

This file states the equality of the two off-diagonal expressions (the second "=" of the
theorem), for all n, all distinct complex nodes c_0..c_n and all i ≠ j in {0..n}.
The first equality (that W = V⁻¹HV has the product form) is claim C10, not stated here.

Translation:
* nodes `c : ℕ → ℂ`, only `c 0 … c n` matter; distinctness on `{0..n}` is the binder `hc`.
  ℂ covers the paper's "real or complex".
* `∏_{k≠j}` over `0..n` is `∏ k ∈ (Finset.range (n+1)).erase j`.
* `(−1)^{j−i}` with possibly negative exponent is the integer power `(-1 : ℂ) ^ ((j:ℤ) - i)`.
* `binom(c_n, c_i)` is `gbinom n c i`: case `i = n` → 1 and case `i = 0` → (2.9), otherwise (2.8).
  For n = 0 the only index is 0 = n, and the theorem's i ≠ j case is empty.
* `x⁻¹` and `/` are the field operations; all denominators are nonzero under `hc`.
Deviations from the paper: none.
-/

namespace PaperAudit.C11

open Finset

/-- Generalized binomial coefficient `binom(c_n, c_i)` of the paper, (2.8)–(2.9). -/
noncomputable def gbinom (n : ℕ) (c : ℕ → ℂ) (i : ℕ) : ℂ :=
  if i = n then 1
  else if i = 0 then
    (-1 : ℂ) ^ n * (∏ k ∈ range n, (c n - c k)) / (∏ k ∈ range n, (c (n - k) - c 0))
  else
    (∏ k ∈ range n, (c n - c k)) /
      ((-1 : ℂ) ^ (n - i) * ∏ k ∈ (range (n + 1)).erase i, (c i - c k))

/-- Product form of the off-diagonal entry `W_ij` (Theorem 2.2, first expression). -/
noncomputable def prodForm (n : ℕ) (c : ℕ → ℂ) (i j : ℕ) : ℂ :=
  (1 / (c j - c i)) * (∏ k ∈ (range (n + 1)).erase j, (c j - c k)) /
    (∏ k ∈ (range (n + 1)).erase i, (c i - c k))

/-- Binomial form of the off-diagonal entry `W_ij` (Theorem 2.2, second expression). -/
noncomputable def binomForm (n : ℕ) (c : ℕ → ℂ) (i j : ℕ) : ℂ :=
  (-1 : ℂ) ^ ((j : ℤ) - (i : ℤ)) * gbinom n c i / (c j - c i) * (gbinom n c j)⁻¹

def claim : Prop :=
  ∀ (n : ℕ) (c : ℕ → ℂ),
    (∀ a b : ℕ, a ≤ n → b ≤ n → c a = c b → a = b) →
    ∀ i j : ℕ, i ≤ n → j ≤ n → i ≠ j →
      prodForm n c i j = binomForm n c i j

end PaperAudit.C11

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C11.lean): DO NOT EDIT ====

namespace PaperAudit.C11

theorem refuted : ¬ claim := by
  intro h
  -- Witness: n = 1, nodes c k = k (distinct), off-diagonal pair (i, j) = (0, 1)
  have key := h 1 (fun k => (k : ℂ)) (by
    intro a b ha hb hab
    exact_mod_cast hab) 0 1 (by norm_num) (by norm_num) (by norm_num)
  have e : (Finset.range (1 + 1)).erase 0 = {1} := by decide
  have e2 : (Finset.range (1 + 1)).erase 1 = {0} := by decide
  simp [prodForm, binomForm, gbinom, e, e2] at key
  norm_num at key

end PaperAudit.C11
