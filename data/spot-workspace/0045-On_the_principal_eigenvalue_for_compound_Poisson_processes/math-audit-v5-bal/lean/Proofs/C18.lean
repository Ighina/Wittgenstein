import Mathlib

/-!
Claim C18 — proof of Theorem 2.1, series upper bound, §4.1, paper lines 289–297.

Verbatim: "\leq |D| ( \sum_{n=0}^{N-1} e^{-rt} \frac{(rt)^n}{n!} + (\alpha + \varepsilon)^{-N+1} e^{rt(\alpha + \varepsilon - 1)} )"
(second inequality of the display; the first one is C17 together with A ≤ 1.)

Translation: the load-bearing content is the tail estimate
  Σ_{n ≥ N} e^{-rt} (rt)^n/n! · β^{n-N+1} ≤ β^{-N+1} e^{rt(β-1)},  β = α + ε > 0.
The sum over n ≥ N is a `tsum` over ℕ of an `if N ≤ n` summand; for n ≥ N the natural-number
exponent `n - N + 1` is exact. `β^(-N+1)` is the integer power `zpow`. Summability is asserted
as well, so the `tsum` is not a junk value.
Deviations from the paper: none (r > 0, l. 29; t > 0; β = α + ε > 0 since ε > 0, α ≥ 0).
-/

namespace PaperAudit.C18

noncomputable def term (r t β : ℝ) (N n : ℕ) : ℝ :=
  if N ≤ n then Real.exp (-(r * t)) * (r * t) ^ n / (n.factorial : ℝ) * β ^ (n - N + 1) else 0

def claim : Prop :=
  ∀ (r t β : ℝ) (N : ℕ), 0 < r → 0 < t → 0 < β →
    Summable (term r t β N) ∧
      ∑' n : ℕ, term r t β N n ≤ β ^ (-(N : ℤ) + 1) * Real.exp (r * t * (β - 1))

end PaperAudit.C18

-- ==== FROZEN STATEMENT ABOVE (byte-identical to Claims/C18.lean): DO NOT EDIT ====

namespace PaperAudit.C18

-- Helper lemmas may go here. Finish with EXACTLY ONE of:
--   theorem proved  : claim   := by ...
--   theorem refuted : ¬ claim := by ...
-- Optional extras, reported but never a substitute for the two above:
--   theorem nonvacuous : <the hypotheses of `claim` are jointly satisfiable> := ...
--   theorem repaired   : <claim with the missing hypothesis added>          := ...


lemma tail_hasSum (x : ℝ) (N : ℕ) :
    HasSum (fun n : ℕ => if N ≤ n then x ^ n / (n.factorial : ℝ) else 0)
      (Real.exp x - ∑ n ∈ Finset.range N, x ^ n / (n.factorial : ℝ)) := by
  have hf : HasSum (fun n : ℕ => x ^ n / (n.factorial : ℝ)) (Real.exp x) := by
    rw [Real.exp_eq_exp_ℝ]; exact NormedSpace.expSeries_div_hasSum_exp x
  have hh : HasSum (fun n : ℕ => if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))
      (∑ n ∈ Finset.range N, x ^ n / (n.factorial : ℝ)) := by
    have : HasSum (fun n : ℕ => if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))
        (∑ n ∈ Finset.range N, (if N ≤ n then 0 else x ^ n / (n.factorial : ℝ))) :=
      hasSum_sum_of_ne_finset_zero (by intro n hn; simp at hn; simp [hn])
    convert this using 1
    apply Finset.sum_congr rfl
    intro n hn; simp at hn; simp [hn]
  convert hf.sub hh using 1
  funext n
  by_cases h : N ≤ n <;> simp [h]

lemma zpow_aux (β : ℝ) (hβ : 0 < β) (N n : ℕ) (h : N ≤ n) :
    β ^ (n - N + 1) = β ^ n * β ^ (-(N : ℤ) + 1) := by
  rw [← zpow_natCast, ← zpow_natCast β n, ← zpow_add₀ hβ.ne']
  congr 1; omega

theorem proved : claim := by
  intro r t β N hr ht hβ
  have hg := tail_hasSum (r * t * β) N
  set K : ℝ := Real.exp (-(r * t)) * β ^ (-(N : ℤ) + 1) with hK
  have hK0 : 0 ≤ K := by positivity
  have heq : term r t β N = fun n => K * (if N ≤ n then (r * t * β) ^ n / (n.factorial : ℝ) else 0) := by
    funext n
    unfold term
    by_cases h : N ≤ n
    · simp only [h, ite_true, zpow_aux β hβ N n h, hK, mul_pow]; ring
    · simp [h]
  have hs := hg.mul_left K
  rw [heq]
  refine ⟨hs.summable, ?_⟩
  rw [hs.tsum_eq]
  have hle : (0:ℝ) ≤ ∑ n ∈ Finset.range N, (r * t * β) ^ n / (n.factorial : ℝ) := by
    apply Finset.sum_nonneg; intro n _; positivity
  have : K * Real.exp (r * t * β) = β ^ (-(N : ℤ) + 1) * Real.exp (r * t * (β - 1)) := by
    rw [hK, mul_assoc, mul_comm (β ^ _), ← mul_assoc, ← Real.exp_add]
    rw [mul_comm (β ^ _) _]
    ring_nf
  calc K * (Real.exp (r * t * β) - ∑ n ∈ Finset.range N, (r * t * β) ^ n / (n.factorial : ℝ))
      ≤ K * Real.exp (r * t * β) := by nlinarith
    _ = _ := this

end PaperAudit.C18
